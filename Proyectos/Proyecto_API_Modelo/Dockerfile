# Se construye desde la raiz del proyecto (contexto = carpeta que contiene backend/ y frontend/)

# ---------- Etapa 1: entrenar (la imagen no necesita que entrenes antes) ----------
FROM python:3.12-slim AS entrenamiento
WORKDIR /build
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/train.py .
COPY backend/data ./data
RUN python train.py

# ---------- Etapa 2: imagen final, solo lo necesario para servir ----------
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 FRONTEND_DIR=/srv/frontend
WORKDIR /srv
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/app ./app
COPY --from=entrenamiento /build/models ./models
COPY frontend ./frontend

# Usuario sin privilegios (buena practica de seguridad)
RUN useradd --create-home api
USER api

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
  CMD python -c "import urllib.request as u; u.urlopen('http://localhost:8000/health')" || exit 1

# --host 0.0.0.0 es obligatorio: si no, el contenedor no responde desde fuera
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
