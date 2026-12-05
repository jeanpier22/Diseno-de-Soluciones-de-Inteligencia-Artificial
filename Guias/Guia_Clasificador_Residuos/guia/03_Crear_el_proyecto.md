# Capítulo 3 · Crear el proyecto

**Tiempo estimado:** 30 minutos.

## 3.1 · Carpetas

Crea la carpeta `clasificador-residuos` (fuera de OneDrive), ábrela en VS Code y deja esta estructura:

```
clasificador-residuos/
├── app.py                 (Capítulo 4)
├── clasificador.py
├── probar_modelo.py
├── requirements.txt
├── .gitignore
└── modelo/
    ├── clasificador.keras
    └── clases.json
```

Descomprime tu `modelo.zip` dentro del proyecto: debe quedar la carpeta `modelo` con los dos archivos.

## 3.2 · `requirements.txt`

Usa las versiones de `tensorflow` y `keras` que imprimió **tu** cuaderno:

```text
streamlit==1.66.1
tensorflow==2.21.0
keras==3.15.1
pillow==13.0.0
```

## 3.3 · `.gitignore`

```text
.venv/
__pycache__/
*.pyc
```

## 3.4 · Entorno virtual e instalación

En la terminal de VS Code (**Terminal → Nuevo terminal**):

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

✅ Verás `(.venv)` al inicio de la línea. La instalación tarda varios minutos.

⚠️ Si aparece *"la ejecución de scripts está deshabilitada"*:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## 3.5 · `clasificador.py`

```python
"""Carga el modelo y clasifica una foto. Lo usan app.py y probar_modelo.py."""
import json
from pathlib import Path

import keras
import numpy as np
from PIL import Image, ImageOps

CARPETA_MODELO = Path(__file__).parent / "modelo"
TAMANO = (224, 224)


def cargar_modelo():
    """Devuelve la red entrenada y la lista de clases, en el orden de sus salidas."""
    modelo = keras.models.load_model(CARPETA_MODELO / "clasificador.keras")
    clases = json.loads((CARPETA_MODELO / "clases.json").read_text(encoding="utf-8"))
    return modelo, clases


def preparar(imagen: Image.Image) -> Image.Image:
    """Deja la foto IGUAL que en el entrenamiento (la misma funcion del cuaderno)."""
    imagen = ImageOps.exif_transpose(imagen)      # respeta el giro del celular
    imagen = imagen.convert("RGB")                # sin transparencias
    return ImageOps.fit(imagen, TAMANO, Image.Resampling.BILINEAR)  # recorte central


def clasificar(modelo, clases, imagen: Image.Image):
    """Devuelve [(clase, probabilidad), ...] de la mas probable a la menos."""
    lote = np.asarray(preparar(imagen), dtype="float32")[None, ...]
    probabilidades = modelo.predict(lote, verbose=0)[0]
    pares = zip(clases, (float(p) for p in probabilidades))
    return sorted(pares, key=lambda par: par[1], reverse=True)
```

> 🧠 La función `preparar` es **la misma del cuaderno**. Si preparas la foto distinto al desplegar, el modelo falla aunque haya entrenado bien.

## 3.6 · `probar_modelo.py`

```python
"""Comprueba que el modelo carga. Con una foto:  python probar_modelo.py mi_foto.jpg"""
import sys

from PIL import Image

from clasificador import cargar_modelo, clasificar

modelo, clases = cargar_modelo()
print("Modelo cargado. Clases:", clases)

if len(sys.argv) > 1:
    for clase, probabilidad in clasificar(modelo, clases, Image.open(sys.argv[1])):
        print(f"  {clase:12s} {probabilidad:6.1%}")
```

Ejecuta (con una foto tuya copiada en la carpeta):

```powershell
python probar_modelo.py mi_foto.jpg
```

✅ **Deberías ver:** `Modelo cargado. Clases: [...]` y un porcentaje por clase.

👉 **Siguiente:** [Capítulo 4 · La aplicación](04_Aplicacion_y_prueba_local.md)
