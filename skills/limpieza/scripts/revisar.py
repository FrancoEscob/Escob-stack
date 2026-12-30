#!/usr/bin/env python3
"""Revisa qué dejaron olvidado los agentes en esta máquina. Sin opciones no borra nada.

  revisar.py                    informe
  revisar.py --quitar           además quita los worktrees de los que no se pierde nada
  revisar.py --quitar --dias 7  lo mismo, con 7 días sin actividad (por defecto 2)
  revisar.py --restos           además borra lo que se regenera solo y no se usa hace 14 días
"""
import argparse, collections, filecmp, glob, os, re, shutil, subprocess, time
from concurrent.futures import ThreadPoolExecutor

CASA = os.path.expanduser("~")
RAICES = [d for d in (f"{CASA}/.t3/worktrees", f"{CASA}/.t3/scratch", f"{CASA}/Projects", f"{CASA}/WORK") if os.path.isdir(d)]
DIAS_RESTOS = 14
# Se vuelven a generar solos: ni cuentan como actividad ni hay que guardarlos.
REGENERABLES = {"node_modules", ".next", ".turbo", ".venv", "__pycache__", ".wrangler", ".vercel",
                "dist", "build", "out", "coverage", "test-results", "playwright-report",
                "next-env.d.ts", "tsconfig.tsbuildinfo"}


def git(carpeta, *args, t=60):
    """La salida del comando, o None si falló."""
    try:
        r = subprocess.run(["git", "-C", carpeta, *args], capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired:
        return None
    return r.stdout.rstrip("\n") if r.returncode == 0 else None


def salida(*cmd, t=60):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=t).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def buscar():
    """Los worktrees enlazados (los que tienen .git como archivo), sin submódulos."""
    if not RAICES:
        return {}
    hallados = salida("find", *RAICES, "-xdev", "-maxdepth", "7", "-name", "node_modules", "-prune", "-o",
                      "-name", ".git", "-type", "f", "-print", t=110).splitlines()
    repos = {}
    for f in sorted(set(hallados)):
        w = f[:-5]
        comun = git(w, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if comun and "/modules/" not in comun + "/":
            repos[w] = os.path.realpath(comun)
    return repos


def principal(repo):
    for ref in (git(repo, "symbolic-ref", "-q", "refs/remotes/origin/HEAD"), "refs/remotes/origin/main",
                "refs/remotes/origin/master", "refs/heads/main", "refs/heads/master"):
        if ref and git(repo, "rev-parse", "-q", "--verify", ref):
            return ref


def ultima_actividad(w):
    ultimo = 0
    for raiz, carpetas, archivos in os.walk(w):
        carpetas[:] = [c for c in carpetas if c not in REGENERABLES and c != ".git"]
        for a in archivos:
            if a != ".git":
                try:
                    ultimo = max(ultimo, os.lstat(os.path.join(raiz, a)).st_mtime)
                except OSError:
                    pass
    return ultimo


def procesos(que):
    """Lo que apunta cada proceso: su carpeta de trabajo (cwd) o su programa (exe)."""
    for p in filter(str.isdigit, os.listdir("/proc")):
        try:
            yield os.readlink(f"/proc/{p}/{que}")
        except OSError:
            pass


def trabajando_en(carpeta):
    return any((c + "/").startswith(carpeta + "/") for c in procesos("cwd"))


def restos():
    """Lo que se vuelve a generar o bajar solo y nadie usa hace DIAS_RESTOS días: [(ruta, qué es)]."""
    limite, hallados = time.time() - DIAS_RESTOS * 86400, []
    for raiz in RAICES:
        for base, carpetas, archivos in os.walk(raiz):
            if ".next" in carpetas and "package.json" in archivos and ultima_actividad(base) < limite and not trabajando_en(base):
                hallados.append((f"{base}/.next", "compilado"))
            carpetas[:] = [c for c in carpetas if c not in REGENERABLES and c != ".git"]
    en_uso = {os.path.realpath(f"{CASA}/.local/bin/claude"), *procesos("exe")}
    en_uso |= {os.path.realpath(c) for c in glob.glob(f"{CASA}/.codex/packages/*/current")}
    convex = sorted(glob.glob(f"{CASA}/.cache/convex/binaries/*"), key=os.path.getmtime)
    en_uso |= set(convex[-1:])
    viejos = [(v, "versión vieja") for v in (*glob.glob(f"{CASA}/.local/share/claude/versions/*"),
                                             *glob.glob(f"{CASA}/.codex/packages/*/releases/*"), *convex)]
    viejos += [(n, "caché de npx") for n in glob.glob(f"{CASA}/.npm/_npx/*")]
    viejos += [(r, "registro viejo de T3") for r in glob.glob(f"{CASA}/.t3/userdata/logs/**", recursive=True)
               if re.search(r"\.(log|ndjson)\.\d+$", r)]
    return hallados + [(v, q) for v, q in viejos
                       if os.path.getmtime(v) < limite and not any((u + "/").startswith(v + "/") for u in en_uso)]


def escritura():
    """Procesos que escribieron más de 10 GB en disco: [(GB, GB por hora, pid, nombre)]."""
    arranque, tics, r = float(open("/proc/uptime").read().split()[0]), os.sysconf("SC_CLK_TCK"), []
    for p in filter(str.isdigit, os.listdir("/proc")):
        try:
            gb = int(re.search(r"^write_bytes: (\d+)", open(f"/proc/{p}/io").read(), re.M)[1]) / 1e9
            horas = (arranque - int(open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()[19]) / tics) / 3600
            if gb > 10:
                r.append((gb, gb / max(horas, 0.1), p, open(f"/proc/{p}/comm").read().strip()))
        except OSError:
            pass
    return sorted(r, reverse=True)


def mirar(w, repo, base, dias):
    estado = git(w, "status", "--porcelain", "--ignored")
    r = dict(w=w, repo=repo, mb=int((salida("du", "-xsm", w) or "0").split()[0]), head=git(w, "rev-parse", "HEAD"),
             rama=git(w, "symbolic-ref", "-q", "--short", "HEAD"), ignorados=[],
             dias=(time.time() - ultima_actividad(w)) / 86400)
    if estado is None or not r["head"]:
        return r | dict(caso="no se pudo leer")
    lineas = estado.splitlines()
    r["ignorados"] = [x[3:].strip('"/') for x in lineas if x.startswith("!!")]
    sin_publicar = git(w, "rev-list", "--count", "HEAD", "--not", "--remotes")
    # Un PR mergeado con squash deja otros commits: se compara el contenido, no los commits.
    unido = git(w, "merge-tree", "--write-tree", base, "HEAD") if base else None
    incluido = bool(unido) and unido.split("\n")[0] == git(w, "rev-parse", base + "^{tree}")
    if r["dias"] < dias:
        r["caso"] = "en uso"
    elif any(not x.startswith("!!") for x in lineas):
        r["caso"] = "con cambios sin guardar"
    elif sin_publicar == "0" or incluido:
        r["caso"] = "se puede quitar"
    else:
        r["caso"] = "con commits sin publicar"
    return r


def quitar(r, todos, resguardo):
    """Devuelve None si lo quitó, o por qué no."""
    w = r["w"]
    if any(x.startswith(w + "/") for x in todos):
        return "tiene otro worktree adentro"
    if trabajando_en(w):
        return "hay un proceso trabajando ahí"
    claves, raros = [], []
    for i in r["ignorados"]:
        if not REGENERABLES & set(i.split("/")) and not i.endswith((".log", ".pyc")):
            (claves if os.path.basename(i).startswith((".env", ".dev.vars")) else raros).append(i)
    if raros:
        return "tiene archivos que git ignora: " + ", ".join(raros[:3])
    if git(w, "rev-parse", "HEAD") != r["head"]:
        return "cambió recién"
    for c in claves:
        origen, igual = os.path.join(w, c), os.path.join(os.path.dirname(r["repo"]), c)
        if os.path.isfile(igual) and filecmp.cmp(origen, igual, False):
            continue
        copia = os.path.join(resguardo, os.path.relpath(w, CASA).replace("/", "__"), c)
        os.makedirs(os.path.dirname(copia), mode=0o700, exist_ok=True)
        shutil.copy2(origen, copia)
        os.chmod(copia, 0o600)
    if not r["rama"]:  # sin rama, los commits quedarían sueltos
        git(r["repo"], "update-ref", "refs/rescate/" + r["head"][:12], r["head"])
    p = subprocess.run(["git", "--git-dir", r["repo"], "worktree", "remove", w], capture_output=True, text=True)
    if p.returncode:
        return p.stderr.strip()[:120]
    arriba = os.path.dirname(w)
    while arriba.startswith(f"{CASA}/.t3/worktrees/"):
        try:
            os.rmdir(arriba)
        except OSError:
            break
        arriba = os.path.dirname(arriba)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--quitar", action="store_true")
    a.add_argument("--dias", type=float, default=2)
    a.add_argument("--restos", action="store_true")
    op = a.parse_args()

    repos = buscar()
    unicos = sorted(set(repos.values()))
    with ThreadPoolExecutor(8) as hilos:
        list(hilos.map(lambda c: git(c, "fetch", "-q", "origin", t=40), unicos))
        bases = dict(zip(unicos, hilos.map(principal, unicos)))
        todo = list(hilos.map(lambda w: mirar(w, repos[w], bases[repos[w]], op.dias), repos))
    casos = collections.defaultdict(list)
    for r in todo:
        casos[r["caso"]].append(r)
    print(f"== Worktrees: {len(todo)} en {len(unicos)} repos")
    for caso, rs in sorted(casos.items()):
        print(f"\n{caso}: {len(rs)}, {sum(r['mb'] for r in rs)} MB")
        if caso != "en uso":
            for r in sorted(rs, key=lambda r: -r["mb"])[:15]:
                print(f"  {r['mb']:5} MB  {r['dias']:3.0f} días  {r['rama'] or 'sin rama'}  {r['w'].replace(CASA, '~')}")
    if op.quitar:
        resguardo = f"{CASA}/respaldos/claves-de-worktrees-{time.strftime('%Y%m%d')}"
        quedan = [(r, m) for r in casos["se puede quitar"] if (m := quitar(r, repos, resguardo))]
        print(f"\nQuitados: {len(casos['se puede quitar']) - len(quedan)}. Las ramas siguen en su repo.")
        for r, motivo in quedan:
            print(f"  queda {r['w'].replace(CASA, '~')}: {motivo}")

    print(f"\n== Restos que se regeneran solos, sin uso hace {DIAS_RESTOS} días")
    for ruta, que in restos():
        mb = (salida("du", "-xsm", ruta) or "0").split()[0]
        if op.restos:
            shutil.rmtree(ruta) if os.path.isdir(ruta) and not os.path.islink(ruta) else os.remove(ruta)
        print(f"  {mb:>5} MB  {que}  {ruta.replace(CASA, '~')}{'  borrado' if op.restos else ''}")

    print("\n== Escribieron más de 10 GB en disco desde que arrancaron")
    for gb, por_hora, pid, nombre in escritura():
        print(f"  {gb:4.0f} GB  {por_hora:.1f} GB por hora  {nombre} (pid {pid})")

    print("\n== Procesos de más de 6 h (servidores, navegadores invisibles, tests)")
    for l in salida("ps", "-eo", "pid=,etimes=,rss=,args=").splitlines():
        pid, seg, kb, cmd = l.split(None, 3)
        if int(seg) > 21600 and "earlyoom" not in cmd and any(x in cmd for x in ("next-server", "next dev", "vite", "--headless", "agent-browser", "playwright", "node --test")):
            print(f"  pid {pid}  {int(seg) // 3600} h  {int(kb) // 1024} MB  {cmd[:110]}")

    print("\n== Docker")
    # Docker arranca solo cuando alguien lo usa: preguntarle lo prendería.
    print("  apagado" if salida("systemctl", "is-active", "docker") == "inactive" else salida("docker", "system", "df") or "  no responde")
    print("\n== Lo que más ocupa")
    fijos = [f"{CASA}/{d}" for d in (".cache", ".t3/scratch", ".t3/worktrees", ".t3/userdata", ".claude/projects", ".claude-mythos/projects",
                                     ".codex", ".local/share/Trash")] + ["/var/cache/pacman/pkg", "/var/lib/systemd/coredump", "/var/log"]
    print("\n".join("  " + l for l in salida("du", "-xsh", *[d for d in fijos if os.path.exists(d)], t=110).splitlines()))
    print("  " + salida("df", "-h", "--output=avail,pcent", CASA).splitlines()[-1].strip() + " (libre, usado)")


if __name__ == "__main__":
    main()
