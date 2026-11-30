# Capítulo 3 · Crear la API (backend)

**Tiempo estimado:** 30 minutos.
**Qué vas a lograr:** una API que recibe una imagen por internet, la prepara, se la entrega a tu red y devuelve el dígito con su porcentaje de seguridad.

---

## 3.1 · ¿Qué es una API?

Piensa en un restaurante: tú (el cliente) pides un plato, el **mesero (la API)** lleva el pedido a la **cocina (la red neuronal)** y te trae el resultado. No entras a la cocina.

Tu API tendrá estas "ventanillas" (**endpoints**):

| Método y ruta | Para qué sirve |
|---|---|
| `GET /health` | "¿Estás vivo y con el modelo cargado?" |
| `POST /predecir` | Recibe una **imagen** y devuelve el dígito, la confianza y las 10 probabilidades. |
| `GET /` | Muestra la página de dibujo (Capítulo 4). |
| `GET /docs` | Documentación interactiva **automática** (regalo de FastAPI). |

---

## 3.2 · El preprocesamiento: `preproceso.py`

Recuerda el Paso 7 del cuaderno: la red solo entiende imágenes **28×28, trazo claro sobre fondo oscuro, dígito centrado**. Lo que llegue a tu API (un dibujo de 280×280, una foto de tu celular...) hay que transformarlo **igual** que en el entrenamiento.

1. Clic derecho sobre `backend\app` → **Nuevo archivo** → `preproceso.py`.
2. Pega este código y guarda (`Ctrl` + `S`):

```python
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
```

> 🧠 **Por qué es un archivo aparte:** separa "preparar la imagen" de "recibir pedidos web". Si mañana cambias la red, solo tocas este archivo.

---

## 3.3 · La API: `main.py`

1. Clic derecho sobre `backend\app` → **Nuevo archivo** → `main.py`.
2. Pega **todo** y guarda:

```python
"""API del clasificador de digitos.

Arrancar (desde la carpeta backend):   uvicorn app.main:app --reload
"""
from contextlib import asynccontextmanager
from pathlib import Path

import keras
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from app.preproceso import preparar

BACKEND = Path(__file__).resolve().parent.parent
MODELO = BACKEND / "modelo" / "digitos_cnn.keras"
# El frontend esta en la carpeta ../frontend (al lado de backend)
FRONTEND = BACKEND.parent / "frontend"
MAX_BYTES = 2_000_000  # 2 MB: de sobra para un digito

estado = {"modelo": None}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Se carga UNA vez al arrancar, no en cada peticion (cargarlo tarda).
    estado["modelo"] = keras.saving.load_model(MODELO)
    yield


app = FastAPI(title="Clasificador de digitos (CNN)", lifespan=lifespan)


@app.get("/health")
def health():
    return {"estado": "ok", "modelo_cargado": estado["modelo"] is not None}


@app.post("/predecir")
async def predecir(imagen: UploadFile = File(...)):
    datos = await imagen.read()
    if len(datos) > MAX_BYTES:
        raise HTTPException(413, "La imagen pesa demasiado (maximo 2 MB).")

    try:
        x = preparar(datos)
    except ValueError as error:  # imagen en blanco
        raise HTTPException(422, str(error))
    except Exception:  # no es una imagen valida
        raise HTTPException(400, "No pude leer la imagen. Sube un PNG o JPG.")

    probabilidades = estado["modelo"].predict(x, verbose=0)[0]
    digito = int(probabilidades.argmax())
    return {
        "digito": digito,
        "confianza": round(float(probabilidades[digito]), 4),
        "probabilidades": [round(float(p), 4) for p in probabilidades],
    }


@app.get("/")
def inicio():
    return FileResponse(FRONTEND / "index.html")
```

### Qué hace cada parte

| Parte | Explicación |
|---|---|
| `lifespan` | Carga el modelo **una sola vez al arrancar**. Cargarlo en cada petición haría la API lentísima. |
| `UploadFile` | Así recibe FastAPI un archivo subido (la imagen). |
| `MAX_BYTES` | Rechaza archivos enormes: una API pública nunca debe aceptar cualquier cosa. |
| `HTTPException(422 / 400 / 413)` | Errores claros: imagen vacía, archivo inválido, archivo demasiado grande. |
| `predict(x)` | **La inferencia.** Devuelve las 10 probabilidades; `argmax` elige la mayor. |
| `GET /` | Entrega `index.html` (lo crearás en el Capítulo 4; por ahora dará error si lo abres). |

---

## 3.4 · Encender la API

Con `(.venv)` activo, desde la carpeta **`backend`**:

```powershell
cd backend
uvicorn app.main:app --reload
```

✅ **Deberías ver** (la primera vez tarda 5–15 segundos en cargar TensorFlow):

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

---

## 3.5 · Probarla en `/docs`

1. Abre <http://localhost:8000/health> → ✅ `{"estado":"ok","modelo_cargado":true}`
2. Abre <http://localhost:8000/docs>.
3. Despliega **POST /predecir** → **Try it out** → en `imagen` elige **Choose File** y sube una imagen con un dígito → **Execute**.

✅ **Deberías ver** una respuesta como:

```json
{
  "digito": 7,
  "confianza": 0.9974,
  "probabilidades": [0.0, 0.0, 0.0012, 0.0, 0.0, 0.0, 0.0, 0.9974, 0.0, 0.0014]
}
```

4. Prueba también con una **imagen en blanco** → debe devolver `422` con el mensaje *"No se ve ningun trazo"*, y con un archivo que **no es imagen** (por ejemplo un `.txt`) → `400`.

📸 **Evidencia sugerida:** captura de `/docs` con una predicción exitosa.

> Detén la API con `Ctrl` + `C` cuando quieras. Para dejarla encendida, abre otra terminal con el botón `+`.

---

## ✔️ Fin del Capítulo 3

- [ ] `/health` dice `modelo_cargado: true`
- [ ] `/predecir` devuelve el dígito correcto con una imagen real
- [ ] Una imagen en blanco devuelve `422`

👉 **Siguiente:** [Capítulo 4 · Frontend y prueba en local](04_Frontend_y_prueba_local.md)
