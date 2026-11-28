# Proyecto final: chatbot con LangChain

Proyecto completo para **comparar** con el tuyo. Sigue la guía en `../guia/`.

## Ejecutarlo en tu PC

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r backend\requirements.txt

# Crea backend\.env copiando backend\.env.example y pon tu clave real
copy backend\.env.example backend\.env

cd backend
python probar_agente.py            # conversar en la terminal
uvicorn app.main:app --reload      # o levantar la API + el chat web en http://localhost:8000
```

## Con Docker

```powershell
docker build -t chatbot-agente:1.0 .
docker run -p 8000:8000 --env-file backend\.env --name chatbot-agente chatbot-agente:1.0
```

La clave **no** se guarda en la imagen: se entrega al encender el contenedor.

## Variables de entorno

| Variable | Para qué | Por defecto |
|---|---|---|
| `OPENAI_API_KEY` | Tu clave de OpenAI (obligatoria) | — |
| `MODELO` | Modelo a usar, formato `proveedor:modelo` | `openai:gpt-5-mini` |
| `MAX_MENSAJES_DIA` | Tope de mensajes por día (todos los usuarios) | 200 |
| `MAX_MENSAJES_SESION` | Tope de mensajes por conversación | 30 |
