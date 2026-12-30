---
name: limpieza
description: Revisa y limpia lo que dejaron olvidado los agentes en la máquina de Franco (worktrees, volúmenes e imágenes de Docker, cachés, procesos viejos) sin perder trabajo ni historial. Usala cuando Franco pida limpiar la PC, liberar espacio o saber qué ocupa el disco, cuando quede poco lugar, y al cerrar un trabajo que creó worktrees o contenedores.
---

# Limpieza

```sh
python3 scripts/revisar.py            # informe, no borra nada
python3 scripts/revisar.py --quitar   # quita los worktrees de los que no se pierde nada
python3 scripts/revisar.py --restos   # borra lo que se regenera solo y nadie usa hace 14 días
```

`--quitar` alcanza a los worktrees sin actividad en 2 días que no tienen cambios sin guardar y cuyo contenido ya está publicado o en la rama principal, también si el PR se mergeó con squash. Las ramas quedan en su repo. Los `.env` que no son iguales a los del repo se copian a `~/respaldos/`. Si hay otro archivo que git ignora, como una base de datos local, el worktree queda y el script dice por qué.

`--restos` alcanza a los `.next` de proyectos quietos, las versiones viejas de Claude, Codex y Convex, la caché de `npx` y los registros viejos de T3. Nunca borra la versión en uso. Las capturas de T3 quedan, porque los hilos viejos las muestran.

**Terminado cuando:** corriste el informe de nuevo, le dijiste a Franco cuánto espacio libre había y cuánto hay, y lo que quedó pendiente está en una lista con tamaño y motivo.

## Qué podés borrar

| Sin preguntar | Preguntando antes, con tamaño y contenido | Nunca |
|---|---|---|
| Lo que quitan `--quitar` y `--restos` | Volúmenes de Docker: pueden tener datos | Chats y bases de T3, Claude y Codex |
| Contenedores parados | Worktrees con cambios o commits sin publicar | `~/.t3/userdata` |
| Lo que creaste vos en este hilo | Cachés, videos, descargas, papelera | Carpetas que otro proceso está usando |

## Antes de borrar

- **Abrí la carpeta. El nombre engaña.** El motor de Fang, sin otra copia, vivía en una carpeta de scratch llamada "rewrite-hyprcap". Una "galería de videos" tenía 2 GB de guías y pruebas.
- **Buscá quién la usa:** `grep` de la ruta en los proyectos, `git worktree list` y procesos con esa carpeta abierta.
- **Si encontrás algo distinto de lo que le describiste a Franco, su permiso ya no vale para eso.** Contale qué es.
- **Medí con `df` antes y después.** `du` cuenta de más cuando los archivos están enlazados, como pasa con pnpm.

## De dónde sale la basura

| Qué queda | Por qué | Cómo se evita |
|---|---|---|
| Worktrees | T3 crea uno por hilo o subagente y nadie los quita al terminar | Correr `--quitar` al cerrar el trabajo |
| Varios worktrees por hilo | El proyecto `scratch` reúne muchos repos, y un hilo con worktree los copia todos | Abrir el hilo en el proyecto del repo |
| Volúmenes sin nombre | `docker rm -f` borra el contenedor de Postgres y deja sus datos | `docker rm -fv` |
| Imágenes `eve-sandbox-template` | `eve dev` arma plantillas nuevas y deja las anteriores | `docker image prune -a` cuando no hay nada corriendo |
| Copias enteras de un repo en `out/` | Un agente clona en vez de crear una rama | `git worktree add`, y quitarlo al integrar |

El sistema ya tiene tope para los informes de caídas y los registros (300 MB cada uno) y borra los paquetes viejos todas las semanas.
