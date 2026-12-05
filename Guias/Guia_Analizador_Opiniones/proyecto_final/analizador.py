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
