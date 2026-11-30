"""Convierte cualquier imagen con un digito en la entrada que espera la red.

La red se entreno con MNIST: imagenes de 28x28 en escala de grises, trazo blanco
sobre fondo negro, con el digito de unos 20 px de alto y centrado. Lo que dibuja
el usuario no es asi, asi que aqui lo dejamos igual que MNIST.
"""
import io

import numpy as np
from PIL import Image


def preparar(datos: bytes) -> np.ndarray:
    """bytes de una imagen -> arreglo (1, 28, 28, 1) con valores de 0 a 255."""
    img = Image.open(io.BytesIO(datos)).convert("L")  # escala de grises
    arr = np.asarray(img, dtype=np.float32)

    # MNIST es trazo claro sobre fondo oscuro. Si la imagen es al reves
    # (tinta oscura sobre papel blanco), la invertimos.
    if np.median(arr) > 127:
        arr = 255 - arr

    # Caja que contiene el trazo. Si no hay nada, no hay digito.
    ys, xs = np.where(arr > 50)
    if len(ys) == 0:
        raise ValueError("No se ve ningun trazo. Dibuja un digito.")
    recorte = arr[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]

    # Escalar para que el lado mayor mida 20 px, manteniendo la proporcion.
    alto, ancho = recorte.shape
    escala = 20 / max(alto, ancho)
    nuevo = Image.fromarray(recorte.astype(np.uint8)).resize(
        (max(1, round(ancho * escala)), max(1, round(alto * escala))), Image.LANCZOS
    )

    # Pegarlo en el centro de un lienzo negro de 28x28.
    lienzo = np.zeros((28, 28), dtype=np.float32)
    nh, nw = nuevo.height, nuevo.width
    arriba, izq = (28 - nh) // 2, (28 - nw) // 2
    lienzo[arriba : arriba + nh, izq : izq + nw] = np.asarray(nuevo)

    # Centrar por centro de masa (asi esta centrado MNIST).
    total = lienzo.sum()
    cy = (lienzo.sum(axis=1) * np.arange(28)).sum() / total
    cx = (lienzo.sum(axis=0) * np.arange(28)).sum() / total
    lienzo = np.roll(lienzo, (round(13.5 - cy), round(13.5 - cx)), axis=(0, 1))

    return lienzo.reshape(1, 28, 28, 1)
