# Capítulo 8 · Desplegar en Render

**Tiempo estimado:** 20 minutos (más 5 a 10 de espera mientras Render construye).
**Qué vas a lograr:** una **URL permanente** (`https://...onrender.com`) donde tu chatbot funciona aunque tu computador esté apagado.

---

## 8.1 · La idea

**Desplegar** es poner tu programa en un servidor de internet que siempre está disponible. **Render** descarga tu repositorio de GitHub, construye tu `Dockerfile` (el mismo del Capítulo 6) y publica el resultado con **HTTPS** incluido.

```
 GitHub (tu código) ──► Render descarga ──► docker build ──► contenedor en internet
                                                              https://chatbot-agente-xxxx.onrender.com
```

Como tu clave **no está en GitHub**, aquí se la entregas a Render como una **variable de entorno secreta** (sección 8.3). Es el mismo mecanismo que `--env-file` en Docker.

> ℹ️ Las pantallas de Render pueden cambiar de nombre o lugar con el tiempo. Si un botón no está donde dice la guía, busca uno parecido.

---

## 8.2 · Crear el servicio

1. Entra a <https://render.com> e inicia sesión (botón **GitHub**).
2. **New +** (o **Add new**) → **Web Service**.
3. **Build and deploy from a Git repository** → **Next**.
4. Si es la primera vez, **Connect GitHub** y autoriza a Render. Puedes darle acceso solo al repositorio **`chatbot-agente`**.
5. Busca **`chatbot-agente`** y presiona **Connect**.

---

## 8.3 · Configurar

Revisa **estos** campos y deja los demás por defecto:

| Campo | Qué poner |
|---|---|
| **Name** | `chatbot-agente` (será parte de tu URL; si existe, agrégale tus iniciales) |
| **Language** | **Docker** ← muy importante |
| **Branch** | `main` |
| **Region** | La más cercana disponible |
| **Root Directory** | **Vacío** |
| **Instance Type** | **Free** |

Baja hasta **Environment Variables** (variables de entorno) y agrega **estas dos** con **Add Environment Variable**:

| Key (nombre) | Value (valor) |
|---|---|
| `OPENAI_API_KEY` | tu clave `sk-...` (pégala **sin comillas ni espacios**) |
| `MODELO` | `openai:gpt-5-mini` |

> 🔒 Render guarda estas variables de forma privada: no aparecen en GitHub ni en tu código. Aun así, **nunca** las muestres en capturas de pantalla.

Opcionalmente, para limitar el gasto, agrega también:

| Key | Value | Significado |
|---|---|---|
| `MAX_MENSAJES_DIA` | `100` | Tope de mensajes por día entre **todos** los usuarios |
| `MAX_MENSAJES_SESION` | `20` | Tope de mensajes por conversación |

Abre **Advanced** y busca:

| Campo | Qué poner |
|---|---|
| **Health Check Path** | `/health` |

Presiona **Create Web Service** (o **Deploy**).

---

## 8.4 · Mirar el despliegue

Render te lleva a los **registros (Logs)** en vivo. Verás, en orden:

1. Descarga de tu repositorio.
2. Las líneas del `docker build` (instalar librerías: tarda un poco).
3. Subida de la imagen.
4. El arranque: `Uvicorn running on http://0.0.0.0:10000` (Render usa el puerto 10000 y tu API lo respeta).

Tarda **5 a 10 minutos** la primera vez. Cuando termine, arriba aparece **Live** y tu URL pública:

```
https://chatbot-agente-xxxx.onrender.com
```

---

## 8.5 · Probarlo

1. Abre tu URL → aparece **tu chat**. Conversa. 🎉
2. Agrega `/health` a la URL → debe responder `{"estado":"ok","agente_listo":true}`. Si dice `false`, la clave no llegó: revisa la variable `OPENAI_API_KEY` en **Environment**.
3. Mándaselo a un compañero o ábrelo desde tu celular. **Tu computador puede estar apagado.**

📸 **Evidencia sugerida:** captura del chat con la URL `onrender.com` visible (¡sin mostrar tu clave!).

---

## 8.6 · Lo que debes saber del plan gratuito

- **Se "duerme":** tras ~15 minutos sin visitas, Render apaga el servicio. La **primera visita** después puede tardar cerca de **1 minuto**. Es normal.
- **La memoria se borra al dormirse o reiniciarse.** Tu agente guarda las conversaciones en la RAM (`InMemorySaver`). Cuando Render reinicia el servicio, **todas las charlas se pierden**. Para memoria permanente se usa una base de datos (siguiente paso del curso).
- **Es público y sin clave de acceso:** cualquiera con el enlace gasta tu saldo de OpenAI. Por eso existen los límites de mensajes y el **límite mensual** que fijaste en OpenAI. Comparte la URL solo con quien debas.
- Es ideal para clases y demos, **no** para un producto real.

---

## 8.7 · Actualizar tu chatbot

Cada `git push` a `main` redespliega solo:

```powershell
git add .
git commit -m "Cambio en las instrucciones del agente"
git push
```

Ejemplo práctico: cambia la personalidad en `INSTRUCCIONES` (archivo `agente.py`), haz `git push` y en unos minutos tu chatbot publicado habla distinto.

Si solo quieres **cambiar la clave o el modelo**, no necesitas `git push`: edita la variable en **Environment** y Render reinicia.

---

## 8.8 · Apagar o borrar (cuando termines el curso)

En tu servicio: **Settings** → al final → **Suspend Web Service** (pausa) o **Delete Web Service** (borra). Y si ya no usarás la clave, bórrala en OpenAI.

---

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `failed to read dockerfile` | El `Dockerfile` no está en la **raíz** del repositorio, o **Root Directory** tiene algo escrito. |
| El despliegue falla en `COPY backend/app` o `COPY frontend` | Esas carpetas no se subieron. Revisa en GitHub que existan `backend/app/main.py` y `frontend/index.html`. |
| **"Port scan timeout"** / no detecta puerto | Revisa que el `CMD` del Dockerfile tenga `--host 0.0.0.0` y `${PORT:-8000}`. |
| **Deploy failed** | Abre **Logs**, busca la primera línea con `ERROR` y lee el mensaje. |
| El chat dice *"El servidor no tiene configurada la clave..."* | La variable `OPENAI_API_KEY` no está o tiene el nombre mal escrito (respeta mayúsculas). Corrígela en **Environment**. |
| El chat dice *"No pude consultar al modelo..."* | Abre **Logs**: la línea `ERROR al llamar al modelo:` indica el motivo (clave inválida, sin saldo, modelo inexistente). |
| El chat "olvidó" la conversación | Render reinició o durmió el servicio (ver 8.6). Es esperado con `InMemorySaver`. |
| La página tarda un minuto en abrir | El plan gratuito despertando. Espera. |

---

## 🎓 ¡Lo lograste!

Recorriste el camino completo de una aplicación con IA generativa:

```
 Clave OpenAI → Agente LangChain (prompt + memoria) → API (FastAPI) → Chat web (frontend)
      → Pruebas locales → ngrok → Docker → GitHub → Render (URL permanente)
```

**Siguientes pasos** (para llevar el chatbot más lejos):

1. **Herramientas:** dale a `tools=[]` funciones de Python (consultar el clima, una base de datos, tus propios documentos) y tu chatbot pasará a ser un **agente** de verdad.
2. **Streaming:** que la respuesta aparezca palabra por palabra, como ChatGPT.
3. **Memoria permanente:** guardar las conversaciones en una base de datos en lugar de la RAM.
4. **RAG:** que responda usando tus propios PDF o documentos.
5. **Seguridad:** una clave de acceso para usar la página y registro de uso.

👉 Si te atascas, revisa el [Capítulo 9 · Problemas frecuentes](09_Problemas_frecuentes.md).
