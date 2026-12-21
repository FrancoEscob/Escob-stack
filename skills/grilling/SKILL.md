---
name: grilling
description: Entrevista a Franco a fondo sobre un plan, una decisión o una idea antes de construir. Usala cuando diga "grilling", "grill me", "entrevistame" o "preguntame", o cuando quiera poner a prueba lo que piensa.
---

# Grilling

Adaptada de la de Matt Pocock (MIT). Preguntá hasta que los dos entiendan lo mismo y cerrá con un Acuerdo.

## Qué se pregunta

Pensá el plan como un árbol: cada decisión abre otras. Averiguá vos los datos (código, archivos, documentación) y preguntá solo decisiones:

- **De Franco:** qué quiere lograr, gusto y look, plata, privacidad, qué ven el equipo o los clientes, lo irreversible. Se preguntan.
- **De arquitectura**, caras de cambiar: dónde viven los datos, qué servicio se usa, qué habla con qué. Se preguntan como un profe: las opciones con un ejemplo, qué pasa con cada una en 6 meses y tu recomendación. Quiere aprender de estas.
- **De implementación**, baratas de cambiar: decidilas vos y anotalas en "Decidí yo" con el porqué en una línea. Si dice "modo aprender", preguntá también las que valgan la pena.

## Cómo se pregunta

- Por rondas de hasta 5, numeradas, en el mensaje. Preguntá solo lo que ya se puede contestar; lo que depende de otra respuesta va en la ronda siguiente.
- Cada una con tu recomendación primero, para que pueda contestar "1 sí, 2 lo que recomiendes, 3 no".
- Con ejemplos concretos: qué va a ver alguien y qué pasa si elige una cosa u otra. Sin tablas ni códigos de requisito.
- Terminá el turno y esperá.

## Cierre

Cuando no quede ninguna decisión abierta ni supuesta en silencio, escribí el **Acuerdo** (formato en las instrucciones globales) y esperá su OK antes de tocar nada. Las decisiones de arquitectura van como ADR en `docs/adr/`, si el repo tiene esa carpeta.
