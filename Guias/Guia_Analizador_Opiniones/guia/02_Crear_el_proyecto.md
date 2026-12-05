# Capítulo 2 · Crear el proyecto

Crea la carpeta `analizador-opiniones` (fuera de OneDrive) y ábrela en VS Code:

```
analizador-opiniones/
├── app.py               (Capítulo 3)
├── analizador.py
├── probar_modelo.py
├── requirements.txt
├── .gitignore
└── modelo/
    └── opiniones.keras  (el que descargaste de Colab)
```

## `requirements.txt`

Usa las versiones de `tensorflow` y `keras` que imprimió **tu** cuaderno:

```text
streamlit==1.66.1
tensorflow==2.21.0
keras==3.15.1
```

## `.gitignore`

```text
.venv/
__pycache__/
*.pyc
```

## Entorno virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

⚠️ Si dice que la ejecución de scripts está deshabilitada: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## `analizador.py`

```python
"""Carga el modelo y analiza una opinion. Lo usan app.py y probar_modelo.py."""
import re
from pathlib import Path

import keras
import tensorflow as tf

RUTA_MODELO = Path(__file__).parent / "modelo" / "opiniones.keras"


def limpiar(texto: str) -> str:
    """Deja el texto IGUAL que en el entrenamiento (la misma funcion del cuaderno)."""
    texto = str(texto).lower()
    texto = re.sub(r"[^a-záéíóúüñ0-9 ]+", " ", texto)  # quita signos y emojis
    return " ".join(texto.split())


def cargar_modelo():
    return keras.models.load_model(RUTA_MODELO)


def analizar(modelo, texto: str) -> float:
    """Probabilidad (0 a 1) de que la opinion sea positiva."""
    lote = tf.constant([[limpiar(texto)]])
    return float(modelo.predict(lote, verbose=0)[0][0])


def palabras_desconocidas(modelo, texto: str) -> list:
    """Palabras que no estan en el vocabulario que aprendio la red."""
    vocabulario = set(modelo.get_layer("vectorizar").get_vocabulary())
    return [p for p in limpiar(texto).split() if p not in vocabulario]
```

> 🧠 `limpiar` es **la misma función del cuaderno**. Si limpias distinto al desplegar, la red recibe palabras que no reconoce.

## `probar_modelo.py`

```python
"""Comprueba que el modelo carga. Con tu frase:  python probar_modelo.py "me encanto" """
import sys

from analizador import analizar, cargar_modelo

modelo = cargar_modelo()
frases = sys.argv[1:] or ["Todo excelente, volveremos", "Pésimo servicio y habitación sucia"]
for frase in frases:
    print(f"{analizar(modelo, frase):6.1%} positiva  ·  {frase}")
```

```powershell
python probar_modelo.py
```

✅ **Deberías ver:** la frase elogiosa con un porcentaje alto y la queja con uno bajo.

👉 **Siguiente:** [Capítulo 3 · La aplicación](03_Aplicacion_y_prueba_local.md)
