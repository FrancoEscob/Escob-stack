#!/usr/bin/env python3
"""Perfiles del agente para agent-browser: una copia propia por tarea, con la sesión del perfil maestro.

    python3 perfil.py lista                      # perfiles maestros y copias abiertas
    python3 perfil.py login work https://x.com   # abre una ventana VISIBLE con el maestro para que Franco inicie sesión
    python3 perfil.py abrir work                 # copia el maestro y dice qué flags usar
    python3 perfil.py cerrar <sesion>            # cierra el navegador de esa sesión y borra su copia

Los maestros viven en ~/.agent-browser/perfiles/<nombre>; las copias, en ~/.agent-browser/copias/<sesion>.
Dos navegadores no pueden abrir el mismo perfil a la vez, por eso cada tarea trabaja sobre su copia.
Lo que se loguea o renueva en una copia no vuelve al maestro.
"""
import datetime, os, secrets, shutil, subprocess, sys
from pathlib import Path

BASE = Path.home() / ".agent-browser"
MAESTROS, COPIAS = BASE / "perfiles", BASE / "copias"
AB = shutil.which("agent-browser") or "agent-browser"
BLOQUEOS = ("SingletonLock", "SingletonSocket", "SingletonCookie", "lockfile")


def ab(*args):
    return subprocess.run([AB, *args], capture_output=True, text=True)


def abrir(nombre: str):
    maestro = MAESTROS / nombre
    if not maestro.exists():
        sys.exit(f"No existe el perfil '{nombre}'. Pedile a Franco que inicie sesión: python3 perfil.py login {nombre} <url>")
    sesion = f"{nombre}-{datetime.datetime.now():%m%d%H%M}-{secrets.token_hex(2)}"
    copia = COPIAS / sesion
    COPIAS.mkdir(parents=True, exist_ok=True)
    shutil.copytree(maestro, copia, ignore=shutil.ignore_patterns(*BLOQUEOS, "*Cache*", "Crashpad"))
    print(f"sesion={sesion}\nperfil={copia}\n\nUsá en cada comando:\n  agent-browser --session {sesion} --profile \"{copia}\" <comando>")
    print(f"Al terminar:\n  python3 {Path(__file__).resolve()} cerrar {sesion}")


def cerrar(sesion: str):
    ab("--session", sesion, "close")
    copia = COPIAS / sesion
    if copia.exists():
        shutil.rmtree(copia, ignore_errors=True)
    print(f"Cerrada {sesion}" + ("" if not copia.exists() else " (la copia no se pudo borrar del todo)"))


def login(nombre: str, url: str):
    maestro = MAESTROS / nombre
    maestro.mkdir(parents=True, exist_ok=True)
    sesion = f"login-{nombre}"
    r = ab("--session", sesion, "--profile", str(maestro), "--headed", "open", url)
    print(r.stdout or r.stderr)
    print(f"Se abrió una ventana con el perfil '{nombre}'. Cuando Franco termine de iniciar sesión:\n  agent-browser --session {sesion} close")


def lista():
    for titulo, d in (("Perfiles maestros", MAESTROS), ("Copias abiertas", COPIAS)):
        items = sorted(p.name for p in d.iterdir()) if d.exists() else []
        print(f"{titulo} ({d}): {', '.join(items) or 'ninguno'}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in {"lista", "abrir", "cerrar", "login"}:
        sys.exit(__doc__)
    {"lista": lambda: lista(), "abrir": lambda: abrir(a[1]), "cerrar": lambda: cerrar(a[1]),
     "login": lambda: login(a[1], a[2])}[a[0]]()
