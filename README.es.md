# Habilidades de IA 2027

[![Habilidades de IA 2027: practica y demuestra el resultado](guia/assets/capa/capa.png)](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Video: [en la guía](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/es/#video) (en portugués; la versión de YouTube se agregará cuando se publique)

## Qué es

**Quieres saber si la IA de verdad te ayuda en el trabajo.** Habilidades de IA 2027 es un laboratorio gratuito para quienes ya han abierto un chat de IA y quieren aplicar el resultado en el trabajo. Vas a practicar con una tarea común: preparar una propuesta después de una reunión. El ejercicio sigue la propuesta hasta la revisión y la medición del tiempo. Para empezar, solo tienes que abrir esta página en un navegador. El laboratorio incluye:

- **las diez habilidades**: qué practicar y qué evidencia guardar, con tu progreso guardado
- **el caso de la propuesta**: tres situaciones simuladas y una calculadora que incluye el tiempo de revisión
- **el kit**: una ficha del piloto y tres casos de prueba para aplicar a tu tarea

En 2027, a medida que los modelos se encargan de más etapas de una tarea, escribir la instrucción es solo el comienzo. Verificar resultados, limitar acciones y medir el trabajo se vuelven parte de la rutina.

## 📖 Guía de uso

Guía completa (landing + paso a paso, sin nada técnico): **https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/es/**

Elige una tarea que tengas que rehacer a menudo, descubre qué habilidad necesitas practicar y ensaya un proceso que otras personas puedan verificar. La guía incluye diez prácticas, tres situaciones simuladas y una calculadora que tiene en cuenta el tiempo de revisión. Los archivos Markdown y CSV del kit usan ejemplos ficticios en portugués.

## Para empezar

Copia la instrucción, cambia los campos entre corchetes y pégala en el chat de IA autorizado para los datos de la tarea:

```text
Prepara un borrador de [entrega] para [público]. El objetivo es [resultado]. Usa solo [documentos o datos autorizados]. Un buen resultado debe cumplir [criterios verificables]. Evita [errores que obligan a rehacer el trabajo]. Si falta un dato indispensable, indica cuál. Al final, muestra de dónde salió cada dato importante y qué puntos requieren revisión humana.
```

---

## Instalación técnica

No hay nada que instalar para usar el laboratorio: la guía es una página estática y el progreso se guarda en el `localStorage` del navegador.

### Archivos

| Ruta | Qué es |
|---|---|
| `guia/index.html`, `guia/en/`, `guia/es/` | páginas publicadas (generadas; no las edites a mano) |
| `guia/assets/` | banners por idioma, foto principal y fotos de los perfiles |
| `guia/videos/` | videos 16:9 y 9:16 del proyecto, con portadas |
| `conteudo/pagina.html` | plantilla de la guía (CSS, esqueleto del estándar ARCKHÉ AI v2 y JavaScript) |
| `conteudo/pt.json`, `en.json`, `es.json` | todo el texto de la guía, con las mismas claves en los tres idiomas |
| `gerar.py` | une la plantilla y el texto y escribe las tres páginas |
| `kit/piloto.md` | ficha del piloto (encargo y tabla de resultados, en portugués) |
| `kit/casos.csv` | tres casos de prueba: normal, sin precio y excepción (en portugués) |
| `PLAYBOOK.md` | de la carpeta vacía al piloto, con el flujo en diagrama (en portugués) |

### Editar la guía

Modifica `conteudo/*.json` o `conteudo/pagina.html` y ejecuta:

```bash
python3 gerar.py
```

`gerar.py` usa Python 3 y la biblioteca estándar. No genera nada si un idioma tiene claves o listas distintas de las del portugués. Los videos de `guia/videos/` entran solos en la sección `#video` cuando el archivo existe.

## El proceso, de principio a fin

1. 🧠 Abre la [guía](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/es/) en el navegador. Marca lo que ya puedes demostrar y elige la primera práctica pendiente. El progreso se guarda en el propio navegador.
2. 🧠 Abre la [plantilla de la prueba piloto](kit/piloto.md) (en portugués). Elige una tarea recurrente y redacta el encargo.
3. 🧠 Ensaya con los [tres casos de prueba](kit/casos.csv). Compara el resultado observado con el esperado y cronometra la revisión.
4. 🧠 Sigue el [manual operativo](PLAYBOOK.md) (en portugués) y muestra el antes y el después a quienes usan el resultado.
5. ⚙️ Para editar la guía, modifica `conteudo/*.json` o `conteudo/pagina.html` y ejecuta `python3 gerar.py` (ver [Instalación técnica](#instalación-técnica)). Las páginas publicadas están en `guia/`, `guia/en/` y `guia/es/`.

## Ruta de práctica

- **Dirigir.** Haz una prueba con una tarea y redacta una solicitud verificable.
- **Verificar.** Reúne casos con resultados esperados y convierte las correcciones en criterios.
- **Operar.** Divide el trabajo en etapas, delimita los permisos y muestra el resultado con evidencias.

## Autoaprendizaje

Prueba un cambio por ronda. Guarda la versión del encargo y los resultados de todos los casos, incluidos los que empeoraron.

## Lecciones

La revisión humana forma parte del tiempo total. Un borrador rápido que requiere correcciones puede llevar más tiempo que el proceso anterior.
