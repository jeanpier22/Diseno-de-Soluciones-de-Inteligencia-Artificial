# Capítulo 6 · Compartir con ngrok

1. Crea tu cuenta en <https://ngrok.com> e instálalo siguiendo *Setup & Installation*.
2. Una sola vez: `ngrok config add-authtoken TU_TOKEN` (el token es secreto).
3. **Terminal 1:**

```powershell
cd backend
uvicorn app.main:app --port 8000
```

4. **Terminal 2:**

```powershell
ngrok http 8000
```

Abre en tu celular la dirección `https://...` que muestra.

⚠️ Es temporal: funciona solo mientras tu PC y las dos terminales estén encendidas. Mientras tanto es pública; ciérrala con `Ctrl` + `C`.

👉 **Siguiente:** [Capítulo 7](07_GitHub_y_Render.md)
