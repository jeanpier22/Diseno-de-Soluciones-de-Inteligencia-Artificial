"""Limpieza del texto y consulta a la red. Lo usan la API y el entrenamiento."""
import re


def limpiar(texto: str) -> str:
    """UNA sola funcion para entrenar y para predecir."""
    texto = str(texto).lower()
    texto = re.sub(r"[^a-záéíóúüñ0-9 ]+", " ", texto)  # quita signos y emojis
    return " ".join(texto.split())


def analizar(modelo, texto: str) -> float:
    """Probabilidad (0 a 1) de que la opinion sea positiva."""
    import tensorflow as tf

    lote = tf.constant([[limpiar(texto)]])
    return float(modelo.predict(lote, verbose=0)[0][0])


def palabras_desconocidas(modelo, texto: str) -> list:
    """Palabras que no estan en el vocabulario que aprendio la red."""
    vocabulario = set(modelo.get_layer("vectorizar").get_vocabulary())
    return [p for p in limpiar(texto).split() if p not in vocabulario]
