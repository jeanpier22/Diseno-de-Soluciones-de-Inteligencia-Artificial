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
