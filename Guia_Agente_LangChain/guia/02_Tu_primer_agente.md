# Capítulo 2 · Tu primer agente de LangChain

**Tiempo estimado:** 30 minutos.
**Qué vas a lograr:** un agente que conversa contigo en la terminal y **recuerda** lo que le dijiste.

---

## 2.1 · Las tres piezas de un agente

Tu chatbot tiene solo tres ingredientes:

| Pieza | Qué es | En el código |
|---|---|---|
| **Modelo** | El "cerebro": el LLM de OpenAI | `model="openai:gpt-5-mini"` |
| **Instrucciones** | Quién es y cómo debe responder | `system_prompt=INSTRUCCIONES` |
| **Memoria** | Guarda la charla para que no se olvide | `checkpointer=InMemorySaver()` |

LangChain los une con una sola función: **`create_agent`**.

---

## 2.2 · Crear `agente.py`

1. Clic derecho sobre `backend\app` → **Nuevo archivo** → `agente.py`.
2. Pega **todo** este código y guarda (`Ctrl` + `S`):

```python
"""El agente: el modelo de lenguaje + sus instrucciones + su memoria."""
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

# Lee el archivo .env (en tu PC). En Render las variables se definen en el panel.
load_dotenv()

INSTRUCCIONES = """Eres el Asistente de CERTUS, un chatbot amable que ayuda a estudiantes \
del curso Diseño de Soluciones de Inteligencia Artificial.

Reglas:
- Responde siempre en español, con frases claras y cortas.
- Explica los conceptos de IA con ejemplos sencillos y de la vida diaria.
- Si no sabes algo, dilo con honestidad. No inventes datos.
- Si te preguntan algo que no tiene relación con el curso, responde en una frase \
y vuelve a ofrecer ayuda con el curso."""


def crear_agente(modelo=None):
    """Crea el agente. `modelo` puede ser un texto ("openai:gpt-5-mini") o un objeto modelo."""
    return create_agent(
        model=modelo or os.getenv("MODELO", "openai:gpt-5-mini"),
        tools=[],  # por ahora es solo un chatbot: sin herramientas
        system_prompt=INSTRUCCIONES,
        checkpointer=InMemorySaver(),  # la memoria de la conversacion
    )


def texto_de(mensaje) -> str:
    """Saca el texto de la respuesta (algunos modelos la entregan en bloques)."""
    contenido = mensaje.content
    if isinstance(contenido, str):
        return contenido
    return "".join(b.get("text", "") for b in contenido if isinstance(b, dict))
```

### ¿Qué hace cada parte?

| Línea | Qué hace |
|---|---|
| `load_dotenv()` | Lee `backend\.env` y deja tu clave disponible para LangChain (que busca `OPENAI_API_KEY` solo). |
| `INSTRUCCIONES = """..."""` | El **prompt de sistema**: la personalidad y reglas del bot. Las barras `\` al final de línea solo unen líneas largas. |
| `create_agent(...)` | Construye el agente con las tres piezas. |
| `model="openai:gpt-5-mini"` | Formato `proveedor:modelo`. Cambiando este texto cambias de modelo sin tocar nada más. |
| `tools=[]` | Lista de herramientas. Vacía = el agente solo conversa. (Es lo que ampliarás después.) |
| `InMemorySaver()` | La memoria, guardada en la RAM del programa. Si apagas el programa, se olvida todo. |
| `texto_de(...)` | Función de ayuda: extrae el texto de la respuesta, sin importar el formato en que venga. |

---

## 2.3 · Conversar en la terminal

Crea **`backend/probar_agente.py`** (dentro de `backend`, **no** dentro de `app`):

```python
"""Prueba el agente en la consola, sin API ni pagina web.

Ejecutar (desde la carpeta backend):   python probar_agente.py
"""
from app.agente import crear_agente, texto_de

agente = crear_agente()
config = {"configurable": {"thread_id": "consola"}}  # una conversacion = un thread_id

print("Chatbot listo. Escribe 'salir' para terminar.\n")
while True:
    pregunta = input("Tú: ").strip()
    if pregunta.lower() == "salir":
        break
    if not pregunta:
        continue
    resultado = agente.invoke({"messages": [{"role": "user", "content": pregunta}]}, config)
    print("Bot:", texto_de(resultado["messages"][-1]), "\n")
```

Ejecútalo (con `(.venv)` activo):

```powershell
cd backend
python probar_agente.py
```

✅ **Deberías ver** `Chatbot listo...` y poder conversar. Prueba **esta secuencia** para comprobar la memoria:

```
Tú: Hola, me llamo Ana y estudio ingeniería.
Bot: ¡Hola, Ana! ...
Tú: ¿Cómo me llamo y qué estudio?
Bot: Te llamas Ana y estudias ingeniería.
Tú: Explícame qué es un token con un ejemplo.
Bot: ...
Tú: salir
```

Si respondió "Te llamas Ana", **tu agente tiene memoria**. 🎉

> `agente.invoke(...)` es "envía este mensaje y espérame la respuesta". El resultado trae **toda** la conversación en `resultado["messages"]`; la respuesta nueva es el **último** mensaje (`[-1]`).

---

## 2.4 · Experimentos (5 minutos, vale la pena)

Para entender qué hace cada pieza, **rómpela a propósito**. Después de cada cambio, vuelve a ejecutar `python probar_agente.py`.

| Experimento | Cambio | Qué observarás |
|---|---|---|
| **A. Otra personalidad** | En `INSTRUCCIONES`, cambia "amable" por "un pirata que habla en rimas" | El mismo modelo responde con otro estilo. Así se "programa" un agente. |
| **B. Sin memoria** | En `crear_agente`, borra la línea `checkpointer=InMemorySaver(),` | Repite la secuencia de Ana: ahora **olvida** tu nombre. |
| **C. Otra conversación** | En `probar_agente.py` cambia `"consola"` por `"otra"` a mitad de camino | Un `thread_id` distinto = conversación nueva, sin recuerdos. |

Al terminar, **deja todo como estaba** (el código de la sección 2.2).

---

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `ModuleNotFoundError: No module named 'app'` | Ejecutaste el comando desde otra carpeta. Entra a `backend` con `cd backend`. |
| `ModuleNotFoundError: No module named 'langchain'` | Falta activar el entorno: `.venv\Scripts\activate`. |
| `The api_key client option must be set` / `OPENAI_API_KEY` | Falta la clave. Revisa que `backend\.env` exista, que la línea sea `OPENAI_API_KEY=sk-...` (sin espacios ni comillas) y que ejecutes desde `backend`. |
| `AuthenticationError` / `Incorrect API key` | La clave está mal copiada o fue borrada. Crea otra en OpenAI. |
| `insufficient_quota` / `RateLimitError` | Tu cuenta no tiene saldo. Agrega saldo en Billing. |
| `model_not_found` | El nombre del modelo en `MODELO` no existe o tu cuenta no tiene acceso. Prueba otro, por ejemplo `openai:gpt-5-nano`. |

---

## ✔️ Fin del Capítulo 2

Ya tienes un agente que conversa y recuerda. Ahora vamos a que **otros programas** (una página web) puedan hablar con él: necesita una API.

👉 **Siguiente:** [Capítulo 3 · Crear la API](03_Crear_la_API.md)
