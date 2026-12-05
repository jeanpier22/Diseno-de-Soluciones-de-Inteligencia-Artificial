# Capítulo 2 · Entrenar en tu computador

Primero crea la función de limpieza. Está en el backend porque **la usan los dos**: el entrenamiento y la API.

## `backend/app/analizador.py`

```python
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
```

## `entrenamiento/entrenar.py`

```python
"""Entrena la red en tu computador y la guarda en ../backend/modelo/opiniones.keras

  python entrenar.py                                   reseñas de hoteles
  python entrenar.py --propias mis_opiniones.csv       hoteles + las tuyas
  python entrenar.py --propias mis_opiniones.csv --solo-propias
"""
import argparse
import sys
import urllib.request
from pathlib import Path

import keras
import matplotlib
import numpy as np
import pandas as pd
import tensorflow as tf
from keras import layers

matplotlib.use("Agg")  # guarda los graficos como imagen, sin abrir ventanas
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
BACKEND = AQUI.parent / "backend"
sys.path.insert(0, str(BACKEND))
from app.analizador import limpiar  # noqa: E402  (la MISMA funcion que usa la API)

URL = "https://huggingface.co/datasets/beltrewilton/punta-cana-spanish-reviews/resolve/main/punta_cana.csv"
DATOS = AQUI / "datos"
RESULTADOS = AQUI / "resultados"


def leer_hoteles():
    DATOS.mkdir(exist_ok=True)
    archivo = DATOS / "punta_cana.csv"
    if not archivo.exists():
        print("Descargando las reseñas (unos 18 MB)...")
        urllib.request.urlretrieve(URL, archivo)
    d = pd.read_csv(archivo)
    d = d[d.rating != 3]  # las de 3 estrellas son ambiguas
    return pd.DataFrame({"titulo": d.title.fillna(""), "texto": d.review_text.fillna(""),
                         "positiva": (d.rating >= 4).astype(int)})


def leer_propias(ruta):
    d = pd.read_csv(ruta, encoding="utf-8-sig")
    etiqueta = d.etiqueta.str.strip().str.lower()
    if not etiqueta.isin(["positiva", "negativa"]).all():
        sys.exit("La columna etiqueta solo admite: positiva o negativa")
    return pd.DataFrame({"titulo": "", "texto": d.texto, "positiva": (etiqueta == "positiva").astype(int)})


def lote(textos, etiquetas, mezclar=False):
    ds = tf.data.Dataset.from_tensor_slices((np.array(textos).astype(str)[:, None], np.array(etiquetas)))
    if mezclar:
        ds = ds.shuffle(len(textos), seed=42)
    return ds.batch(64)


def main():
    args = argparse.ArgumentParser(description="Entrena el analizador de opiniones")
    args.add_argument("--propias", help="CSV con las columnas texto,etiqueta")
    args.add_argument("--solo-propias", action="store_true", help="no usar las reseñas de hoteles")
    args = args.parse_args()
    keras.utils.set_random_seed(42)

    # 1) Datos
    partes = [] if args.solo_propias else [leer_hoteles()]
    if args.propias:
        partes.append(leer_propias(args.propias))
    if not partes:
        sys.exit("Con --solo-propias debes indicar --propias archivo.csv")
    datos = pd.concat(partes, ignore_index=True)
    print("Opiniones por clase (1 = positiva):\n", datos.positiva.value_counts().to_string())

    # 2) Limpiar, equilibrar y separar
    datos["completo"] = (datos.titulo + " " + datos.texto.astype(str)).map(limpiar)
    datos["titulo"] = datos.titulo.map(limpiar)
    datos = datos[datos.completo != ""].drop_duplicates("completo")
    if datos.positiva.nunique() < 2:
        sys.exit("Se necesitan opiniones positivas y negativas")
    menor = datos.positiva.value_counts().min()
    datos = pd.concat([g.sample(menor, random_state=42) for _, g in datos.groupby("positiva")])
    datos = datos.sample(frac=1, random_state=42).reset_index(drop=True)

    n = len(datos)
    ent, val, pru = datos[:int(n * 0.70)], datos[int(n * 0.70):int(n * 0.85)], datos[int(n * 0.85):]
    cortas = ent[ent.titulo != ""]  # los titulos son opiniones cortas: SOLO para entrenar
    textos = list(ent.completo) + list(cortas.titulo)
    y = list(ent.positiva) + list(cortas.positiva)
    print(f"Equilibradas: {n} | entrenamiento: {len(textos)} | validación: {len(val)} | prueba: {len(pru)}")

    # 3) De texto a numeros
    vectorizar = layers.TextVectorization(max_tokens=20000, output_sequence_length=200,
                                          standardize=None, split="whitespace", name="vectorizar")
    vectorizar.adapt(np.array(textos))

    # 4) La red
    entrada = keras.Input(shape=(1,), dtype="string")
    x = vectorizar(entrada)
    x = layers.Embedding(20000, 64)(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Conv1D(64, 3, activation="relu", padding="same")(x)
    x = layers.GlobalMaxPooling1D()(x)
    x = layers.Dense(32, activation="relu")(x)
    x = layers.Dropout(0.4)(x)
    salida = layers.Dense(1, activation="sigmoid")(x)
    modelo = keras.Model(entrada, salida)
    modelo.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    modelo.summary()

    # 5) Entrenar
    parar = keras.callbacks.EarlyStopping(monitor="val_loss", patience=2, restore_best_weights=True)
    historia = modelo.fit(lote(textos, y, True), validation_data=lote(list(val.completo), list(val.positiva)),
                          epochs=10, callbacks=[parar])

    # 6) Examen final
    reales = pru.positiva.to_numpy()
    predichas = (modelo.predict(lote(list(pru.completo), reales), verbose=0).ravel() >= 0.5).astype(int)
    print(f"\nPrecisión en prueba: {np.mean(predichas == reales):.1%}  ({len(reales)} opiniones)")
    matriz = np.zeros((2, 2), dtype=int)
    for r, p in zip(reales, predichas):
        matriz[r, p] += 1
    print(pd.DataFrame(matriz, index=["era negativa", "era positiva"], columns=["dijo negativa", "dijo positiva"]))

    # 7) Guardar
    RESULTADOS.mkdir(exist_ok=True)
    plt.plot(historia.history["accuracy"], label="entrenamiento")
    plt.plot(historia.history["val_accuracy"], label="validación")
    plt.xlabel("época"); plt.ylabel("precisión"); plt.legend()
    plt.savefig(RESULTADOS / "curvas.png", dpi=120)
    pru[["completo", "positiva"]].to_csv(RESULTADOS / "prueba.csv", index=False)
    destino = BACKEND / "modelo" / "opiniones.keras"
    destino.parent.mkdir(exist_ok=True)
    keras.Model(modelo.inputs, modelo.outputs).save(destino)  # sin el optimizador: pesa menos
    print(f"\nModelo guardado en {destino} ({destino.stat().st_size / 1e6:.1f} MB)")
    print(f"Gráfico de entrenamiento: {RESULTADOS / 'curvas.png'}")


if __name__ == "__main__":
    main()
```

## Ejecutar

```powershell
cd entrenamiento
python entrenar.py
cd ..
```

✅ **Deberías ver:** las opiniones por clase, el resumen de la red, las épocas, la **precisión en prueba** (cerca de 94 %), la matriz de confusión y `Modelo guardado en ...opiniones.keras`.

Mira `entrenamiento/resultados/curvas.png`: si la línea de entrenamiento sube y la de validación se estanca, la red está memorizando.

> 🧠 Casi todas las reseñas son positivas. El script **equilibra las clases**; si no, la red acertaría mucho diciendo siempre "positiva".

## Usar tus opiniones

Un CSV en **UTF-8** como `plantilla_opiniones.csv`:

```csv
texto,etiqueta
"El pedido llegó rápido y caliente",positiva
"Esperé una hora y vino la comida equivocada",negativa
"El profesor explica con mucha claridad",positiva
"No entendí nada y el audio se cortaba",negativa
```

```powershell
python entrenar.py --propias mis_opiniones.csv
```

🔒 Sin nombres, teléfonos ni datos de personas.

👉 **Siguiente:** [Capítulo 3](03_Comparar_con_BERT.md)
