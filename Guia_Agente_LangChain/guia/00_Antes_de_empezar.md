# Capítulo 0 · Antes de empezar

**Tiempo estimado:** 30 a 40 minutos (casi todo es descargar, instalar y crear cuentas).

Esta guía te lleva **desde cero** hasta tener tu propio **chatbot con LangChain** funcionando en internet, con una página de chat que cualquiera puede abrir desde su celular. Está pensada para que la sigas **tú solo**: cada comando está escrito, explicado y con lo que deberías ver.

---

## 0.1 · ¿Qué vamos a construir?

Un **chatbot** que conversa con el usuario, **recuerda lo que se dijo antes** y responde con las instrucciones (personalidad) que tú le des.

```
   PERSONA               FRONTEND               BACKEND                    AGENTE (LangChain)
 (tú o tu jefe)       (página de chat)      (API con FastAPI)         instrucciones + memoria
                                                                              │
  escribe una   ──►  envía el mensaje  ──►  valida y entrega   ──►  consulta al modelo de OpenAI
  pregunta           a la API               el mensaje al agente             │
                                                                              ▼
  lee la       ◄──   muestra la       ◄──   responde en JSON   ◄──   el modelo (GPT) redacta
  respuesta          respuesta                                       la respuesta
```

Lo haremos en **etapas**. Cada capítulo termina con una **prueba**. No pases al siguiente si la prueba no funciona.

| Capítulo | Qué logras |
|---|---|
| 1 | La carpeta del proyecto, Python y tu clave de OpenAI listos |
| 2 | Tu primer agente de LangChain, conversando en la terminal |
| 3 | Una API (backend) que expone el agente |
| 4 | Una página de chat (frontend) conectada a la API |
| 5 | Compartirla con ngrok (URL temporal) |
| 6 | Empaquetarla con Docker |
| 7 y 8 | Subirla a GitHub y desplegarla en Render (URL permanente) |

---

## 0.2 · Palabras que vas a escuchar (glosario rápido)

No hace falta memorizarlas. Vuelve aquí cuando algo no te suene.

| Palabra | Qué significa, en simple |
|---|---|
| **LLM** | Modelo de lenguaje grande (GPT, Claude, Gemini...). Recibe texto y devuelve texto. |
| **LangChain** | Una librería de Python que facilita construir aplicaciones y agentes con LLM, sin escribir a mano las llamadas a cada proveedor. |
| **Agente** | Un LLM con **instrucciones**, **memoria** y, si se quiere, **herramientas** (buscar en internet, consultar una base de datos...). En esta guía será un agente **sin herramientas**: un chatbot. |
| **Prompt de sistema** | Las instrucciones fijas que le das al agente: quién es, cómo habla, qué no debe hacer. El usuario no las ve. |
| **Memoria / `thread_id`** | El LLM por sí solo **no recuerda nada** entre mensajes. La memoria guarda la conversación y la reenvía. El `thread_id` es el "número de conversación": mismo número = misma charla. |
| **API key (clave)** | Una contraseña que te da OpenAI para que tu programa pueda usar sus modelos. **Cada mensaje cuesta unos centavos** y se descuenta de tu saldo. |
| **Token** | Un pedazo de texto (una palabra o parte de ella). OpenAI cobra por tokens, tanto los que envías como los que recibes. |
| **API** | Una "ventanilla" de tu programa. Otros programas le envían datos y ella responde. |
| **Backend / Frontend** | Backend = lo que corre en el servidor y no se ve (la API y el agente). Frontend = lo que ve y toca el usuario (la página de chat). |
| **Endpoint** | Una dirección concreta de la API. Ejemplo: `/chat`. |
| **JSON** | El formato en que se envían datos por internet: `{"mensaje": "Hola"}`. |
| **localhost** | "Mi propio computador". `http://localhost:8000` = el programa que corre aquí, en el puerto 8000. |
| **Entorno virtual (.venv)** | Una carpeta con las librerías de Python solo de este proyecto. |
| **Variable de entorno** | Un valor (como tu clave) que se entrega al programa **desde fuera**, sin escribirlo en el código. |
| **Docker** | Mete tu programa y todo lo que necesita en una "caja" que funciona igual en cualquier computador. |
| **Despliegue** | Poner tu programa en un servidor de internet para que cualquiera lo use con tu PC apagado. |

---

## 0.3 · Instalar lo necesario

Instala **una sola vez** lo siguiente. Después de cada instalación hay un comando para comprobar que quedó bien.

> **Cómo abrir una terminal en Windows:** presiona la tecla `Windows`, escribe **PowerShell** y presiona Enter. Más adelante usaremos la terminal que trae VS Code.

### 1) Python 3.12

1. Entra a <https://www.python.org/downloads/> y descarga Python 3.12.
2. Ejecuta el instalador. **MUY IMPORTANTE:** en la primera pantalla marca la casilla **"Add python.exe to PATH"** antes de presionar *Install Now*.
3. Cierra y vuelve a abrir PowerShell, y comprueba:

```powershell
python --version
```

✅ **Deberías ver:** `Python 3.12.x` (también sirven 3.11 y 3.13).

⚠️ **Si dice** *"python no se reconoce como un comando"*: olvidaste marcar "Add to PATH". Desinstala Python, instálalo de nuevo y marca la casilla.

### 2) Visual Studio Code

1. Descárgalo de <https://code.visualstudio.com/> e instálalo con las opciones por defecto.
2. Ábrelo, haz clic en **Extensiones** (cuadritos, a la izquierda) e instala: **Python** (de Microsoft).

### 3) Git

1. Descárgalo de <https://git-scm.com/download/win> e instálalo dejando **todas las opciones por defecto**.
2. Reabre PowerShell y comprueba:

```powershell
git --version
```

### 4) Docker Desktop

1. Descárgalo de <https://www.docker.com/products/docker-desktop/> e instálalo. Si te pide activar **WSL 2**, acepta y reinicia.
2. **Ábrelo** y espera a que abajo a la izquierda diga **"Engine running"**.
3. Comprueba:

```powershell
docker --version
```

> Docker Desktop **debe estar abierto** cada vez que uses Docker (Capítulo 6).

### 5) Cuentas

| Cuenta | Sitio | Para qué la usarás |
|---|---|---|
| **OpenAI Platform** | <https://platform.openai.com> | La **clave** para usar el modelo (ver 0.4) |
| **GitHub** | <https://github.com> | Guardar tu código en internet |
| **ngrok** | <https://ngrok.com> | Compartir tu API temporalmente |
| **Render** | <https://render.com> | Desplegar (regístrate con el botón "GitHub") |

---

## 0.4 · Tu clave de OpenAI (y cómo cuidar tu dinero)

1. Entra a <https://platform.openai.com> e inicia sesión.
2. Ve a **Billing** (facturación) y **agrega saldo**: con **5 USD** te alcanza para miles de mensajes de prueba. *(Si tu docente te entrega una clave de clase, salta al paso 4.)*
3. En **Billing → Limits**, fija un **límite mensual** (por ejemplo, 5 USD). Así, pase lo que pase, nunca gastarás más.
4. Ve a **API keys → Create new secret key**, ponle un nombre (`chatbot-clase`) y **cópiala de inmediato**: se muestra **una sola vez**. Empieza con `sk-...`.
5. Guárdala en un archivo de notas **solo para ti**.

> 🔒 **La clave es como la clave de tu banco.**
> - **Nunca** la escribas dentro del código.
> - **Nunca** la subas a GitHub ni la pegues en un chat, foto o captura.
> - Si crees que se filtró, bórrala en la página de OpenAI y crea otra.
>
> En esta guía la guardaremos en un archivo `.env` que **no se sube** a GitHub.

> 💸 **Importante:** como tu chatbot será una página pública, **cualquiera con el enlace gastaría tu saldo**. Por eso el proyecto trae límites de mensajes y tú pondrás el límite mensual en OpenAI.

---

## 0.5 · Lista de verificación

- [ ] `python --version` funciona
- [ ] VS Code instalado con la extensión Python
- [ ] `git --version` funciona
- [ ] Docker Desktop abierto ("Engine running") y `docker --version` funciona
- [ ] Tengo cuenta de OpenAI, GitHub, ngrok y Render
- [ ] Tengo mi **clave de OpenAI** (`sk-...`) guardada en un lugar privado, y fijé un límite mensual

👉 **Siguiente:** [Capítulo 1 · Crear el proyecto](01_Crear_el_proyecto.md)
