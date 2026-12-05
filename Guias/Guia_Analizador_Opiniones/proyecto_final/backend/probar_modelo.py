"""Comprueba que el modelo carga. Con tu frase:  python probar_modelo.py "me encanto" """
import sys
from pathlib import Path

import keras

from app.analizador import analizar

modelo = keras.saving.load_model(Path(__file__).parent / "modelo" / "opiniones.keras")
frases = sys.argv[1:] or ["Todo excelente, volveremos", "Pésimo servicio y habitación sucia"]
for frase in frases:
    print(f"{analizar(modelo, frase):6.1%} positiva  ·  {frase}")
