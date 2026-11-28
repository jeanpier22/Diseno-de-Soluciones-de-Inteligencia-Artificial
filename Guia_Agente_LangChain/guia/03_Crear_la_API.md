# Capítulo 3 · Crear la API (backend)

**Tiempo estimado:** 30 minutos.
**Qué vas a lograr:** una API que recibe un mensaje por internet, se lo entrega a tu agente y devuelve la respuesta.

---

## 3.1 · ¿Qué es una API?

Piensa en un restaurante:

- **Tú (el cliente)** pides un plato. No entras a la cocina.
- **El mesero (la API)** toma tu pedido, lo revisa y lo lleva a la cocina.
- **La cocina (el agente)** prepara la respuesta.
- El mesero te la trae.

Tu API tendrá estas "ventanillas" (**endpoints**):

| Método y ruta | Para qué sirve |
|---|---|
| `GET /health` | Pregunta "¿estás vivo?". La usan Docker y Render para saber si arrancó bien. |
| `POST /chat` | Recibe un mensaje (y el número de conversación) y devuelve la respuesta del agente. |
| `GET /` | Muestra la página de chat (el frontend, Capítulo 4). |
| `GET /docs` | Documentación interactiva **automática** (regalo de FastAPI). |

**GET** = "dame información". **POST** = "te envío datos para que los proceses".

---

## 3.2 · Crear `main.py`

1. Clic derecho sobre `backend\app` → **Nuevo archivo** → `main.py`.
2. Pega **todo** este código y guarda (`Ctrl` + `S`):

```python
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
```

### ¿Qué hace cada parte?

| Parte | Qué hace |
|---|---|
| `lifespan` | Se ejecuta **una vez al arrancar**: crea el agente y lo deja en memoria. Si falta la clave, el servidor **arranca igual** pero avisa (así `/health` responde y ves el problema claro). |
| `class Pregunta` | El **contrato de entrada**: `mensaje` debe tener entre 1 y 1000 caracteres; `sesion_id` es opcional. Si el cliente envía algo inválido, FastAPI responde **422** solo. |
| `class Respuesta` | El **contrato de salida**: lo que devuelve la API. |
| `sesion_id` | El número de conversación. Si el cliente no envía uno, la API **crea uno nuevo** (`uuid`) y se lo devuelve para que lo reutilice. |
| `thread_id: sesion_id` | Aquí se conecta todo: la memoria del agente separa las charlas por este número. **Dos usuarios = dos `sesion_id` = dos conversaciones que no se mezclan.** |
| `MAX_MENSAJES_DIA` / `..._SESION` | **Protección de tu dinero:** tope de mensajes por día y por conversación. |
| `try / except` | Si OpenAI falla (clave mala, sin saldo...), el usuario recibe un error claro (502) en vez de que se caiga el servidor. |
| `app.mount("/", ...)` | Sirve la página de chat. **Debe ir al final**, para no tapar las rutas de arriba. |

---

## 3.3 · Encender la API

En la terminal, con `(.venv)` activo y **dentro de `backend`**:

```powershell
uvicorn app.main:app --reload
```

- `app.main:app` = "en el paquete `app`, archivo `main`, el objeto `app`".
- `--reload` = se reinicia solo cuando guardas cambios (solo para desarrollo).

✅ **Deberías ver:**

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

ℹ️ La carpeta `frontend` (del Capítulo 1) todavía está vacía: la API arranca bien y si abres `http://localhost:8000/` verás "Not Found" hasta el Capítulo 4. Es normal. Si en cambio sale el error `Directory '...frontend' does not exist`, es que no creaste esa carpeta: créala con `mkdir ..\frontend`.

---

## 3.4 · Probar la API en `/docs`

Abre en el navegador: **<http://localhost:8000/docs>**

1. Primero prueba **`GET /health`**: despliégalo → **Try it out** → **Execute**.
   ✅ Debe responder `{"estado":"ok","agente_listo":true}`. Si dice `false`, falta tu clave (revisa `backend\.env` y reinicia).
2. Despliega **`POST /chat`** → **Try it out**. En el cuerpo (*Request body*) deja solo el mensaje:

```json
{
  "mensaje": "Hola, me llamo Ana. ¿Qué es un token?"
}
```

3. **Execute**. ✅ Deberías ver `Code 200` y algo como:

```json
{
  "respuesta": "¡Hola, Ana! Un token es un pedacito de texto...",
  "sesion_id": "5f0c1c1e-8a41-4d0e-9d0c-3b2a0c6d7e11"
}
```

4. **Prueba la memoria:** copia el `sesion_id` que recibiste, vuelve a **Try it out** y envía:

```json
{
  "mensaje": "¿Cómo me llamo?",
  "sesion_id": "5f0c1c1e-8a41-4d0e-9d0c-3b2a0c6d7e11"
}
```

✅ Debe responder que te llamas **Ana**. Si omites el `sesion_id` (o pones otro), será una conversación nueva y **no sabrá tu nombre**.

5. **Prueba las validaciones:** envía `{"mensaje": ""}` → debe responder **422**.

📸 **Evidencia sugerida:** captura de `/docs` con un `POST /chat` exitoso (código 200).

---

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `ModuleNotFoundError: No module named 'app'` | No estás dentro de `backend`. Haz `cd backend`. |
| `/health` dice `"agente_listo": false` | No se leyó la clave. Revisa `backend\.env` y reinicia `uvicorn`. |
| `POST /chat` responde **503** | Lo mismo: falta `OPENAI_API_KEY`. |
| `POST /chat` responde **502** | OpenAI rechazó la llamada. Mira la terminal de `uvicorn`: ahí aparece `ERROR al llamar al modelo:` con el motivo (clave inválida, sin saldo, modelo inexistente). |
| `POST /chat` responde **429** | Llegaste a un límite de mensajes. Usa otro `sesion_id` o reinicia la API. |
| La respuesta tarda 5-15 segundos | Es normal: el modelo está "pensando". |

---

## ✔️ Fin del Capítulo 3

Tu backend funciona y recuerda cada conversación por separado. Falta que un usuario real pueda chatear sin usar `/docs`.

👉 **Siguiente:** [Capítulo 4 · Frontend y prueba en local](04_Frontend_y_prueba_local.md)
