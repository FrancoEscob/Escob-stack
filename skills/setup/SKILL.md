---
name: setup
description: Instala o actualiza en esta máquina el pack de skills de Franco y las instrucciones globales de cada agente (Claude Code, Codex, Grok, Gemini/Antigravity), en Linux o Windows. Usala cuando Franco diga "setup", pida instalar o actualizar sus skills, configure una compu o un agente nuevo, o te pase el repo Escob-stack.
---

# Setup del pack

El repo `Escob-stack` (github.com/FrancoEscob/Escob-stack, público) tiene todas las skills de Franco y el bloque de instrucciones que leen todos sus agentes. Instalarlo es dejar a cada agente de esta máquina leyendo exactamente eso: las skills enlazadas desde el repo (una sola copia real, así un `git pull` actualiza a todos) y el bloque común escrito en las instrucciones globales de cada uno.

El trabajo mecánico lo hace `scripts/setup.py`. Tu parte es prepararlo, mostrarle a Franco lo que va a pasar en palabras simples, pedirle las dos decisiones que son suyas y comprobar que quedó bien.

## 1. Tener el repo al día

- Si no está clonado: `git clone https://github.com/FrancoEscob/Escob-stack.git ~/Projects/Escob-stack` (en Windows, `%USERPROFILE%\Projects\Escob-stack`). Si `git` pide credenciales, `gh auth login` primero.
- Si ya está: `git -C <repo> pull`. Si tiene cambios sin guardar, mostráselos a Franco antes de tocar nada.
- En Windows, activá el Modo de desarrollador y corré `git config --global core.symlinks true` antes de clonar: algunos repos de proyecto guardan sus skills con enlaces (`.claude/skills/<skill>` apunta a `.agents/skills/<skill>`), y sin eso Git los baja como archivos de texto.
- Hace falta Python 3 (`python3`, o `py -3` en Windows). Si no está, instalalo con el gestor del sistema (`winget install Python.Python.3` en Windows) o pedile a Franco que lo instale.

## 2. Ver el plan

Corré `python3 scripts/setup.py` desde el repo. No cambia nada: lista los agentes que encontró, qué skills va a enlazar en cada carpeta, las skills instaladas que no son del pack y si cada archivo de instrucciones tiene texto propio fuera del bloque del pack.

## 3. Las dos decisiones de Franco

Contale el plan en pocas líneas y preguntale, con tu recomendación:

1. **Las skills que no son del pack** (el script las lista por carpeta): ¿se archivan? Archivar las saca de la vista de los agentes y las guarda en `~/.skills-archivo/<fecha>/`, de donde se pueden volver a poner. Si alguna se usa en un proyecto puntual, conviene que viva en la carpeta `.claude/skills/` o `.agents/skills/` de ese proyecto y no en el usuario.
2. **El texto viejo fuera del bloque** en cada archivo de instrucciones: mostráselo. Si el bloque del pack ya cubre lo mismo, recomendá limpiarlo; si es algo propio que quiere conservar, decile que lo pase al repo (`global/agentes/<agente>.md`) para que quede en todas sus máquinas.

## 4. Aplicar

`python3 scripts/setup.py --aplicar`, sumando `--archivar` y `--limpiar` según lo que haya decidido. Nada se borra: las copias de seguridad quedan en `~/.skills-archivo/<fecha>/`.

## 5. Comprobar

- En cada carpeta de skills que nombró el script, una skill del pack abre su `SKILL.md` y apunta al repo.
- Cada archivo de instrucciones tiene el bloque entre `<!-- Escob-stack: inicio` y `<!-- Escob-stack: fin -->`.
- Volvé a correr `python3 scripts/setup.py`: tiene que decir que no hay nada nuevo para enlazar ni actualizar.
- El script instala `agent-browser` si falta (necesita Node/npm). En Windows, si avisa que los perfiles del agente `work` o `ttshop` no tienen sesión, decile a Franco qué sitios usa cada uno y que inicie sesión una vez con `python3 skills/navegador/scripts/perfil.py login <perfil> <url>` (se abre una ventana visible).

Cerrá con el formato de estado de las instrucciones globales.

## Mantener el pack (solo en el repo)

- Las skills de terceros se traen de su fuente con `python3 scripts/sync.py` (todas o por nombre). De dónde sale cada una está en `sources.json`; con un campo `description` ahí se cambia solo cuándo se activa, sin tocar el resto.
- Las propias se editan en `skills/<nombre>/`; `visual-cognitive-load` se edita en su propio repo y se trae con `sync.py`.
- El bloque común se edita en `global/GLOBAL.md`, y lo propio de cada agente en `global/agentes/<agente>.md`.
- Después de cualquier cambio: commit y push, y en cada máquina `git pull` más `python3 scripts/setup.py --aplicar`.
