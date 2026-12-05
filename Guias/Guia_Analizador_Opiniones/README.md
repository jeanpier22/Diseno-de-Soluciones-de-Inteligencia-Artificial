# Guía paso a paso: analizador de opiniones, entrenado en tu PC y publicado en internet

**Curso:** Diseño de Soluciones de Inteligencia Artificial · CERTUS

Vas a entrenar **en tu computador** una red neuronal que decide si una opinión en español es **positiva o negativa**, servirla con un **backend** (FastAPI), usarla desde un **frontend** (HTML), compartirla con **ngrok** y desplegarla en **Render**.

## Los capítulos

| # | Capítulo | Qué logras |
|---|---|---|
| 0 | [Antes de empezar](guia/00_Antes_de_empezar.md) | Entender cómo una red lee texto |
| 1 | [Crear el proyecto](guia/01_Crear_el_proyecto.md) | Carpetas y entorno virtual |
| 2 | [Entrenar en tu computador](guia/02_Entrenar_en_local.md) | `opiniones.keras` |
| 3 | [Comparar con BERT](guia/03_Comparar_con_BERT.md) | Red propia frente a modelo preentrenado |
| 4 | [El backend](guia/04_Backend.md) | API con FastAPI |
| 5 | [El frontend y la prueba en local](guia/05_Frontend_y_prueba_local.md) | Página web conectada a la API |
| 6 | [Compartir con ngrok](guia/06_Compartir_con_ngrok.md) | Dirección temporal |
| 7 | [GitHub y Render](guia/07_GitHub_y_Render.md) | Dirección en internet |
| 8 | [Reto por grupos](guia/08_Reto_por_grupos.md) | Tu propio tema |
| 9 | [Problemas frecuentes](guia/09_Problemas_frecuentes.md) | Errores y soluciones |

## El proyecto

```
analizador-opiniones/
├── entrenamiento/      se usa en tu PC para crear el modelo
│   ├── entrenar.py
│   ├── comparar_bert.py
│   ├── plantilla_opiniones.csv
│   └── requirements.txt
├── backend/            la API
│   ├── app/ (main.py, analizador.py)
│   ├── modelo/opiniones.keras
│   ├── probar_modelo.py
│   └── requirements.txt
└── frontend/
    └── index.html      la página
```

La carpeta `proyecto_final` trae todo, con un modelo ya entrenado.

## Sobre los datos

Reseñas de hoteles de [punta-cana-spanish-reviews](https://huggingface.co/datasets/beltrewilton/punta-cana-spanish-reviews), publicado en Hugging Face con licencia MIT para fines académicos. El script las descarga; no se copian aquí.
