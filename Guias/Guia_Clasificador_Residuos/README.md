# Guía paso a paso: clasificador de residuos, de tus fotos a una página en internet

**Curso:** Diseño de Soluciones de Inteligencia Artificial · CERTUS

Vas a entrenar en **Google Colab** una red que distingue **papel, plástico y vidrio** reutilizando una red ya entrenada (**transfer learning** con MobileNetV2), la convertirás en una página con **Streamlit** y la **desplegarás en la nube** con una dirección que podrás abrir desde cualquier celular.

> **Resultado final:** una dirección `https://tu-app.streamlit.app` donde subes o tomas una foto y la red dice qué material es.

## Los capítulos

| # | Capítulo | Tiempo | Qué logras |
|---|---|---|---|
| 0 | [Antes de empezar](guia/00_Antes_de_empezar.md) | 20 min | Entender la idea e instalar lo necesario |
| 1 | [Juntar y ordenar las fotos](guia/01_Juntar_las_fotos.md) | 45 min | Tu propio conjunto de fotos (o usar el de ejemplo) |
| 2 | [Entrenar en Colab](guia/02_Entrenar_en_Colab.md) | 30-40 min | Entrenar, evaluar y descargar `modelo.zip` |
| 3 | [Crear el proyecto](guia/03_Crear_el_proyecto.md) | 30 min | Carpetas, librerías y prueba de que el modelo carga |
| 4 | [La aplicación y la prueba en local](guia/04_Aplicacion_y_prueba_local.md) | 25 min | Página con Streamlit en tu computador |
| 5 | [Subir a GitHub](guia/05_Subir_a_GitHub.md) | 20 min | Tu proyecto en un repositorio público |
| 6 | [Desplegar en la nube](guia/06_Desplegar_en_Streamlit.md) | 20 min | Tu dirección en internet |
| 7 | [Reto por grupos](guia/07_Reto_por_grupos.md) | tarea | Tu propio tema, desplegado |
| 8 | [Problemas frecuentes](guia/08_Problemas_frecuentes.md) | consulta | Errores y soluciones |

## Abrir el cuaderno de entrenamiento

👉 [Abrir en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Clasificador_Residuos/colab/Entrenar_Clasificador_Residuos_Colab.ipynb)

## Qué hay en esta carpeta

```
Guia_Clasificador_Residuos/
├── README.md
├── guia/              los capítulos, del 00 al 08
├── colab/             el cuaderno de entrenamiento
└── proyecto_final/    el proyecto completo, con un modelo ya entrenado
    ├── app.py             la página (Streamlit)
    ├── clasificador.py    prepara la foto y consulta la red
    ├── probar_modelo.py   comprobar que el modelo carga
    ├── requirements.txt
    └── modelo/
        ├── clasificador.keras
        └── clases.json
```

## Sobre el modelo incluido

Se entrenó con 1 577 fotos de **TrashNet** (G. Thung y M. Yang, [repositorio](https://github.com/garythung/trashnet), licencia MIT) y acertó el **89 %** de 239 fotos que no vio al entrenar. Son fotos de objetos sobre fondo claro: con fotos de otro estilo acertará menos. Por eso conviene entrenar con fotos propias.
