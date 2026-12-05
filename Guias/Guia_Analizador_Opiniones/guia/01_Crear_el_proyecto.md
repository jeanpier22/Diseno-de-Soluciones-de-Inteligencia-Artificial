# Capítulo 1 · Crear el proyecto

Crea la carpeta `analizador-opiniones` en una ruta corta y fuera de OneDrive (por ejemplo `C:\proyectos`). Ábrela en VS Code y crea:

```
entrenamiento/
backend/app/
backend/modelo/
frontend/
```

Crea además el archivo vacío `backend/app/__init__.py`.

## `.gitignore`

```text
.venv/
__pycache__/
*.pyc
entrenamiento/datos/
entrenamiento/resultados/
```

## `entrenamiento/requirements.txt`

```text
tensorflow==2.21.0
keras==3.15.1
pandas==3.1.2
matplotlib==3.11.2
```

## `backend/requirements.txt`

```text
tensorflow==2.21.0
keras==3.15.1
fastapi==0.165.0
uvicorn[standard]==0.55.0
```

## Entorno virtual

En la terminal, desde la raíz del proyecto:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r entrenamiento\requirements.txt -r backend\requirements.txt
```

✅ Verás `(.venv)` al inicio de la línea. La instalación tarda varios minutos.

⚠️ Si dice que la ejecución de scripts está deshabilitada: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

👉 **Siguiente:** [Capítulo 2](02_Entrenar_en_local.md)
