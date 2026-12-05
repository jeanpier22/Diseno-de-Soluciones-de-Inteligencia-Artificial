"""Comprueba que el modelo carga. Con una foto:  python probar_modelo.py mi_foto.jpg"""
import sys

from PIL import Image

from clasificador import cargar_modelo, clasificar

modelo, clases = cargar_modelo()
print("Modelo cargado. Clases:", clases)

if len(sys.argv) > 1:
    for clase, probabilidad in clasificar(modelo, clases, Image.open(sys.argv[1])):
        print(f"  {clase:12s} {probabilidad:6.1%}")
