#!/usr/bin/env python3
"""Trae cada skill desde su fuente original (sources.json) a skills/<nombre>/.

    python3 scripts/sync.py            # todas
    python3 scripts/sync.py animate    # una o varias por nombre

Clona cada repo una sola vez (superficial, en una carpeta temporal), copia la carpeta de la skill
y anota el commit exacto en sources.lock.json. Las licencias de terceros quedan en licenses/.
"""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = json.loads((ROOT / "sources.json").read_text())
LOCK_PATH = ROOT / "sources.lock.json"
lock = json.loads(LOCK_PATH.read_text()) if LOCK_PATH.exists() else {}
wanted = sys.argv[1:] or list(SOURCES)
unknown = [n for n in wanted if n not in SOURCES]
if unknown:
    sys.exit(f"No están en sources.json: {', '.join(unknown)}")

def run(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()

tmp = Path(tempfile.mkdtemp(prefix="skills-sync-"))
clones = {}
try:
    for name in wanted:
        src = SOURCES[name]
        dest = ROOT / "skills" / name
        if "local" in src:
            origin = Path(os.path.expanduser(src["local"]))
            if not (origin / "SKILL.md").exists():
                print(f"  ! {name}: no encuentro {origin}/SKILL.md, la dejo como está")
                continue
            try:
                commit = run("git", "rev-parse", "HEAD", cwd=origin)
            except subprocess.CalledProcessError:
                commit = None
            entry = {"local": src["local"], "commit": commit}
        else:
            key = (src["repo"], src["ref"])
            if key not in clones:
                target = tmp / f"{src['repo'].replace('/', '__')}__{src['ref']}"
                run("git", "clone", "--quiet", "--depth", "1", "--branch", src["ref"], f"https://github.com/{src['repo']}.git", str(target))
                clones[key] = target
                lic = next((p for p in ("LICENSE", "LICENSE.md", "LICENSE.txt") if (target / p).exists()), None)
                if lic and src.get("license") not in (None, "propia"):
                    (ROOT / "licenses").mkdir(exist_ok=True)
                    shutil.copy(target / lic, ROOT / "licenses" / f"{src['repo'].replace('/', '__')}.txt")
            origin = clones[key] / src["path"]
            commit = run("git", "rev-parse", "HEAD", cwd=clones[key])
            entry = {"repo": src["repo"], "ref": src["ref"], "path": src["path"], "commit": commit}
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(origin, dest, ignore=shutil.ignore_patterns(".git", "*.zip", "node_modules"))
        if src.get("description"):
            # Solo cambia cuándo se activa: el cuerpo sigue llegando de la fuente.
            skill_md = dest / "SKILL.md"
            text = skill_md.read_text()
            lines = text.split("\n")
            idx = next(i for i, l in enumerate(lines) if l.startswith("description:"))
            end = idx + 1
            while end < len(lines) and lines[end].startswith((" ", "\t")):
                end += 1
            lines[idx:end] = ["description: " + json.dumps(src["description"], ensure_ascii=False)]
            skill_md.write_text("\n".join(lines))
            entry["description_override"] = True
        if src.get("invocacion_automatica"):
            # El autor la dejó solo manual; acá se habilita para que el agente la use sola.
            skill_md = dest / "SKILL.md"
            skill_md.write_text("\n".join(l for l in skill_md.read_text().split("\n") if not l.startswith("disable-model-invocation:")))
            oa = dest / "agents" / "openai.yaml"
            if oa.exists():
                oa.write_text(oa.read_text().replace("allow_implicit_invocation: false", "allow_implicit_invocation: true"))
            entry["invocacion_automatica"] = True
        lock[name] = entry
        print(f"  ✓ {name}  ({(entry.get('commit') or 'sin git')[:7]})")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

LOCK_PATH.write_text(json.dumps(dict(sorted(lock.items())), indent=2, ensure_ascii=False) + "\n")
