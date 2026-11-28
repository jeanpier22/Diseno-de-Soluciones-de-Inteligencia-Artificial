# Capítulo 6 · Empaquetar con Docker

**Tiempo estimado:** 30 minutos (la primera construcción tarda varios minutos).
**Qué vas a lograr:** meter tu API, tu frontend y el agente en una "caja" que funciona igual en cualquier computador o servidor.

---

## 6.1 · La idea

"En mi computador sí funciona" es el problema de siempre: el servidor tiene otra versión de Python, falta una librería... **Docker** lo resuelve empaquetando todo.

```
  Dockerfile ──docker build──►  IMAGEN  ──docker run──►  CONTENEDOR
  (la receta)                  (la caja cerrada:         (la caja funcionando:
                                Python + librerías        tu chatbot vivo)
                                + código)
```

- **Imagen** = plantilla cerrada e inmutable.
- **Contenedor** = esa imagen ejecutándose.
- **Dockerfile** = el archivo con la receta para construir la imagen.

> 🔑 **Muy importante:** tu clave de OpenAI **no se mete dentro de la imagen**. Una imagen se puede copiar y compartir; si llevara tu clave, la regalarías. La clave se entrega **al encender** el contenedor (sección 6.6).

---

## 6.2 · Antes de empezar

1. **Cierra la API local** (`Ctrl` + `C` en su terminal) y ngrok si sigue abierto: el contenedor usará el mismo puerto 8000.
2. **Abre Docker Desktop** y espera a que diga **"Engine running"**.
3. Comprueba:

```powershell
docker version
```

✅ Debe mostrar dos secciones, **Client** y **Server**. Si en **Server** hay un error de conexión, Docker Desktop no terminó de arrancar: espera un minuto.

---

## 6.3 · Crear el `Dockerfile`

> 📍 Va en la **raíz** del proyecto (la carpeta `chatbot-agente`, al lado de `backend` y `frontend`), **no** dentro de `backend`.

Clic derecho en un espacio vacío de la raíz → **Nuevo archivo** → `Dockerfile` (sin extensión, con D mayúscula). Pega y guarda:

```dockerfile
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
```

### ¿Qué hace la receta?

| Línea | Qué hace |
|---|---|
| `FROM python:3.12-slim` | Empieza desde una imagen con Python 3.12 (versión liviana). |
| `COPY backend/requirements.txt .` + `RUN pip install ...` | Instala las librerías **antes** de copiar el código: si solo cambias tu código, Docker reutiliza este paso y la construcción es rápida. |
| `COPY backend/app ./app` y `COPY frontend ./frontend` | Copia tu API y tu página. **No** copia `.env`: solo copia esas dos carpetas. |
| `USER api` | La API corre con un usuario sin privilegios (seguridad). |
| `HEALTHCHECK ...` | Cada 30 s pregunta a `/health` si la API está sana. |
| `--host 0.0.0.0` | **Obligatorio**: sin él, el contenedor no responde desde fuera de sí mismo. |
| `${PORT:-8000}` | "Usa la variable `PORT` si existe; si no, 8000". Render define `PORT`. |

---

## 6.4 · Crear `.dockerignore`

Lista de archivos que **no** deben entrar a la imagen. Crea **`.dockerignore`** en la raíz:

```text
.venv/
**/__pycache__/
.git/
.env
backend/.env
README.md
```

> 🔒 Fíjate en `.env` y `backend/.env`: es un **seguro extra** para que tu clave jamás entre a la imagen.

(El `.gitignore` de la raíz ya lo creaste en el Capítulo 1.)

---

## 6.5 · Construir la imagen

Vuelve a la **raíz** del proyecto. Si tu terminal quedó dentro de `backend`: `cd ..`. La línea debe terminar en `...\chatbot-agente>`. Ahora:

```powershell
docker build -t chatbot-agente:1.0 .
```

| Parte | Significado |
|---|---|
| `docker build` | "Construye una imagen". |
| `-t chatbot-agente:1.0` | Ponle de nombre `chatbot-agente` y versión `1.0`. |
| `.` | **No olvides el punto**: "usa los archivos de esta carpeta". |

✅ **Deberías ver** varias etapas `[1/6]`, `[2/6]`... y al final `naming to docker.io/library/chatbot-agente:1.0`. La primera vez tarda **3 a 8 minutos**.

---

## 6.6 · Encender el contenedor (entregándole la clave)

```powershell
docker run -p 8000:8000 --env-file backend\.env --name chatbot-agente chatbot-agente:1.0
```

| Parte | Significado |
|---|---|
| `-p 8000:8000` | Conecta el puerto 8000 de **tu PC** con el del contenedor. Sin esto, no podrías entrar. |
| `--env-file backend\.env` | **Entrega al contenedor las variables de tu `.env`** (tu clave y el modelo). Así la clave viaja "por fuera", no dentro de la imagen. |
| `--name chatbot-agente` | Nombre del contenedor para encontrarlo fácil. |

✅ **Deberías ver** `Uvicorn running on http://0.0.0.0:8000`.

Abre **<http://localhost:8000/>** → es **el mismo chat**, pero ahora corriendo dentro de un contenedor. Conversa un poco para comprobarlo.

### Comprobar la salud

En una **segunda terminal** (botón `+`):

```powershell
docker ps
```

✅ La columna **STATUS** debe decir `Up ... (healthy)` (al principio puede decir `(health: starting)`; espera 20 segundos).

### (Prueba extra) ¿Qué pasa sin la clave?

Apaga el contenedor (`Ctrl` + `C`), bórralo (`docker rm chatbot-agente`) y enciéndelo **sin** `--env-file`:

```powershell
docker run -p 8000:8000 --name chatbot-agente chatbot-agente:1.0
```

Abre el chat y escribe: debe salir el aviso *"El servidor no tiene configurada la clave..."*. Eso demuestra que la imagen **no contiene tu clave**. Luego repite con `--env-file`.

📸 **Evidencia sugerida:** captura de `docker ps` con `(healthy)` y del chat en `localhost:8000`.

---

## 6.7 · Apagar y limpiar

`Ctrl` + `C` en la terminal del contenedor (o `docker stop chatbot-agente`). Para borrarlo y reutilizar el nombre:

```powershell
docker rm chatbot-agente
```

| Comando | Para qué |
|---|---|
| `docker ps` | Ver contenedores encendidos |
| `docker ps -a` | Ver todos, también los apagados |
| `docker logs chatbot-agente` | Ver lo que "dijo" el contenedor (para buscar errores) |
| `docker images` | Ver tus imágenes |
| `docker stop chatbot-agente` | Apagar |
| `docker rm chatbot-agente` | Borrar el contenedor |

---

⚠️ **Si algo falla:**

| Síntoma | Causa y solución |
|---|---|
| `error during connect ... dockerDesktopLinuxEngine` | Docker Desktop no está abierto. Ábrelo y espera "Engine running". |
| `port is already allocated` / `address already in use` | La API local (o ngrok) sigue usando el puerto 8000. Ciérrala. |
| `The container name "/chatbot-agente" is already in use` | `docker rm chatbot-agente`. |
| `failed to read dockerfile` | Estás en la carpeta equivocada. Ejecuta `docker build` desde la **raíz**. |
| `open backend\.env: The system cannot find the file` | Ejecutas `docker run` desde otra carpeta, o el `.env` no está en `backend`. |
| Abre `localhost:8000` pero no responde | Falta `--host 0.0.0.0` en el `CMD` del Dockerfile. |
| `STATUS: unhealthy` | La API no arrancó. Mira `docker logs chatbot-agente`. |
| El chat dice que falta la clave | Encendiste sin `--env-file`, o el `.env` tiene comillas/espacios en `OPENAI_API_KEY=`. |

---

## ✔️ Fin del Capítulo 6

Tu chatbot ya es una **imagen portátil**. Para ponerlo en un servidor, Render necesita leer tu código desde GitHub.

👉 **Siguiente:** [Capítulo 7 · Subir el proyecto a GitHub](07_Subir_a_GitHub.md)
