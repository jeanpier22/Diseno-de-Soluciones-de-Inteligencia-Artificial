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
