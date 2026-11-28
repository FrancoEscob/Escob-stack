---
name: leaving-pr-comments
description: Usala siempre que dejes un comentario en un PR, en Origin o en GitHub.
---

# Leaving PR comments

Todo comentario que dejes en nombre de Franco empieza con esta nota (se ve
igual en Origin y en GitHub):

```md
> [!NOTE]
> 🤖 **<modelo> respondiendo en nombre de Franco**

Acá empieza el comentario.
```

Usá el nombre público del modelo que escribió el comentario, el que reporta el
harness (por ejemplo `Claude Opus 5.5`, `GPT-6.1 Sol`, `Grok 4.7`). Si el
harness no lo dice, poné el nombre del harness. No adivines.

Antes de publicar, revisá el comentario entero, con citas y adjuntos, por
secretos y datos privados: tokens, teléfonos o emails de leads, montos de
clientes.

La autoría va dentro de la nota y la respuesta fuera de ella. La línea empieza
con el robot. Sin línea horizontal, título, firma al pie ni una segunda
autoría.

Va en los comentarios generales del PR, en los comentarios en línea, en las
respuestas a Bugbot o a personas, y en la explicación que dejás antes de
resolver o descartar un hallazgo. No va en la descripción del PR (ahí la
autoría va al final, ver `file-pr`), en los mensajes de commit ni en un texto
que Franco pidió publicar tal cual.

El comentario en sí, directo:

- La conclusión primero.
- Citá el código, el comportamiento, el check o la reproducción.
- Corto, sin relleno, sin "¡gracias!" de compromiso ni relato de lo que estás
  haciendo.
- Separá lo comprobado de lo que opinás.

Escribilo a un archivo y publicalo con `--body-file`, así las citas y las
líneas en blanco quedan como las ves:

- Origin: `origin pr comment <n> --body-file <archivo>`, o
  `origin pr thread reply <cth_…> <n> --body-file <archivo>` para un hilo.
- GitHub: `gh pr comment <n> --body-file <archivo>`.

Después, comprobá que el comentario quedó publicado. Resolvé un hilo solo
después de que tu respuesta salió bien.
