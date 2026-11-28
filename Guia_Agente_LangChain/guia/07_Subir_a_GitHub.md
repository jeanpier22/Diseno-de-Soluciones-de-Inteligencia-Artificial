# Capítulo 7 · Subir el proyecto a GitHub

**Tiempo estimado:** 20 minutos.
**Qué vas a lograr:** tu código guardado en internet, listo para que Render lo lea y lo despliegue.

---

## 7.1 · La idea

**Git** guarda el historial de tu proyecto (como "versiones" de un documento). **GitHub** es el sitio web donde guardas ese historial. Render se conecta a GitHub, **descarga tu código y construye tu Dockerfile**.

```
  Tu PC  ──git push──►  GitHub  ──(Render lo lee)──►  Render construye y publica
```

| Se sube ✅ | No se sube ❌ (está en `.gitignore`) |
|---|---|
| `backend/app/`, `backend/requirements.txt`, `probar_agente.py` | `.venv/` (pesa cientos de MB) |
| `frontend/` | **`.env` (tu clave de OpenAI)** |
| `Dockerfile`, `.dockerignore`, `.gitignore` | `__pycache__/` |

> 🔒 **La regla más importante de este capítulo:** tu clave **nunca** debe llegar a GitHub. Aunque el repositorio sea privado, es mala práctica. Verificaremos esto **antes** de subir y **después**.

---

## 7.2 · Presentarte ante Git (solo la primera vez)

Usa **tu nombre** y **el correo de tu cuenta de GitHub**:

```powershell
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
```

(No muestra nada si salió bien.)

---

## 7.3 · Crear el repositorio vacío en GitHub

1. Entra a <https://github.com> → botón **+** (arriba a la derecha) → **New repository**.
2. Completa:
   - **Repository name:** `chatbot-agente`
   - **Public** o **Private**: cualquiera sirve con Render.
   - ⚠️ **NO marques** *Add a README*, *.gitignore* ni *license*. Debe quedar **vacío**.
3. **Create repository**.
4. Copia la dirección que termina en `.git`:

```
https://github.com/TU_USUARIO/chatbot-agente.git
```

---

## 7.4 · Subir tu proyecto

En la terminal de VS Code, en la **raíz** (la línea termina en `...\chatbot-agente>`), ejecuta **uno por uno**:

```powershell
git init
```
Convierte la carpeta en un repositorio.

```powershell
git add .
```
Marca todos los archivos (respetando `.gitignore`).

```powershell
git status
```
Muestra qué se va a guardar. ✅ Deben aparecer `Dockerfile`, `backend/app/...`, `frontend/...`.

> 🚨 **PARA Y REVISA:** si en la lista aparece **`.env`** o **`backend/.env`**, **NO sigas**. Tu `.gitignore` está mal escrito o no está en la raíz. Corrígelo (Capítulo 1, sección 1.5) y ejecuta `git rm -r --cached .` y luego `git add .` otra vez. Tampoco deben aparecer `.venv` ni `__pycache__`.

```powershell
git commit -m "Mi chatbot con LangChain"
```
Guarda una "foto" (un *commit*).

```powershell
git branch -M main
```

```powershell
git remote add origin https://github.com/TU_USUARIO/chatbot-agente.git
```
Conecta con tu repositorio. **Cambia `TU_USUARIO`** por tu usuario real.

```powershell
git push -u origin main
```
**Sube** todo.

La primera vez se abrirá el navegador pidiendo que **inicies sesión en GitHub** y autorices a Git. Acepta.

✅ **Deberías ver** al final: `Branch 'main' set up to track remote branch 'main' from 'origin'.`

---

## 7.5 · Comprobar en GitHub

Actualiza la página de tu repositorio. Debes ver en la **raíz**:

```
backend/
frontend/
.dockerignore
.gitignore
Dockerfile
```

Ahora la **comprobación de seguridad**: entra a la carpeta `backend/` en GitHub y confirma que **NO existe** un archivo `.env`. Solo debe haber `app/`, `requirements.txt` y `probar_agente.py`.

> 🚨 **Si subiste tu clave por error:** no basta con borrar el archivo (queda en el historial). **Entra a OpenAI → API keys, borra esa clave y crea una nueva.** Luego corrige el `.gitignore`.

> 🔑 El `Dockerfile` **debe estar en la raíz del repositorio**. Si está dentro de una subcarpeta, Render no lo encontrará.

---

## 7.6 · Cómo subir cambios después

```powershell
git add .
git commit -m "Describe qué cambiaste"
git push
```

Render (siguiente capítulo) **se vuelve a desplegar solo**.

---

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `git no se reconoce` | Reinstala Git (Capítulo 0) y reabre la terminal. |
| `Author identity unknown` | Faltó el paso 7.2. |
| `remote origin already exists` | Corrige la dirección: `git remote set-url origin https://github.com/TU_USUARIO/chatbot-agente.git`. |
| `Repository not found` / `Authentication failed` | La dirección tiene mal el usuario o no iniciaste sesión. Revisa y repite `git push -u origin main`. |
| `rejected ... fetch first` | Marcaste "Add a README" al crear el repositorio. Bórralo y créalo de nuevo, vacío. |
| `git status` muestra miles de archivos (`.venv`) | `.gitignore` mal escrito o fuera de la raíz. Corrígelo, ejecuta `git rm -r --cached .venv` y `git add .`. |

---

## ✔️ Fin del Capítulo 7

Tu código está en GitHub, sin tu clave. Falta el último paso.

👉 **Siguiente:** [Capítulo 8 · Desplegar en Render](08_Desplegar_en_Render.md)
