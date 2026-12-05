# Capítulo 0 · Antes de empezar

## 0.1 · ¿Qué vamos a construir?

```
 reseñas ─► Google Colab ─► opiniones.keras ─► app.py ─► GitHub ─► Streamlit Community Cloud
             (entrenar y comparar)
```

## 0.2 · ¿Cómo lee texto una red neuronal?

Una red solo calcula con números.

| Paso | Ejemplo |
|---|---|
| 1. Limpiar | `¡La comida llegó FRÍA!` → `la comida llegó fría` |
| 2. Vocabulario | cada palabra conocida tiene un número; la desconocida es `1` |
| 3. Embedding | cada número pasa a ser una lista de 64 valores que la red aprende |
| 4. Convolución | mira grupos de 3 palabras seguidas |
| 5. Salida | un valor de 0 (negativa) a 1 (positiva) |

| Palabra | En simple |
|---|---|
| **Token** | Cada pedazo en que se parte el texto (aquí, una palabra) |
| **Vocabulario** | Las palabras que la red conoce |
| **Embedding** | La representación numérica de una palabra |
| **Modelo de lenguaje preentrenado** | Red grande que ya aprendió de muchísimo texto (por ejemplo, BERT) |

## 0.3 · Lo que necesitas

Cuenta de Google (Colab), **Python 3.12** (marca *Add python.exe to PATH* al instalar), **Visual Studio Code**, cuenta de **GitHub** y acceso a <https://share.streamlit.io>.

👉 **Siguiente:** [Capítulo 1 · Entrenar y comparar en Colab](01_Entrenar_en_Colab.md)
