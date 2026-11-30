# Capítulo 2 · Crear el proyecto y cargar el modelo

**Tiempo estimado:** 25 minutos.
**Qué vas a lograr:** una carpeta ordenada, un entorno virtual, las librerías instaladas y una prueba en la terminal que demuestra que tu modelo, entrenado en Colab, **funciona en tu computador**.

---

## 2.1 · Crear la carpeta y abrirla en VS Code

1. En el Explorador de archivos crea una carpeta llamada **`clasificador-digitos`** (por ejemplo en `Documentos`). Evita rutas con tildes o espacios raros.
2. Abre **VS Code** → **Archivo → Abrir carpeta...** → elige `clasificador-digitos`. Si pregunta *"¿Confías en los autores?"*, responde **Sí**.
3. Abre la terminal: **Terminal → Nueva terminal** (atajo: `Ctrl` + `ñ`).

> A partir de ahora **todos los comandos se escriben en esa terminal**.

---

## 2.2 · Crear la estructura de carpetas

```powershell
mkdir backend, backend\app, backend\modelo, frontend
New-Item backend\app\__init__.py -ItemType File
```

En VS Code debes ver:

```
clasificador-digitos/
├── backend/
│   ├── app/
│   │   └── __init__.py
│   └── modelo/
└── frontend/
```

| Carpeta | Contendrá |
|---|---|
| `backend/app` | El código de la API (`main.py`, `preproceso.py`) |
| `backend/modelo` | El archivo del modelo entrenado |
| `frontend` | La página web (`index.html`) |

---

## 2.3 · Colocar el modelo

Toma el archivo **`digitos_cnn.keras`** que descargaste de Colab en el Capítulo 1 (suele estar en `Descargas`) y **cópialo** a `backend\modelo\`. Puedes arrastrarlo desde el Explorador hasta la carpeta `modelo` dentro de VS Code.

✅ **Comprobación:**

```powershell
dir backend\modelo
```

Debe listar `digitos_cnn.keras` (~450 KB).

> ¿No lo tienes? Puedes usar el de esta guía: `proyecto_final\backend\modelo\digitos_cnn.keras`. Pero lo ideal es usar **el tuyo**.

---

## 2.4 · Crear el entorno virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
```

✅ **Deberías ver** que la línea de la terminal empieza con `(.venv)`.

⚠️ **Si sale un error rojo** de *"la ejecución de scripts está deshabilitada"*: ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (responde `S`) y repite la activación.

> 🔁 **Regla de oro:** cada vez que abras una **terminal nueva**, activa el entorno con `.venv\Scripts\activate`. Si no ves `(.venv)`, actívalo.

---

## 2.5 · Instalar las librerías

Crea **`backend/requirements.txt`** con este contenido y guarda:

```text
tensorflow==2.21.0
keras==3.15.1
fastapi==0.165.0
uvicorn[standard]==0.55.0
pillow==13.0.0
python-multipart==0.0.34
```

| Librería | Para qué sirve |
|---|---|
| `tensorflow` + `keras` | Cargar y ejecutar la red neuronal |
| `fastapi` | Construir la API |
| `uvicorn` | El servidor que ejecuta la API |
| `pillow` | Leer y transformar imágenes |
| `python-multipart` | Permite que la API reciba archivos subidos |

Instálalas (con `(.venv)` activo):

```powershell
pip install -r backend\requirements.txt
```

⏳ **Tarda de 5 a 10 minutos** (TensorFlow pesa unos 600 MB). Al final dice `Successfully installed ...`.

> 💡 Si Colab entrenó con otra versión de Keras 3 y al cargar da error, ver el Capítulo 6.

---

## 2.6 · Prueba: ¿carga mi modelo?

Antes de crear la API, comprobemos lo esencial en la terminal. Crea **`backend/probar_modelo.py`**:

```python
"""Prueba rapida: carga el modelo y predice con una imagen de ejemplo de MNIST."""
import keras
import numpy as np

modelo = keras.saving.load_model("modelo/digitos_cnn.keras")
print("Modelo cargado. Entrada esperada:", modelo.input_shape)

# Tomamos 5 imagenes de prueba de MNIST y comparamos con su respuesta real
(_, _), (x_test, y_test) = keras.datasets.mnist.load_data()
x = x_test[:5].reshape(-1, 28, 28, 1).astype("float32")

predicciones = modelo.predict(x, verbose=0).argmax(axis=1)
print("Reales:    ", y_test[:5])
print("Predichos: ", predicciones)
```

Ejecútalo **desde la carpeta backend**:

```powershell
cd backend
python probar_modelo.py
```

✅ **Deberías ver** (la primera vez tarda unos segundos en descargar MNIST):

```
Modelo cargado. Entrada esperada: (None, 28, 28, 1)
Reales:     [7 2 1 0 4]
Predichos:  [7 2 1 0 4]
```

Las dos filas deben coincidir (o casi). Si es así, **tu modelo ya funciona fuera de Colab**.

> 🧠 **Concepto:** `(None, 28, 28, 1)` significa "un número cualquiera de imágenes (`None`), de 28×28 píxeles y 1 canal". Es exactamente lo que prepara la función `preparar` que escribirás en el próximo capítulo.

---

## ✔️ Fin del Capítulo 2

- [ ] Tengo la estructura de carpetas
- [ ] `digitos_cnn.keras` está en `backend\modelo\`
- [ ] `(.venv)` activo y librerías instaladas
- [ ] `probar_modelo.py` muestra predicciones correctas

👉 **Siguiente:** [Capítulo 3 · Crear la API](03_Crear_la_API.md)
