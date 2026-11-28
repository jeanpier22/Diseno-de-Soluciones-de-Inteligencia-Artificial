# Capítulo 1 · Crear el proyecto

**Tiempo estimado:** 20 minutos.
**Qué vas a lograr:** una carpeta ordenada, un entorno virtual, las librerías instaladas y tu clave guardada de forma segura.

---

## 1.1 · Crear la carpeta y abrirla en VS Code

1. En el Explorador de archivos crea una carpeta llamada **`chatbot-agente`** (por ejemplo en `Documentos`). Evita rutas con tildes o espacios raros.
2. Abre **VS Code** → **Archivo → Abrir carpeta...** → elige `chatbot-agente`. Si pregunta *"¿Confías en los autores?"*, responde **Sí**.
3. Abre la terminal: **Terminal → Nueva terminal** (atajo: `Ctrl` + `ñ`).

Debe mostrar una ruta que termina en `chatbot-agente`:

```
PS C:\Users\TuUsuario\Documents\chatbot-agente>
```

> A partir de ahora **todos los comandos se escriben en esa terminal**.

---

## 1.2 · Crear la estructura de carpetas

```powershell
mkdir backend, backend\app, frontend
New-Item backend\app\__init__.py -ItemType File
```

- `mkdir` crea carpetas.
- `__init__.py` es un archivo vacío que le indica a Python que `app` es un paquete importable.

En el Explorador de VS Code debes ver:

```
chatbot-agente/
├── backend/
│   └── app/
│       └── __init__.py
└── frontend/
```

---

## 1.3 · Crear el entorno virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
```

✅ **Deberías ver** que la línea de la terminal empieza con `(.venv)`.

⚠️ **Si sale un error rojo** de *"la ejecución de scripts está deshabilitada"*: ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (responde `S`) y repite la activación.

> 🔁 **Regla de oro:** cada vez que abras una **terminal nueva**, activa el entorno con `.venv\Scripts\activate`. Si no ves `(.venv)`, actívalo.

---

## 1.4 · Instalar las librerías

Crea el archivo **`backend/requirements.txt`** (clic derecho en `backend` → **Nuevo archivo**) con este contenido y guarda (`Ctrl` + `S`):

```text
langchain==1.5.2
langchain-openai==1.8.5
langgraph==1.2.24
fastapi==0.165.0
uvicorn[standard]==0.55.0
pydantic==2.14.4
python-dotenv==1.2.4
```

| Librería | Para qué sirve |
|---|---|
| `langchain` | El framework: aquí vive `create_agent`, que crea el agente |
| `langchain-openai` | Conecta LangChain con los modelos de OpenAI |
| `langgraph` | El motor que corre el agente; de aquí sale la **memoria** (`InMemorySaver`) |
| `fastapi` | Construir la API |
| `uvicorn` | El servidor que ejecuta la API |
| `pydantic` | Validar los datos que llegan a la API |
| `python-dotenv` | Leer tu clave desde el archivo `.env` |

Instálalas (con `(.venv)` activo):

```powershell
pip install -r backend\requirements.txt
```

Tarda 1 a 3 minutos. Al final dice `Successfully installed ...`.

✅ **Comprobación:**

```powershell
pip show langchain
```

Debe mostrar `Version: 1.5.2`.

---

## 1.5 · Guardar tu clave de OpenAI (archivo `.env`)

Un archivo **`.env`** guarda valores secretos fuera del código.

1. Clic derecho sobre la carpeta `backend` → **Nuevo archivo** → escribe `.env` (con el punto al inicio).
2. Pega esto, **reemplazando** la clave por la tuya (sin comillas ni espacios):

```text
OPENAI_API_KEY=sk-pega-aqui-tu-clave
MODELO=openai:gpt-5-mini
```

3. Guarda (`Ctrl` + `S`).

- `OPENAI_API_KEY` es tu clave.
- `MODELO` es el modelo a usar. `gpt-5-mini` es barato y rápido. Si algún día quieres cambiarlo, solo cambias esta línea (el formato es `proveedor:modelo`).

### Protegerlo: `.gitignore`

Para que el `.env` **nunca** se suba a GitHub, crea en la **raíz** (`chatbot-agente`, al lado de `backend`) un archivo **`.gitignore`** con:

```text
.venv/
__pycache__/
.env
backend/.env
```

> 🔒 Haz esto **ahora**, antes de usar Git. Una clave subida a GitHub por error puede ser robada en minutos.

---

## ✔️ Fin del Capítulo 1

Tu carpeta debe verse así (sin contar `.venv`):

```
chatbot-agente/
├── .gitignore
├── backend/
│   ├── .env                    ← tu clave (secreta)
│   ├── app/
│   │   └── __init__.py
│   └── requirements.txt
└── frontend/
```

👉 **Siguiente:** [Capítulo 2 · Tu primer agente](02_Tu_primer_agente.md)
