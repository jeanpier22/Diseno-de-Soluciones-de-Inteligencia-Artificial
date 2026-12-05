# Capítulo 5 · Subir a GitHub

**Tiempo estimado:** 20 minutos.

La nube leerá tu código desde GitHub.

## 5.1 · Crear el repositorio

En <https://github.com> → **New repository** → nombre `clasificador-residuos` → **Public** → **Create repository**.

## 5.2 · Subir los archivos (desde el navegador)

1. En el repositorio vacío elige **uploading an existing file**.
2. Arrastra `app.py`, `clasificador.py`, `probar_modelo.py`, `requirements.txt`, `.gitignore` y **la carpeta `modelo`**.
3. **Commit changes**.

⛔ **No subas** `.venv` (pesa muchísimo) ni `__pycache__`.

✅ En la página del repositorio, `app.py` y `requirements.txt` deben estar **en la raíz**, y `modelo/` debe contener `clasificador.keras` (unos 10 MB) y `clases.json`.

<details>
<summary>Alternativa con Git en la terminal</summary>

```powershell
git init
git add .
git commit -m "Clasificador de residuos"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/clasificador-residuos.git
git push -u origin main
```
</details>

👉 **Siguiente:** [Capítulo 6 · Desplegar en la nube](06_Desplegar_en_Streamlit.md)
