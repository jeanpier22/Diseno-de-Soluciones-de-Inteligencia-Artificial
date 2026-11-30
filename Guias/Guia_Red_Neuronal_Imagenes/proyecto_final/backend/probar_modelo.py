"""Prueba rapida: carga el modelo y predice con imagenes de ejemplo de MNIST."""
import keras
import numpy as np

modelo = keras.saving.load_model("modelo/digitos_cnn.keras")
print("Modelo cargado. Entrada esperada:", modelo.input_shape)

# Tomamos 5 imagenes de prueba de MNIST y comparamos con su respuesta real
(_, _), (x_test, y_test) = keras.datasets.mnist.load_data()
x = x_test[:5].reshape(-1, 28, 28, 1).astype("float32")

predicciones = modelo.predict(x, verbose=0).argmax(axis=1)
print("Reales:    ", y_test[:5])
print("Predichos: ", predicciones)
