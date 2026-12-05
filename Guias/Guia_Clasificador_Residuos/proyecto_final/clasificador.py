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
