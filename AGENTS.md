# AGENTS.md · Prètzhèt Ink / Escòla

Instrucciones para cualquier agente de código (Claude Code, Codex) que trabaje en este repositorio.
El encargo completo está en `ENCARGO.md`: léelo entero antes de tocar fichas, libro o app. `CLAUDE.md` dice lo mismo en corto.

## Qué es

El banco de ejercicios de fútbol base de Sergio. De los mismos archivos salen dos productos:

- **Escòla** («Era Escòla, by Prètzhèt Ink»): la app web con todo el banco, en `escola.efva.app`.
- **El libro**: los 1.000 mejores ejercicios, en PDF (`salida/libro/`).

Cada ejercicio es un archivo `ejercicios/<ID>.json` que alimenta las dos cosas.

## Estado (a 2026-12-15)

- **El banco está cerrado en 3.333 fichas exactas** y la cola de creación está terminada (`estado/progreso.md`).
  Las tareas programadas de los carriles A y B que describe `ENCARGO.md` ya no tienen nada que hacer.
- No se crean ejercicios nuevos ni inventados. Si entra uno mejor, es **cambiándolo por otro** y anotándolo en
  `estado/progreso.md` (apartado «Cambios por calidad» de `ENCARGO.md`). Nunca saques uno del libro sin decírselo a Sergio.
- El libro ya está montado con portada, interiores y contraportada. **No lo regeneres ni lo subas sin que Sergio lo pida.**

## Ramas y publicación

- Solo existe `main`. Cloudflare construye cada `push` a `main` (comprobación «Workers Builds: pretzhet-ink» en
  GitHub) y, según `web/LEEME.md`, publica la carpeta `web/` en `escola.efva.app`.
- Forma de trabajar: rama corta desde `main` › pull request › fusionar. Sergio quiere ver cada cambio publicado.
- `python3 motor/build_app.py` regenera la app y la copia sola a `web/index.html` y `web/svg/`: lo que subas ahí es lo
  que verá la gente. Abre la app en un navegador y compruébala antes de subirla.

## Cómo trabajar con Sergio

- Sergio no programa. Explícale en castellano llano qué has cambiado y qué va a ver distinto. Sin jerga y sin pedirle
  que use la terminal.
- Lo que haya que hacer en un panel (Cloudflare, GitHub, Supabase) se le da en pasos, uno a uno, con el nombre exacto
  de cada botón. Puede estar con el iPhone, sin ordenador delante.
- Escribe siempre en español. El nombre de la app va en aranés («Era Escòla»); no lo traduzcas.
- En un trabajo normal, si dudas, pregúntale. La orden de «no preguntar y marcar como (propuesta)» de `ENCARGO.md`
  es solo para las ejecuciones programadas.

## Reglas para agentes

- **Palabras propias.** Las fichas se escriben sin copiar frases ni diagramas de las fuentes, con la fuente indicada.
  Lo que no venga en la fuente se marca como «(propuesta)».
- **`fuentes/` es material de terceros para uso personal: no se redistribuye.** No añadas más PDF, vídeos ni textos de
  pago al repositorio.
- **Atención:** `README.md` dice que este repositorio es privado, pero a 2026-12-15 está público en GitHub. Mientras
  Sergio no lo resuelva, no subas nada que no deba verse desde fuera.
- **Ni claves ni códigos en el repositorio.** La clave de `motor/cifrar_web.mjs` va por la variable `PI_CLAVE`. Los
  códigos de activación de la app no se escriben en ningún archivo.
- Las cuentas, los favoritos y las sesiones de la app van con Supabase: la app llama a `validate_code` y `redeem_code` y
  usa las tablas `favorites` y `training_sessions`. Su definición no está en este repositorio; vive en el proyecto de
  Supabase. Si un cambio la toca, díselo a Sergio antes.
- No toques `estado/cola.json` ni `datos/` salvo lo que diga `ENCARGO.md`.
- Anota lo que hagas en `estado/progreso.md` (fecha, qué fichas, qué decisiones).

## Estructura

```
ENCARGO.md             encargo completo: formato de las fichas y de los diagramas, criterios de Sergio
ejercicios/            las 3.333 fichas (una por ejercicio)
ejercicios_descartados/  fichas eliminadas y su motivo (no se rehacen)
datos/                 base maestra (Excel), referencias.json, seleccion.json (los 1.000 del libro), modelo de ficha
fuentes/               PDF, textos e imágenes de las fuentes (uso personal)
estado/                cola.json (orden de trabajo, terminado), progreso.md (registro), revision_maqueta.txt
motor/                 ficha_engine.py y diagram_core.py (diagramas y plantillas), build_app.py, build_book.py,
                       build_extras.py (portada e interiores), app_template.html (la app), cifrar_web.mjs
recursos/              logos e iconos
salida/                app y libro generados
web/                   lo que se publica: index.html y svg/ (los genera build_app.py)
```

## Comandos

```
python3 motor/build_app.py                    # regenera la app (salida/app/ y web/)
python3 motor/build_book.py --tanda ID1,ID2   # libro completo + PDF y vista de las páginas de esas fichas
python3 motor/build_book.py --solo-extras     # solo portada, interiores y contraportada (rápido)
```

El libro necesita `google-chrome`, `pdfunite` y `pdftoppm` instalados (y `playwright` para la revisión automática de la
maqueta). El repositorio es grande (más de 10.000 archivos y un PDF de casi 100 MB): mejor un clon superficial.
