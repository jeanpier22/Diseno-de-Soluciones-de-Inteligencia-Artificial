# CLAUDE.md — Diseño de Soluciones de Inteligencia Artificial (CERTUS)

Curso de VI ciclo, 2026-2. Repositorio **público** con el material del curso y una web que lo publica.
Sitio: https://jeanpier22.github.io/Diseno-de-Soluciones-de-Inteligencia-Artificial/
Más detalle de estructura en `README.md`.

## Reglas de trabajo

- **Publicar siempre:** tras cada cambio de la web, commit + push a `main` sin que el usuario lo pida (GitHub Actions publica solo).
- **Mantener este archivo al día:** cada vez que se agregue o cambie algo (sesión, guía, práctica, regla), actualizar la sección "Estado del proyecto" y el "Historial" en el mismo commit.
- **Repo público:** nunca subir `_Docente/` ni nada con `SOLUCIONARIO` (ya en `.gitignore`).
- Idioma: español.
- Guías de despliegue de modelos: carpetas `backend/` y `frontend/` separadas y entrenamiento en local.
- Catálogo de la web: el único archivo a editar es `web/src/data/practicas.js`.

## Estructura

- `Presentaciones/` — diapositivas .pptx de las sesiones y de estudio (`Redes_Neuronales_y_CNN`)
- `Cuadernos/` — cuadernos de Colab
- `Sesion1/` — PDF, `links.txt` y `tokens.ipynb`
- `Practicas/` — guía, cuaderno y dataset por práctica calificada (`Semana3y4`)
- `Examen/` — datasets del examen y `generar.py`
- `Guias/` — guías paso a paso: `Guia_Agente_LangChain`, `Guia_Despliegue_Paso_a_Paso`, `Guia_Red_Neuronal_Imagenes`, `Guia_Clasificador_Residuos`, `Guia_Analizador_Opiniones`
- `Proyectos/` — `Proyecto_API_Modelo`
- `web/` — sitio React + Tailwind (Vite); archivos servidos en `web/public/material/` y `web/public/practicas/`
- `_Docente/` — solo docente, no se versiona

## Publicar contenido nuevo

1. Copiar archivos a `web/public/material/<id>/` o `web/public/practicas/<id>/`.
2. Añadir la entrada en `web/src/data/practicas.js`.
3. Commit + push a `main`.

Desarrollo local: `cd web && npm install && npm run dev`.

## Estado del proyecto

- Sesión 1: fundamentos de IA y LLM (PDF de 40 diapositivas, cuaderno de tokens y embeddings, enlaces).
- Sesiones 3–6: presentaciones .pptx (Python/EDA, ingeniería de características, modelos y evaluación, del modelo a la API).
- Sesión 5: cuadernos por modelo (lineales, árboles, boosting, SVM) y de evaluación.
- Guías: despliegue paso a paso, agente/chatbot LangChain (solo local y ngrok), primera red neuronal (CNN de dígitos, FastAPI, lienzo web).
- Portada de la web organizada por sesiones, prácticas, guías y recursos.
- Presentación de estudio `Presentaciones/Redes_Neuronales_y_CNN.pptx` (54 diapositivas): teoría de redes neuronales y CNN con 8 ejemplos de cálculo resueltos, 8 ejercicios con respuestas y el puente a la guía de la CNN de dígitos. Publicada en la web como material `redes-neuronales` (PDF + PPTX).
- Guía clasificador de residuos (`Guias/Guia_Clasificador_Residuos`, material `guia-clasificador-residuos`): transfer learning con MobileNetV2, Streamlit, GitHub y Streamlit Community Cloud, reto por grupos. Modelo incluido entrenado con TrashNet (papel, plástico, vidrio; 89 % en prueba).
- Guía analizador de opiniones (`Guias/Guia_Analizador_Opiniones`, material `guia-analizador-opiniones`): entrenamiento en local, `backend/` (FastAPI) y `frontend/` (HTML) separados, comparación con BERT, ngrok y Render, reto por grupos. Red propia con reseñas de hoteles (MIT; 94.7 % en prueba).

## Historial

- 2026-12-05: el analizador de opiniones se rehace sin Streamlit ni Colab (entrenamiento local + backend + frontend). Probado en local; falta un despliegue real en Render. La guía de residuos sigue con Colab y Streamlit.
- 2026-12-05: nueva guía del analizador de opiniones. Probada en local; falta verificar el cuaderno en Colab y un despliegue real.
- 2026-12-05: nueva guía del clasificador de residuos. Probada en local; falta verificar el cuaderno en Colab y un despliegue real en Streamlit Community Cloud.
- 2026-11-30: diapositivas Redes_Neuronales_y_CNN (54: incluye 10 diapositivas de lectura con texto explicativo de cada concepto y 2 sobre funciones de activación) con ejemplos de cálculo; guía de despliegue en la nube de la CNN sigue pendiente (la guía llega hasta ngrok).
- 2026-11-30: se crea este CLAUDE.md (estado resumido a partir de los commits hasta `b201743`).
