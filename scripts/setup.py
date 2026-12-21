#!/usr/bin/env python3
"""Instala o actualiza este pack en la máquina: skills e instrucciones globales de cada agente.

    python3 scripts/setup.py                      # muestra qué haría, sin tocar nada
    python3 scripts/setup.py --aplicar            # enlaza las skills y escribe las instrucciones globales
    python3 scripts/setup.py --aplicar --archivar # además archiva las skills instaladas que no son del pack
    python3 scripts/setup.py --aplicar --limpiar  # además saca de las instrucciones el texto viejo fuera del bloque del pack

Funciona igual en Linux, macOS y Windows (en Windows usa enlaces de carpeta que no piden permisos de
administrador). Nunca borra: lo que archiva o limpia queda en ~/.skills-archivo/<fecha>/ y se puede
volver a poner a mano.
"""
import argparse, datetime, os, platform, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
PACK = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
GLOBAL = (ROOT / "global" / "GLOBAL.md").read_text(encoding="utf-8").strip()
ARCHIVO = HOME / ".skills-archivo" / datetime.date.today().isoformat()
WINDOWS = platform.system() == "Windows"

# Qué agente lee qué carpeta de skills (fuentes en docs/guia-de-prompting.md, sección 5).
AGENTES = {
    "claude": {"casa": HOME / ".claude", "skills": [HOME / ".claude" / "skills"], "instrucciones": HOME / ".claude" / "CLAUDE.md"},
    "codex": {"casa": HOME / ".codex", "skills": [HOME / ".agents" / "skills"], "instrucciones": HOME / ".codex" / "AGENTS.md"},
    "grok": {"casa": HOME / ".grok", "skills": [HOME / ".agents" / "skills"], "instrucciones": HOME / ".grok" / "AGENTS.md"},
    "gemini": {"casa": HOME / ".gemini", "skills": [HOME / ".agents" / "skills", HOME / ".gemini" / "config" / "skills"], "instrucciones": HOME / ".gemini" / "GEMINI.md"},
}
# Carpetas viejas que algún agente todavía puede leer: no se enlazan, pero se revisan al archivar.
CARPETAS_VIEJAS = [HOME / ".codex" / "skills", HOME / ".grok" / "skills"]
# Skills de una herramienta que el pack necesita aunque no estén en él (las nombra global/agentes/<agente>.md).
SE_QUEDAN = {"grok-build-job-done"}

INICIO = "<!-- Escob-stack: inicio. Lo escribe scripts/setup.py del repo Escob-stack; editá el repo, no este bloque. -->"
FIN = "<!-- Escob-stack: fin -->"
MARCAS_VIEJAS = [(re.escape("<!-- skills/GLOBAL.md: inicio"), re.escape("<!-- skills/GLOBAL.md: fin -->")),
                 (re.escape("<!-- SKILLS: inicio"), re.escape("<!-- SKILLS: fin -->"))]


def enlace_correcto(link: Path, destino: Path) -> bool:
    try:
        return link.exists() and link.resolve() == destino.resolve()
    except OSError:
        return False


def es_enlace(p: Path) -> bool:
    return p.is_symlink() or (WINDOWS and p.is_dir() and getattr(p, "is_junction", lambda: False)())


def enlazar(link: Path, destino: Path):
    link.parent.mkdir(parents=True, exist_ok=True)
    if WINDOWS:
        import _winapi
        _winapi.CreateJunction(str(destino), str(link))
    else:
        link.symlink_to(destino, target_is_directory=True)


def apuntar_al_pack(p: Path) -> bool:
    try:
        return ROOT.resolve() in p.resolve().parents
    except OSError:
        return False


def mover_al_archivo(p: Path, sub: str):
    if p.is_symlink() and not p.exists():
        dest = ARCHIVO / sub / (p.name + ".enlace-roto.txt")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(str(os.readlink(p)) + "\n", encoding="utf-8")
        p.unlink()
        return dest
    dest = ARCHIVO / sub / p.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        dest = dest.with_name(f"{p.name}-{datetime.datetime.now():%H%M%S}")
    if es_enlace(p):
        dest.with_suffix(".enlace.txt").write_text(str(os.readlink(p)) + "\n", encoding="utf-8")
        p.unlink() if p.is_symlink() else os.rmdir(p)
    else:
        shutil.move(str(p), str(dest))
    return dest


def bloque_para(agente: str) -> str:
    propio = ROOT / "global" / "agentes" / f"{agente}.md"
    partes = [propio.read_text(encoding="utf-8").strip()] if propio.exists() else []
    partes = [p for p in partes if p and not p.startswith("(nada propio")]
    return "\n\n".join([INICIO, *partes, GLOBAL, FIN])


def separar(texto: str):
    """Devuelve (texto fuera de los bloques del pack, si había bloque)."""
    afuera, hubo = texto, False
    for ini, fin in [(re.escape(INICIO), re.escape(FIN)), *MARCAS_VIEJAS]:
        patron = re.compile(ini + r".*?" + fin, re.S)
        if patron.search(afuera):
            hubo = True
            afuera = patron.sub("", afuera)
    return afuera.strip(), hubo


def traer_no_redistribuibles(hacer):
    """Las skills sin licencia para redistribuir no van en el repo: se bajan de su fuente al instalar."""
    import json, subprocess
    fuentes = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    faltan = [n for n, f in fuentes.items() if f.get("redistribuir") is False and not (ROOT / "skills" / n / "SKILL.md").exists()]
    if faltan and not hacer:
        print(f"Con --aplicar se bajan de su fuente: {', '.join(faltan)}")
    elif faltan:
        print(f"Bajando de su fuente (no se redistribuyen): {', '.join(faltan)}")
        subprocess.run([sys.executable, str(ROOT / "scripts" / "sync.py"), *faltan], check=False)
    return sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())


def main():
    global PACK
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aplicar", action="store_true", help="hacer los cambios (sin esto solo muestra el plan)")
    ap.add_argument("--archivar", action="store_true", help="archivar las skills instaladas que no son del pack")
    ap.add_argument("--limpiar", action="store_true", help="sacar el texto viejo que está fuera del bloque del pack")
    a = ap.parse_args()
    hacer = a.aplicar
    PACK = traer_no_redistribuibles(hacer)

    instalados = [n for n, c in AGENTES.items() if c["casa"].exists()]
    print(f"Repo: {ROOT}\nSistema: {platform.system()}\nAgentes encontrados: {', '.join(instalados) or 'ninguno'}\nSkills del pack: {len(PACK)}\n")
    if not instalados:
        sys.exit("No encontré ningún agente instalado (~/.claude, ~/.codex, ~/.grok, ~/.gemini).")

    carpetas = sorted({c for n in instalados for c in AGENTES[n]["skills"]}, key=str)
    print("== Skills")
    for base in carpetas:
        nuevas, rehechas, choques = [], [], []
        for nombre in PACK:
            link, destino = base / nombre, ROOT / "skills" / nombre
            if enlace_correcto(link, destino):
                continue
            if es_enlace(link) or (link.exists() and apuntar_al_pack(link)):
                rehechas.append(nombre)
                if hacer:
                    link.unlink() if link.is_symlink() else os.rmdir(link)
                    enlazar(link, destino)
            elif link.exists():
                choques.append(nombre)
                if hacer and a.archivar:
                    mover_al_archivo(link, str(base.relative_to(HOME)).replace(os.sep, "_").lstrip("."))
                    enlazar(link, destino)
            else:
                nuevas.append(nombre)
                if hacer:
                    enlazar(link, destino)
        print(f"{base}: {len(nuevas)} nuevas, {len(rehechas)} enlaces rehechos"
              + (f", {len(choques)} ya instaladas de otra forma: {', '.join(choques)}" + ("" if a.archivar else " (se reemplazan con --archivar)") if choques else ""))

    print("\n== Skills que no son del pack")
    for base in [*carpetas, *[c for c in CARPETAS_VIEJAS if c.exists()]]:
        if not base.exists():
            continue
        vieja = base in CARPETAS_VIEJAS
        sobran = sorted(
            p.name for p in base.iterdir()
            if not p.name.startswith(".") and p.name not in SE_QUEDAN and (
                (p.is_symlink() and not p.exists())                                   # enlace roto
                or (vieja and (p / "SKILL.md").exists())                              # carpeta vieja: el pack llega por ~/.agents/skills
                or (not vieja and p.name not in PACK and (p / "SKILL.md").exists())))  # skill que no es del pack
        if not sobran:
            continue
        print(f"{base}: {len(sobran)} → {', '.join(sobran)}")
        if hacer and a.archivar:
            for n in sobran:
                mover_al_archivo(base / n, str(base.relative_to(HOME)).replace(os.sep, "_").lstrip("."))
    if not a.archivar:
        print("(no se tocan; con --aplicar --archivar se mueven a", ARCHIVO, ")")

    print("\n== Instrucciones globales")
    for n in instalados:
        f = AGENTES[n]["instrucciones"]
        viejo = f.read_text(encoding="utf-8") if f.exists() else ""
        afuera, hubo = separar(viejo)
        nuevo = bloque_para(n)
        if afuera and not a.limpiar:
            contenido = afuera + "\n\n" + nuevo + "\n"
        else:
            contenido = nuevo + "\n"
        estado = "sin cambios" if contenido == viejo else ("se actualiza" if f.exists() else "se crea")
        print(f"{f}: {estado}" + (f"; tiene {len(afuera.splitlines())} líneas propias fuera del bloque"
                                   + (" (se archivan y se sacan)" if a.limpiar else " (se conservan; --limpiar las saca)") if afuera else ""))
        if hacer and contenido != viejo:
            if f.exists():
                copia = ARCHIVO / "instrucciones" / f"{n}-{f.name}"
                copia.parent.mkdir(parents=True, exist_ok=True)
                if not copia.exists():  # la primera del día es la que sirve para volver atrás
                    shutil.copy2(f, copia)
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(contenido, encoding="utf-8")

    print("\n== Comandos del pack (bin/)")
    if platform.system() == "Windows":
        print("Windows: los comandos de bin/ son de Linux.")
    else:
        destino_bin = HOME / ".local" / "bin"
        for exe in sorted((ROOT / "bin").iterdir()):
            link = destino_bin / exe.name
            if enlace_correcto(link, exe):
                continue
            print(f"{link} → {exe}" + ("" if hacer else " (con --aplicar)"))
            if hacer:
                destino_bin.mkdir(parents=True, exist_ok=True)
                if link.exists() or link.is_symlink():
                    mover_al_archivo(link, "bin")
                enlazar(link, exe)

    print("\n== Programas que usan las skills")
    import subprocess
    ab = shutil.which("agent-browser")
    if ab:
        v = subprocess.run([ab, "--version"], capture_output=True, text=True).stdout.strip()
        print(f"agent-browser: {v} (skill navegador y social-fetch)")
    else:
        npm = shutil.which("npm")
        print("agent-browser: falta (lo usan las skills navegador y social-fetch)"
              + ("; se instala con npm" if npm else "; falta también Node/npm: instalalo primero"))
        if hacer and npm:
            subprocess.run([npm, "install", "-g", "agent-browser"], check=False)
            ab = shutil.which("agent-browser")
            if ab:
                subprocess.run([ab, "install"], check=False)
    perfiles = HOME / ".agent-browser" / "perfiles"
    hechos = sorted(p.name for p in perfiles.iterdir()) if perfiles.exists() else []
    faltan = [p for p in ("work", "ttshop") if p not in hechos]
    if faltan and platform.system() == "Windows":
        print(f"Perfiles del agente sin sesión todavía: {', '.join(faltan)}. Franco inicia sesión una vez con "
              f"python3 skills/navegador/scripts/perfil.py login <perfil> <url>")

    print("\n" + ("Listo." if hacer else "Nada cambió. Para aplicar: python3 scripts/setup.py --aplicar"))
    if hacer:
        print("Copias de seguridad y archivados en:", ARCHIVO)


if __name__ == "__main__":
    main()
