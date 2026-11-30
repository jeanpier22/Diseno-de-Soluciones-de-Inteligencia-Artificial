# Guía paso a paso: tu primera red neuronal, de Google Colab a tu navegador y a tu celular

**Curso:** Diseño de Soluciones de Inteligencia Artificial · CERTUS

Esta guía te lleva **desde cero** hasta una **red neuronal convolucional (CNN)** que reconoce **números dibujados a mano**: la entrenas tú en **Google Colab**, la conviertes en una **API (FastAPI)** y la usas desde una **página con lienzo** donde dibujas con el dedo o el mouse. Al final la compartes con **ngrok** para probarla desde tu celular.

> **Resultado final:** una página en `http://localhost:8000` (y una dirección de ngrok para tu celular) donde dibujas un número y la red te dice cuál es, con su porcentaje de seguridad.

Es la misma estructura que la guía del chatbot: **cada comando está escrito y explicado, con lo que deberías ver**. Y **no necesitas pagar nada**: no hay claves ni saldo.

---

## Cómo usar esta guía

1. **Sigue los capítulos en orden.** Cada uno termina con una prueba; si no pasa, no avances.
2. **El entrenamiento está en un cuaderno de Colab** (Capítulo 1): se ejecuta celda por celda y explica cada paso.
3. **Copia y pega el código** de los recuadros. Respeta mayúsculas, espacios y comillas.
4. Si te pierdes, compara tus archivos con la carpeta **`proyecto_final`**.

## Los capítulos

| # | Capítulo | Tiempo | Qué logras |
|---|---|---|---|
| 0 | [Antes de empezar](guia/00_Antes_de_empezar.md) | 20 min | Entender qué es una red neuronal y qué construirás; instalar lo necesario |
| 1 | [Entrenar la red en Colab](guia/01_Entrenar_en_Colab.md) | 30-40 min | Entrenar la CNN (~99 %), probarla con tu letra y descargar `digitos_cnn.keras` |
| 2 | [Crear el proyecto y cargar el modelo](guia/02_Crear_el_proyecto.md) | 25 min | Carpetas, entorno virtual, librerías y prueba de que el modelo carga |
| 3 | [Crear la API](guia/03_Crear_la_API.md) | 30 min | Backend con FastAPI (`POST /predecir`) y preprocesamiento de la imagen |
| 4 | [Frontend y prueba en local](guia/04_Frontend_y_prueba_local.md) | 25 min | Página con lienzo para dibujar, conectada a la API |
| 5 | [Compartir con ngrok](guia/05_Compartir_con_ngrok.md) | 15 min | URL temporal para probar desde el celular |
| 6 | [Problemas frecuentes](guia/06_Problemas_frecuentes.md) | consulta | Tabla de errores y soluciones |

**Tiempo total aproximado:** 2 a 3 horas, con calma.

## Qué hay en esta carpeta

```
Guia_Red_Neuronal_Imagenes/
├── README.md              ← estás aquí
├── guia/                  los capítulos, del 00 al 06
├── colab/                 el cuaderno de Colab para entrenar la red
└── proyecto_final/        el proyecto completo (para comparar), con un modelo ya entrenado
```

## Abrir el cuaderno de entrenamiento

👉 [Abrir en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Red_Neuronal_Imagenes/colab/Entrenar_CNN_Digitos_Colab.ipynb)

## El proyecto de un vistazo

```
clasificador-digitos/
├── backend/
│   ├── app/
│   │   ├── preproceso.py      deja la imagen igual que MNIST (28x28, centrada)
│   │   └── main.py            la API (FastAPI): POST /predecir
│   ├── modelo/
│   │   └── digitos_cnn.keras  la red entrenada (sale de Colab)
│   ├── probar_modelo.py       comprobar que el modelo carga
│   └── requirements.txt
└── frontend/
    └── index.html             la página con lienzo
```

## Reglas de oro

1. 🎯 **Prepara la entrada igual que en el entrenamiento.** La mayoría de los fallos de un modelo desplegado vienen de ahí.
2. 🧪 **Mide con datos que la red nunca vio**, no con los de entrenamiento.
3. 🔁 **Activa el entorno** (`.venv\Scripts\activate`) en cada terminal nueva.
4. 🔌 **Cierra ngrok** cuando termines de probar.
