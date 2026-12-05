# Capítulo 7 · GitHub y Render

## 7.1 · Subir a GitHub

Crea en GitHub un repositorio público `analizador-opiniones` (vacío). Desde la raíz del proyecto:

```powershell
git init
git add .
git commit -m "Analizador de opiniones"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/analizador-opiniones.git
git push -u origin main
```

✅ En GitHub deben verse `backend/` (con `modelo/opiniones.keras`), `frontend/` y `entrenamiento/`. **No** debe verse `.venv`.

## 7.2 · Desplegar en Render

> Las pantallas pueden cambiar. Documentación: <https://render.com/docs/deploy-fastapi>

En <https://render.com> → **New** → **Web Service** → conecta tu repositorio.

| Campo | Valor |
|---|---|
| Language | **Python 3** |
| Branch | `main` |
| Root Directory | *(vacío: el backend necesita ver la carpeta `frontend`)* |
| Build Command | `pip install -r backend/requirements.txt` |
| Start Command | `uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port $PORT` |
| Instance Type | **Free** |

En **Environment Variables** agrega `PYTHON_VERSION` = `3.12.10`.

Crea el servicio y mira los registros hasta que quede **Live**. Prueba tu URL y `/health`.

## 7.3 · Límites del plan gratuito

- Tiene **512 MB de memoria** y poca CPU. TensorFlow ocupa buena parte: si el registro dice **Out of memory**, usa ngrok para la demostración o una instancia de pago.
- Se apaga tras **15 minutos** sin visitas y tarda cerca de un minuto en despertar.
- La URL es pública: no pongas datos reales ni confidenciales.

👉 **Siguiente:** [Capítulo 8](08_Reto_por_grupos.md)
