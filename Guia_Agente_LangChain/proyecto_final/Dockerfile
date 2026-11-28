FROM python:3.12-slim

# PYTHONUNBUFFERED: los print() salen al instante en los logs
# FRONTEND_DIR: donde esta la pagina web dentro de la imagen
ENV PYTHONUNBUFFERED=1 FRONTEND_DIR=/srv/frontend
WORKDIR /srv

# Primero las librerias (Docker las guarda en cache si requirements.txt no cambia)
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/app ./app
COPY frontend ./frontend

# Usuario sin privilegios (buena practica de seguridad)
RUN useradd --create-home api
USER api

EXPOSE 8000

# Cada 30 s pregunta a /health si la API esta viva (por eso docker ps muestra "healthy")
HEALTHCHECK --interval=30s --timeout=3s --start-period=15s \
  CMD python -c "import os, urllib.request as u; u.urlopen('http://localhost:' + os.environ.get('PORT', '8000') + '/health')" || exit 1

# Render define la variable PORT; en tu PC no existe y se usa 8000.
# --host 0.0.0.0 es obligatorio: sin el, el contenedor no responde desde fuera.
# La clave OPENAI_API_KEY NO esta en la imagen: se entrega al encender el contenedor.
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
