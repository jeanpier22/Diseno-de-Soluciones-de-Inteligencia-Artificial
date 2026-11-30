# Capítulo 6 · Problemas frecuentes

Busca tu síntoma en la tabla. Cada sección corresponde a un capítulo.

---

## Entrenamiento (Colab · Capítulo 1)

| Síntoma | Causa probable | Solución |
|---|---|---|
| `NameError: name 'modelo' is not defined` | Te saltaste una celda | *Entorno de ejecución → Ejecutar todas* |
| El entrenamiento es muy lento | Estás en CPU | *Entorno de ejecución → Cambiar tipo → GPU T4* (opcional) |
| `val_accuracy` baja mientras `accuracy` sube | Sobreajuste | Deja el `Dropout` y el aumento de datos; `EarlyStopping` ya te protege |
| La precisión se queda en ~10 % | La red no aprende (error en los datos o te saltaste una celda de preparación) | Reinicia el entorno y ejecuta todo en orden |
| Falla con **tu** dígito pero acierta en las pruebas | Tu imagen es muy distinta a MNIST | Trazo grueso, dígito grande, fondo liso, buena luz |
| `files.upload()` no abre el selector | El navegador bloqueó la ventana | Permite ventanas emergentes para Colab |

## Instalación y proyecto (Capítulo 2)

| Síntoma | Causa probable | Solución |
|---|---|---|
| `python no se reconoce como un comando` | Python sin "Add to PATH" | Reinstala marcando la casilla |
| Error rojo al activar `.venv` ("ejecución de scripts deshabilitada") | Política de PowerShell | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y repite |
| `pip install tensorflow` falla con *"No matching distribution"* | Python demasiado nuevo o de 32 bits | Usa Python **3.12 de 64 bits** |
| Instalar TensorFlow tarda muchísimo | Pesa ~600 MB | Es normal; espera 5–10 minutos |
| `No se ve (.venv)` en la terminal | Terminal nueva sin activar | `.venv\Scripts\activate` |

## API (Capítulo 3)

| Síntoma | Causa probable | Solución |
|---|---|---|
| `FileNotFoundError ... digitos_cnn.keras` | El modelo no está donde se espera | Debe estar en `backend\modelo\digitos_cnn.keras` |
| `ModuleNotFoundError: No module named 'app'` | Ejecutaste `uvicorn` desde otra carpeta | Hazlo **dentro de `backend`** |
| `ModuleNotFoundError: No module named 'keras'` / `PIL` / `multipart` | Falta una librería o no activaste `.venv` | Activa el entorno y repite `pip install -r backend\requirements.txt` |
| Error al **cargar** el modelo (`... deserializ ...`) | Versión de Keras distinta a la de Colab | Actualiza: `pip install -U keras tensorflow`, o vuelve a entrenar y descargar |
| `Form data requires "python-multipart"` | Falta esa librería | Está en `requirements.txt`; reinstálalo |
| `422` al predecir | La imagen está en blanco | Dibuja algo |
| `400 No pude leer la imagen` | El archivo no es PNG/JPG | Sube una imagen |
| `Address already in use` | El puerto 8000 está ocupado | Cierra la otra terminal con uvicorn, o usa `--port 8001` |

## Página y ngrok (Capítulos 4 y 5)

| Síntoma | Causa probable | Solución |
|---|---|---|
| La página no carga (`Internal Server Error` en `/`) | Falta `frontend\index.html` o está en otra carpeta | Debe estar en `frontend\index.html`, al lado de `backend` |
| Dibujo pero no pasa nada | La API no está encendida o hay un error de JavaScript | Revisa la terminal de la API; en el navegador `F12` → pestaña **Consola** |
| En el celular el dedo **hace scroll** en vez de dibujar | Falta `touch-action: none` en el `canvas` | Verifica que esté en el CSS del canvas |
| Acierta mal y siempre el mismo dígito | Preprocesamiento distinto al del entrenamiento | Usa el `preproceso.py` de la guía sin modificarlo |
| `ngrok` no se reconoce | Terminal abierta antes de instalar | Ciérrala y ábrela de nuevo |
| `ERR_NGROK_4018` | Falta el authtoken | `ngrok config add-authtoken ...` |
| `Bad Gateway` / `ERR_NGROK_8012` | La API no está encendida | Enciéndela en la Terminal 1 |

---

## Regla general para depurar

1. **Lee el último renglón** del error: casi siempre dice qué pasó.
2. Identifica **en qué etapa** falla: ¿Colab, instalación, API o página?
3. Prueba esa etapa **sola** (por ejemplo `/docs` antes que la página).
4. Compara tus archivos con la carpeta **`proyecto_final`**.
