---
name: leaving-pr-comments
description: Formatea y publica comentarios en un PR en nombre de Franco (en Origin o GitHub), con encabezado de autoría del modelo y control de datos privados. Usala al comentar en un PR, responder hilos o justificar hallazgos de revisores o Bugbot. No para la descripción del PR (file-pr), mensajes de commit ni textos que Franco pidió publicar textuales.
---

# Leaving PR comments

Publica comentarios claros en un PR en nombre de Franco, en Origin (`origin pr`) o GitHub (`gh pr`) según la sección **PRs** de las instrucciones globales.

**Terminado cuando:** el comentario se publicó con `--body-file`, lleva exactamente el encabezado de autoría del modelo, pasó por `unslop` (sección **Escribir** de las instrucciones globales), no expone secretos ni datos privados, y comprobaste que quedó visible con el formato correcto. Si respondías un hilo para resolverlo, lo resolvés recién después de verificar que tu respuesta salió bien.

**Cuándo comentar:** solo cuando Franco lo pida o cuando haga falta responder un hallazgo o pregunta en una revisión (por ejemplo en `babysit-pr`). No dejes avisos de estado ("sigo esperando", "empecé a revisar").

## Formato de autoría

Todo comentario en nombre de Franco empieza con esta nota (se renderiza igual en Origin y en GitHub):

```md
> [!NOTE]
> 🤖 **<modelo> respondiendo en nombre de Franco**

Acá empieza el comentario.
```

- Usá el nombre público del modelo que escribió el comentario, tal como lo reporta el harness (por ejemplo `Claude Opus 5.5`, `GPT-6.2 Sol`, `Grok 4.7`). Si el harness no lo informa, poné solo el nombre del harness sin adivinar.
- La autoría va dentro de la nota y la respuesta fuera de ella, empezando la línea con el robot. Sin línea horizontal, título, firma al pie ni segunda autoría.
- Aplica a comentarios generales del PR, comentarios en línea, respuestas a Bugbot o a personas, y explicaciones antes de resolver o descartar un hallazgo.
- No aplica a la descripción del PR (ahí la autoría va al final; ver `file-pr`), a mensajes de commit ni a un texto que Franco pidió publicar textual.

## Contenido y privacidad

- Conclusión primero, respaldada con evidencia concreta (código, comportamiento, check o reproducción). Sin agradecimientos de compromiso ni relato de tu proceso.
- Antes de publicar, revisá todo el comentario (incluidas citas y adjuntos) para no filtrar secretos ni datos privados: tokens, teléfonos o emails de leads, montos de clientes.

## Publicar y comprobar

Escribí el texto a un archivo y publicalo con `--body-file` para que las citas (`> [!NOTE]`), las comillas y las líneas en blanco no se rompan al escapar en la shell:

- Origin: `origin pr comment <n> --body-file <archivo>`, o `origin pr thread reply <cth_…> <n> --body-file <archivo>` para responder un hilo.
- GitHub: `gh pr comment <n> --body-file <archivo>`.

Comprobá después que el comentario quedó publicado con el formato esperado. Recién entonces resolvé el hilo si corresponde.
