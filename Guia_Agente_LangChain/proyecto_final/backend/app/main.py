"""API del chatbot.

Arrancar (desde la carpeta backend):   uvicorn app.main:app --reload
"""
import os
import uuid
from contextlib import asynccontextmanager
from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.agente import crear_agente, texto_de

BACKEND = Path(__file__).resolve().parent.parent
# En tu PC el frontend esta en ../frontend. En Docker se indica con la variable FRONTEND_DIR.
FRONTEND = Path(os.getenv("FRONTEND_DIR", BACKEND.parent / "frontend"))

# Limites para que nadie gaste tu saldo de OpenAI (la API es publica y sin clave)
MAX_MENSAJES_DIA = int(os.getenv("MAX_MENSAJES_DIA", "200"))
MAX_MENSAJES_SESION = int(os.getenv("MAX_MENSAJES_SESION", "30"))

estado = {"agente": None, "dia": date.today(), "total_hoy": 0, "por_sesion": {}}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Se ejecuta UNA vez al arrancar. Sin clave no se puede crear el agente.
    if os.getenv("OPENAI_API_KEY"):
        estado["agente"] = crear_agente()
    else:
        print("AVISO: falta OPENAI_API_KEY. Define la clave y reinicia.")
    yield


app = FastAPI(title="API del chatbot", version="1.0", lifespan=lifespan)


class Pregunta(BaseModel):
    """Lo que envia el frontend. Si algo no cumple, la API responde 422."""

    mensaje: str = Field(min_length=1, max_length=1000, examples=["¿Qué es un token?"])
    sesion_id: str | None = Field(default=None, max_length=64, examples=["abc-123"])


class Respuesta(BaseModel):
    """Lo que responde la API."""

    respuesta: str
    sesion_id: str


@app.get("/health")
def health():
    """Pregunta '¿estas vivo?'. Docker y Render la usan para saber si la API arranco bien."""
    return {"estado": "ok", "agente_listo": estado["agente"] is not None}


@app.post("/chat", response_model=Respuesta)
def chat(pregunta: Pregunta):
    if estado["agente"] is None:
        raise HTTPException(503, "El servidor no tiene configurada la clave OPENAI_API_KEY.")

    # Contador diario (se reinicia al cambiar de dia)
    if estado["dia"] != date.today():
        estado.update(dia=date.today(), total_hoy=0, por_sesion={})
    if estado["total_hoy"] >= MAX_MENSAJES_DIA:
        raise HTTPException(429, "Se alcanzó el límite de mensajes de hoy. Vuelve mañana.")

    sesion_id = pregunta.sesion_id or str(uuid.uuid4())
    if estado["por_sesion"].get(sesion_id, 0) >= MAX_MENSAJES_SESION:
        raise HTTPException(429, "Esta conversación llegó a su límite. Inicia una nueva.")

    try:
        # thread_id = el "numero de conversacion": el agente recuerda lo anterior de ese hilo
        resultado = estado["agente"].invoke(
            {"messages": [{"role": "user", "content": pregunta.mensaje}]},
            {"configurable": {"thread_id": sesion_id}},
        )
    except Exception as error:  # clave invalida, sin saldo, sin internet...
        print("ERROR al llamar al modelo:", repr(error))
        raise HTTPException(502, "No pude consultar al modelo. Revisa la clave y el saldo de OpenAI.")

    estado["total_hoy"] += 1
    estado["por_sesion"][sesion_id] = estado["por_sesion"].get(sesion_id, 0) + 1
    return Respuesta(respuesta=texto_de(resultado["messages"][-1]), sesion_id=sesion_id)


# SIEMPRE al final: sirve la carpeta frontend/ en la ruta "/".
# Las rutas de arriba (/health, /chat...) tienen prioridad.
app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
