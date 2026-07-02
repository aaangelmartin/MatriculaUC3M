# Planificador de matrícula · UC3M Ingeniería Informática (Leganés)

Planificador visual de horarios para el **Grado en Ingeniería Informática** de la UC3M, curso **2026/27** (plan 570).
Elige asignaturas y grupos y ve tu **horario semanal** en tiempo real, con detección de choques, exportación a
**calendario (.ics)** y a **PDF**, filtros por dificultad/modalidad, modo oscuro y una guía completa de matrícula.

Todos los datos (horarios por asignatura y grupo, día/hora/semanas/aula) están extraídos del **portal oficial**
`aplicaciones.uc3m.es/consultaHorarios` (plan 570, curso 2026/27) y verificados uno a uno.

## Dos versiones

| Archivo | Para quién | Contenido |
|---|---|---|
| **`index.html`** | Compañeros (general) | Todas las asignaturas de 1º y 2º + optativas/humanidades. Dificultad con perfil general de informática. |
| **`angel.html`** | Personal (Ángel) | Solo las 3 pendientes de 1º + todo 2º + optativas. Planes recomendados y dificultad con perfil dev. |

> Publicación en **GitHub Pages**: `index.html` en la raíz = versión de compañeros; se accede a la personal en `/angel.html`.

## Funcionalidades

- Calendario semanal real (bloques con **grupo · hora · semanas · aula**); clic en una clase abre su ficha con choques.
- **Choques por semanas**: solo marca conflicto si dos clases coinciden en las mismas semanas.
- **Selector de grupo** (pestañas 🇪🇸/🇬🇧) que aplica a todo el curso; color por asignatura; filtros por dificultad y modalidad.
- Exportar a **.ics** (Google/Apple, con el calendario académico 26/27) y a **PDF** (horizontal, un cuatrimestre por página).
- **Guía de matrícula** completa (cita, dedicación, grupos, prerrequisitos, optativas, becas MEC, cambio de plan 2025).

## Estructura del repositorio

```
index.html                     · versión compañeros (generada)
angel.html                     · versión personal (generada)
src/
  planificador.template.html   · plantilla (HTML/CSS/JS legible, con marcadores)
  build.py                     · genera index.html y angel.html a partir de la plantilla + datos
  data/                        · datos verificados (JSON) usados para generar los horarios
  horarios-oficiales/          · páginas HTML originales del portal UC3M (fuente de verdad)
datos-originales/              · Excel de partida (grupos y humanidades)
_archivo/                      · versiones antiguas (no usar)
```

## Regenerar los HTML

```bash
cd src
python3 build.py      # reescribe ../index.html y ../angel.html
```

## Aviso

Es una herramienta de ayuda para organizarse. Los horarios corresponden al curso 2026/27 según el portal oficial y
**pueden variar**: confirma siempre el horario definitivo y tu caso concreto en la Secretaría / Oficina de Estudiantes de la EPS.

---

Hecho por [Ángel Martín](https://aaangelmartin.com).
