---
name: boat
description: Cómo correr trabajo pesado en un sandbox de boat.dev en vez de la máquina de Franco. Usala antes de un build, lint o tests del repo entero, algo con Docker, un servidor de desarrollo, un navegador para verificar lo que construiste o un render de video, y cuando Franco diga "usá boat".
---

# Boat

Cada agente tiene su propio sandbox con node, pnpm y Docker, así que nadie hace cola ni congela la máquina. Ayuda: `boat --help` y https://docs.boat.dev/cli-reference.

## Un comando suelto

```sh
boat run --environment <entorno> --push "$PWD" -- bash -lc 'pnpm install --frozen-lockfile && pnpm lint'
```

Copia la carpeta, corre el comando y borra el sandbox. Entran los cambios sin commitear; no entran `.git`, `.env*`, `node_modules` ni lo que git ignora.

## Para iterar

```sh
boat new --environment <entorno> --label agente=<tarea>
boat push <id> "$PWD"                              # después de cada cambio
boat exec <id> --cwd <carpeta> -- <comando>
boat host <id> <puerto>                            # URL https para abrir la app
boat delete <id>                                   # al terminar, siempre
```

## Reglas

- **Entorno:** el del proyecto si existe (`boat env list`); si no, `base`.
- **Claves:** nunca subas un `.env` real. Pasá variables de relleno con `-e`. Si una prueba necesita de verdad una clave, frená y avisá.
- **Git, `gh` y los PRs** siguen en la máquina. Si un script necesita el historial, traelo dentro del sandbox: `git init -q && git remote add origin <url> && git fetch -q origin main`. El sandbox tiene acceso a GitHub.
- **Hora:** si la prueba depende de ella, `-e TZ=America/Argentina/Cordoba`.
- **Mucha CPU o RAM:** `--type large`.
- **Cierre:** comprobá con `boat list` que no quedó ninguno tuyo. Los de otros hilos no se tocan.
