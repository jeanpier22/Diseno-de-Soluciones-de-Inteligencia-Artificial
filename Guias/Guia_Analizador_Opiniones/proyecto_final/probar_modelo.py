"""Comprueba que el modelo carga. Con tu frase:  python probar_modelo.py "me encanto" """
import sys

from analizador import analizar, cargar_modelo

modelo = cargar_modelo()
frases = sys.argv[1:] or ["Todo excelente, volveremos", "Pésimo servicio y habitación sucia"]
for frase in frases:
    print(f"{analizar(modelo, frase):6.1%} positiva  ·  {frase}")
