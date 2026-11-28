# Capítulo 9 · Problemas frecuentes

Busca tu mensaje de error en la tabla. Si no aparece, lee la **última línea** del error en rojo: casi siempre dice qué falta.

## Cómo leer un error (3 reglas)

1. **Lee la última línea.** Las de arriba son el "camino" que recorrió Python; la causa está al final.
2. **Copia el mensaje exacto** y búscalo aquí o en Google.
3. **Revisa lo básico primero:** ¿estoy en la carpeta correcta? ¿tengo `(.venv)` activo? ¿guardé el archivo (`Ctrl` + `S`)? ¿reinicié `uvicorn` después de cambiar el `.env`?

---

## Python y entorno

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `python no se reconoce como un comando` | Python no está en el PATH | Reinstala Python y marca **Add python.exe to PATH**; reabre la terminal |
| `la ejecución de scripts está deshabilitada` al activar `.venv` | Protección de Windows | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a activar |
| No aparece `(.venv)` al inicio de la línea | El entorno no está activo | `.venv\Scripts\activate` (desde la raíz del proyecto) |
| `ModuleNotFoundError: No module named 'langchain'` (o `fastapi`, `dotenv`...) | Falta instalar o no está activo el entorno | Activa `(.venv)` y ejecuta `pip install -r backend\requirements.txt` |
| `ModuleNotFoundError: No module named 'app'` | Estás fuera de `backend` | `cd backend` |
| `ERROR: Could not find a version that satisfies the requirement ...` | Versión de Python muy nueva o muy vieja | Usa Python 3.11, 3.12 o 3.13 |
| `No such file or directory: 'backend\requirements.txt'` | Carpeta equivocada | Ejecuta `cd` hasta la raíz `chatbot-agente` |

## Clave y OpenAI

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `The api_key client option must be set...` | No se encontró `OPENAI_API_KEY` | Revisa que exista `backend\.env`, que diga `OPENAI_API_KEY=sk-...` (sin comillas ni espacios) y que ejecutes desde `backend` |
| `AuthenticationError` / `Incorrect API key provided` | Clave mal copiada, con espacios o borrada | Crea otra en OpenAI → API keys y pégala de nuevo |
| `insufficient_quota` / `You exceeded your current quota` | Sin saldo | Agrega saldo en OpenAI → Billing |
| `RateLimitError` / `429` de OpenAI | Demasiadas llamadas seguidas o límite de la cuenta | Espera un minuto y reintenta |
| `model_not_found` / `does not exist or you do not have access` | El modelo de `MODELO` no existe o tu cuenta no lo tiene | Prueba otro, por ejemplo `openai:gpt-5-nano` |
| Cambié el `.env` y no pasó nada | `uvicorn` lee el `.env` solo al arrancar | Ciérralo (`Ctrl` + `C`) y vuelve a encenderlo |
| Subí mi clave a GitHub por error | `.gitignore` mal escrito | **Borra esa clave en OpenAI y crea otra.** Luego corrige el `.gitignore` |

## API (`uvicorn`)

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `Error loading ASGI app. Could not import module "app.main"` | Estás fuera de `backend` o falta `__init__.py` | `cd backend`; verifica que exista `backend/app/__init__.py` |
| `Directory '...frontend' does not exist` | Falta la carpeta `frontend` | `mkdir ..\frontend` (estando en `backend`) |
| `[Errno 10048] ... address already in use` | El puerto 8000 está ocupado | Cierra la otra API/contenedor, o usa `--port 8001` |
| `/health` dice `"agente_listo": false` | No hay clave al arrancar | Corrige `backend\.env` y reinicia `uvicorn` |
| `POST /chat` → **422** | El mensaje está vacío o supera 1000 caracteres | Es **correcto**: respeta las reglas de la clase `Pregunta` |
| `POST /chat` → **429** | Llegaste al límite de mensajes (por conversación o por día) | Usa **Nueva conversación**, o sube `MAX_MENSAJES_SESION` / `MAX_MENSAJES_DIA` |
| `POST /chat` → **502** | Falló la llamada a OpenAI | Mira la terminal de `uvicorn`: la línea `ERROR al llamar al modelo:` dice el motivo |
| `POST /chat` → **503** | No hay `OPENAI_API_KEY` | Define la clave y reinicia |
| `500 Internal Server Error` | Error dentro de tu código | Mira la terminal de la API: ahí está el detalle (traceback) |

## El agente

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| El bot no recuerda lo anterior | Cada mensaje llega con un `sesion_id` distinto (o ninguno), o falta `checkpointer=InMemorySaver()` | Reenvía el mismo `sesion_id`; en el chat web viene resuelto. Revisa `agente.py` |
| El bot "olvidó" todo en la nube | Render reinició o durmió el servicio | Es esperado con `InMemorySaver` (la memoria vive en la RAM) |
| Responde en inglés o con otro estilo | El prompt de sistema no se aplicó | Revisa `system_prompt=INSTRUCCIONES` y reinicia |
| Tarda mucho en responder | Los modelos "razonan" antes de contestar | Normal (5-15 s). Para más velocidad prueba `openai:gpt-5-nano` |

## Frontend

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `Not Found` al abrir `/` | Falta `frontend/index.html` | Debe estar en `chatbot-agente\frontend\`; reinicia `uvicorn` |
| "No pude conectar con el servidor." | La API se apagó | Mira la terminal de `uvicorn` |
| Cambié `index.html` y no veo el cambio | Caché del navegador | `Ctrl` + `F5` |

## ngrok

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `ngrok no se reconoce como un comando` | No está en el PATH | Cierra y reabre la terminal tras instalar |
| `ERR_NGROK_4018` / authentication failed | Falta el token | `ngrok config add-authtoken TU_TOKEN` |
| `Bad Gateway` / `ERR_NGROK_8012` | La API no está encendida | Enciende `uvicorn` en la otra terminal |

## Docker

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `error during connect ... dockerDesktopLinuxEngine` | Docker Desktop cerrado | Ábrelo y espera "Engine running" |
| `port is already allocated` | El puerto 8000 está ocupado | Cierra la API local o ngrok |
| `The container name ... is already in use` | Ya existe ese contenedor | `docker rm chatbot-agente` |
| `failed to read dockerfile` | Carpeta equivocada | Ejecuta `docker build` desde la raíz |
| `open backend\.env: cannot find the file` | Carpeta equivocada o falta el `.env` | Ejecuta `docker run` desde la raíz y verifica `backend\.env` |
| El chat dice que falta la clave dentro de Docker | Encendiste sin `--env-file` | Añade `--env-file backend\.env` |
| `STATUS: unhealthy` | La API no arrancó | `docker logs chatbot-agente` |

## GitHub

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `Author identity unknown` | No configuraste nombre y correo | `git config --global user.name "..."` y `user.email "..."` |
| `Repository not found` / `Authentication failed` | URL o sesión incorrectas | Revisa la URL con `git remote -v` e inicia sesión |
| `rejected ... fetch first` | Creaste el repo con README | Bórralo y créalo vacío |
| `git status` muestra `.env` o `.venv` | `.gitignore` mal escrito | Corrígelo; `git rm -r --cached .` y `git add .` |

## Render

| Mensaje / síntoma | Causa | Solución |
|---|---|---|
| `failed to read dockerfile` | `Dockerfile` fuera de la raíz o Root Directory con texto | Muévelo a la raíz; deja Root Directory vacío |
| Falla en `COPY backend/app` o `COPY frontend` | Carpetas no subidas a GitHub | Verifica en GitHub que existan |
| **Port scan timeout** | El `CMD` no usa `$PORT` o falta `--host 0.0.0.0` | Revisa la última línea del Dockerfile |
| El chat dice que falta la clave | Variable `OPENAI_API_KEY` ausente o mal escrita | Corrígela en **Environment** (mayúsculas exactas) |
| La primera visita tarda 1 minuto | El plan gratuito se "duerme" | Espera; es normal |
