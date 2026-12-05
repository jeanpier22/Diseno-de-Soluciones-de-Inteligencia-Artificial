# Guía paso a paso: analizador de opiniones, de las palabras a una página en internet

**Curso:** Diseño de Soluciones de Inteligencia Artificial · CERTUS

Vas a entrenar en **Google Colab** tu propia red neuronal que decide si una opinión en español es **positiva o negativa**, la compararás con un **modelo de lenguaje preentrenado** (BERT), y desplegarás tu red en la nube con **Streamlit**.

## Los capítulos

| # | Capítulo | Tiempo | Qué logras |
|---|---|---|---|
| 0 | [Antes de empezar](guia/00_Antes_de_empezar.md) | 20 min | Entender cómo una red lee texto |
| 1 | [Entrenar y comparar en Colab](guia/01_Entrenar_en_Colab.md) | 40-50 min | Tu red, la comparación con BERT y `opiniones.keras` |
| 2 | [Crear el proyecto](guia/02_Crear_el_proyecto.md) | 30 min | Carpetas, librerías y prueba del modelo |
| 3 | [La aplicación y la prueba en local](guia/03_Aplicacion_y_prueba_local.md) | 25 min | Página con Streamlit |
| 4 | [Subir a GitHub y desplegar](guia/04_Subir_y_desplegar.md) | 30 min | Tu dirección en internet |
| 5 | [Reto por grupos](guia/05_Reto_por_grupos.md) | tarea | Opiniones de tu tema |
| 6 | [Problemas frecuentes](guia/06_Problemas_frecuentes.md) | consulta | Errores y soluciones |

👉 [Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Analizador_Opiniones/colab/Entrenar_Analizador_Opiniones_Colab.ipynb)

## Qué hay en esta carpeta

```
Guia_Analizador_Opiniones/
├── README.md
├── guia/              los capítulos
├── colab/             el cuaderno de entrenamiento y comparación
├── datos/             plantilla_opiniones.csv, para tus propias opiniones
└── proyecto_final/    app.py, analizador.py, probar_modelo.py, requirements.txt y el modelo
```

## Sobre los datos y el modelo incluido

Se entrenó con reseñas de hoteles de [punta-cana-spanish-reviews](https://huggingface.co/datasets/beltrewilton/punta-cana-spanish-reviews), publicado en Hugging Face con licencia MIT para fines académicos. El cuaderno las descarga; no se copian en esta carpeta. En una prueba acertó el **94.7 %** de 656 reseñas que no vio al entrenar. Con otros temas o con frases cortas puede acertar bastante menos.
