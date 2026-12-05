# Capítulo 4 · El backend (API)

El backend carga el modelo **una vez** y responde peticiones. El archivo `app/analizador.py` ya lo creaste en el Capítulo 2.

## `backend/app/main.py`

```python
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
```

## `backend/probar_modelo.py`

```python
"""Comprueba que el modelo carga. Con tu frase:  python probar_modelo.py "me encanto" """
import sys
from pathlib import Path

import keras

from app.analizador import analizar

modelo = keras.saving.load_model(Path(__file__).parent / "modelo" / "opiniones.keras")
frases = sys.argv[1:] or ["Todo excelente, volveremos", "Pésimo servicio y habitación sucia"]
for frase in frases:
    print(f"{analizar(modelo, frase):6.1%} positiva  ·  {frase}")
```

## Probar

```powershell
cd backend
python probar_modelo.py
uvicorn app.main:app --reload
```

Abre <http://localhost:8000/health> → `{"estado":"ok","modelo_cargado":true}`.

Abre <http://localhost:8000/docs> → **POST /analizar** → *Try it out*:

```json
{ "texto": "Todo excelente, volveremos" }
```

✅ Devuelve `etiqueta`, `positiva` y `desconocidas`. (La ruta `/` dará error hasta crear el frontend.)

👉 **Siguiente:** [Capítulo 5](05_Frontend_y_prueba_local.md)
