# Capítulo 9 · Problemas frecuentes

| Síntoma | Solución |
|---|---|
| `python no se reconoce` | Reinstala Python marcando *Add to PATH* |
| `No module named 'keras'` | Activa el entorno: `.venv\Scripts\activate` |
| `No module named 'app'` | Ejecuta `uvicorn` desde la carpeta `backend` |
| La instalación falla por rutas largas | Mueve el proyecto a `C:\proyectos` |
| La descarga de reseñas falla | Revisa tu internet y borra `entrenamiento/datos` |
| `UnicodeDecodeError` con tu CSV | Guárdalo como **CSV UTF-8** |
| `no attribute 'etiqueta'` | Las columnas deben ser `texto,etiqueta`, separadas por coma |
| El puerto 8000 está ocupado | `uvicorn app.main:app --port 8001` |
| "No pude conectar con la API" | Abre la página desde `http://localhost:8000`, no con doble clic |
| Render: **Out of memory** | Límite del plan gratuito (Capítulo 7) |
| Render: no encuentra el módulo `app` | Revisa `--app-dir backend` en el Start Command |
