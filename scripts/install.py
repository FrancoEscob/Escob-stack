#!/usr/bin/env python3
"""Enlaza las skills de este repo en las carpetas que leen los agentes.

    python3 scripts/install.py           # muestra qué haría, sin tocar nada
    python3 scripts/install.py --apply   # crea los enlaces

Destinos: ~/.claude/skills (Claude Code) y ~/.agents/skills (Codex, Antigravity y otros).
Nunca pisa una carpeta o archivo que ya exista: solo crea enlaces nuevos o rehace los que
ya apuntaban a este repo. Lo que esté instalado de otra forma lo informa y lo deja igual.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
apply = "--apply" in sys.argv
targets = [Path.home() / ".claude" / "skills", Path.home() / ".agents" / "skills"]

for base in targets:
    print(f"\n{base}")
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").exists():
            continue
        link = base / skill.name
        if link.is_symlink():
            if link.resolve() == skill.resolve():
                print(f"  = {skill.name} (ya enlazada)")
                continue
            if ROOT in link.resolve().parents:
                print(f"  ↻ {skill.name} (rehago el enlace)")
                if apply:
                    link.unlink()
                    link.symlink_to(skill)
                continue
            print(f"  ! {skill.name}: ya es un enlace a {link.resolve()}; no lo toco")
            continue
        if link.exists():
            print(f"  ! {skill.name}: ya existe una carpeta instalada de otra forma; no la toco")
            continue
        print(f"  + {skill.name}")
        if apply:
            base.mkdir(parents=True, exist_ok=True)
            link.symlink_to(skill)

if not apply:
    print("\nNada cambió. Para crear los enlaces: python3 scripts/install.py --apply")
