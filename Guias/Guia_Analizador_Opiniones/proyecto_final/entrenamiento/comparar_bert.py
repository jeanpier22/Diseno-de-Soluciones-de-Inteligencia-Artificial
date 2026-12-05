"""Compara tu red con un modelo de lenguaje preentrenado (BERT). Ejecutar despues de entrenar.py"""
import sys
import time
from pathlib import Path

import keras
import numpy as np
import pandas as pd
import tensorflow as tf
from transformers import pipeline

AQUI = Path(__file__).resolve().parent
BACKEND = AQUI.parent / "backend"
sys.path.insert(0, str(BACKEND))
from app.analizador import limpiar  # noqa: E402

FRASES = ["Todo excelente, volveremos", "Pésimo servicio y habitación sucia", "No está nada mal",
          "No me gustó la comida", "Qué rico esperar dos horas para entrar",
          "Bonito el local pero pésima la atención", "El cuarto estaba bien paja"]

modelo = keras.saving.load_model(BACKEND / "modelo" / "opiniones.keras")
print("Cargando BERT (la primera vez descarga cientos de MB)...")
bert = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")


def propia(textos):
    return modelo.predict(tf.constant([[limpiar(t)] for t in textos]), verbose=0).ravel()


def estrellas(textos):
    respuestas = bert(list(textos), truncation=True, max_length=512, batch_size=16)
    return np.array([int(r["label"][0]) for r in respuestas])


print("\n--- Frases difíciles ---")
for frase, p, e in zip(FRASES, propia(FRASES), estrellas(FRASES)):
    print(f"tu red {p:6.1%} positiva | BERT {e} estrellas  ·  {frase}")

muestra = pd.read_csv(AQUI / "resultados" / "prueba.csv")
muestra = muestra.sample(min(300, len(muestra)), random_state=1)
textos, reales = list(muestra.completo), muestra.positiva.to_numpy()

inicio = time.time()
mias = (propia(textos) >= 0.5).astype(int)
t_propia = time.time() - inicio
inicio = time.time()
e = estrellas(textos)
t_bert = time.time() - inicio
# 4-5 estrellas = positiva, 1-2 = negativa. Con 3 no decide, y cuenta como fallo.
de_bert = np.where(e >= 4, 1, np.where(e <= 2, 0, -1))

print(f"\n--- {len(textos)} reseñas de prueba ---")
print(pd.DataFrame({
    "precisión": [f"{np.mean(mias == reales):.1%}", f"{np.mean(de_bert == reales):.1%}"],
    "segundos": [round(t_propia, 1), round(t_bert, 1)],
    "parámetros": [f"{modelo.count_params():,}", f"{bert.model.num_parameters():,}"],
}, index=["tu red", "BERT"]))
print("BERT respondió 3 estrellas en", int((de_bert == -1).sum()), "reseñas")
