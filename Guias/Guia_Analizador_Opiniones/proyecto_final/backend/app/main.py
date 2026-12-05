"""API del analizador de opiniones.

Arrancar (desde la carpeta backend):   uvicorn app.main:app --reload
"""
from contextlib import asynccontextmanager
from pathlib import Path

import keras
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.analizador import analizar, limpiar, palabras_desconocidas

BACKEND = Path(__file__).resolve().parent.parent
MODELO = BACKEND / "modelo" / "opiniones.keras"
# El frontend esta en la carpeta ../frontend (al lado de backend)
FRONTEND = BACKEND.parent / "frontend"
POSITIVA_DESDE = 0.65  # desde aqui se considera positiva
NEGATIVA_HASTA = 0.35  # hasta aqui se considera negativa

estado = {"modelo": None}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Se carga UNA vez al arrancar, no en cada peticion.
    estado["modelo"] = keras.saving.load_model(MODELO)
    yield


app = FastAPI(title="Analizador de opiniones", lifespan=lifespan)


class Opinion(BaseModel):
    texto: str = Field(min_length=1, max_length=2000)


@app.get("/health")
def health():
    return {"estado": "ok", "modelo_cargado": estado["modelo"] is not None}


@app.post("/analizar")
def analizar_opinion(opinion: Opinion):
    if not limpiar(opinion.texto):
        raise HTTPException(422, "Escribe una opinion con palabras.")

    positiva = analizar(estado["modelo"], opinion.texto)
    if positiva >= POSITIVA_DESDE:
        etiqueta = "positiva"
    elif positiva <= NEGATIVA_HASTA:
        etiqueta = "negativa"
    else:
        etiqueta = "dudosa"
    return {
        "etiqueta": etiqueta,
        "positiva": round(positiva, 4),
        "desconocidas": palabras_desconocidas(estado["modelo"], opinion.texto),
    }


@app.get("/")
def inicio():
    return FileResponse(FRONTEND / "index.html")
