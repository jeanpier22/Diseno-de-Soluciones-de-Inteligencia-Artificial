# Capítulo 4 · Subir a GitHub y desplegar

## 4.1 · GitHub

1. <https://github.com> → **New repository** → `analizador-opiniones` → **Public** → **Create repository**.
2. **uploading an existing file** → arrastra `app.py`, `analizador.py`, `probar_modelo.py`, `requirements.txt`, `.gitignore` y la carpeta `modelo` → **Commit changes**.

⛔ No subas `.venv`.

## 4.2 · Streamlit Community Cloud

> Los nombres de los botones pueden cambiar. Documentación: <https://docs.streamlit.io/deploy/streamlit-community-cloud>

1. Entra a <https://share.streamlit.io> con tu cuenta de GitHub.
2. **Create app** → indica que ya tienes una app.
3. Repository `TU_USUARIO/analizador-opiniones`, Branch `main`, Main file path `app.py`.
4. **Advanced settings** → Python **3.12** → **Save** → **Deploy**.

La primera instalación tarda varios minutos. ✅ Abre tu dirección `...streamlit.app` desde el celular.

😴 Tras 12 horas sin visitas la app se duerme y se despierta con un botón. En una prueba en Windows usó unos 400 MB de memoria.

🌍 La app es pública: no subas claves ni datos personales.

👉 **Siguiente:** [Capítulo 5 · Reto por grupos](05_Reto_por_grupos.md)
