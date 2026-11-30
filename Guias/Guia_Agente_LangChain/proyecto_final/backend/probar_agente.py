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
