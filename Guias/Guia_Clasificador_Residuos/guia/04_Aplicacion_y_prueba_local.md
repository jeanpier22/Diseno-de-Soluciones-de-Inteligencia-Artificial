# Capítulo 4 · La aplicación y la prueba en local

**Tiempo estimado:** 25 minutos.

**Streamlit** crea una página web usando solo Python: no necesitas HTML.

## 4.1 · `app.py`

```python
"""Pagina web del clasificador. Se ejecuta con:  streamlit run app.py"""
import streamlit as st
from PIL import Image, UnidentifiedImageError

from clasificador import cargar_modelo, clasificar, preparar

# --- Cambia estos textos para tu tema -------------------------------------
TITULO = "♻️ Clasificador de residuos"
DESCRIPCION = "Sube o toma una foto de **un solo objeto** de papel, plástico o vidrio."
CONSEJOS = {
    "papel": "Va al contenedor de **papel y cartón**, seco y sin restos de comida.",
    "plastico": "Va al contenedor de **plásticos**, vacío y aplastado.",
    "vidrio": "Va al contenedor de **vidrio**, sin tapa.",
}
UMBRAL = 0.70  # por debajo de esta seguridad, la app avisa que duda
# --------------------------------------------------------------------------

st.set_page_config(page_title="Clasificador de residuos", page_icon="♻️")


@st.cache_resource(show_spinner="Cargando la red neuronal...")
def obtener_modelo():
    """La red se carga una sola vez y la comparten todos los visitantes."""
    return cargar_modelo()


st.title(TITULO)
st.write(DESCRIPCION)

modelo, clases = obtener_modelo()

origen = st.radio("¿De dónde sale la foto?", ["Subir un archivo", "Usar la cámara"], horizontal=True)
if origen == "Subir un archivo":
    archivo = st.file_uploader("Elige una foto", type=["jpg", "jpeg", "png"])
else:
    archivo = st.camera_input("Toma la foto")

if archivo is None:
    st.info("Esperando una foto.")
    st.stop()

try:
    foto = preparar(Image.open(archivo))
except (UnidentifiedImageError, OSError):
    st.error("No pude abrir ese archivo. Prueba con otra foto en formato JPG o PNG.")
    st.stop()

st.image(foto, caption="Esto es lo que ve la red (recorte central de 224×224)")

resultados = clasificar(modelo, clases, foto)
mejor, seguridad = resultados[0]

if seguridad >= UMBRAL:
    st.success(f"Es **{mejor}** ({seguridad:.0%} de seguridad)")
    if mejor in CONSEJOS:
        st.write(CONSEJOS[mejor])
else:
    st.warning(f"No estoy seguro. Lo más parecido es **{mejor}** ({seguridad:.0%}). Prueba con otra foto.")

st.subheader("Probabilidades")
for clase, probabilidad in resultados:
    st.progress(probabilidad, text=f"{clase}: {probabilidad:.1%}")

st.caption("La red solo conoce estas clases: " + ", ".join(clases) + ". Ante otra cosa, igual elegirá una.")
```

| Línea | Para qué |
|---|---|
| `@st.cache_resource` | Carga la red **una sola vez**, no en cada clic |
| `st.file_uploader` / `st.camera_input` | Recibir la foto desde un archivo o la cámara |
| `UMBRAL` | Si la seguridad es baja, la app **admite que duda** |
| `st.progress` | Una barra por cada clase |

## 4.2 · Probar

Con `(.venv)` activo:

```powershell
streamlit run app.py
```

✅ Se abre `http://localhost:8501`. Si es la primera vez y pide un correo, deja el campo vacío y presiona Enter.

Prueba tres cosas:

1. Una foto de cada clase.
2. Una foto con la cámara.
3. Algo que **no** sea papel, plástico ni vidrio (tu zapato). La red igual elegirá una clase, a veces con mucha seguridad: **solo conoce lo que le enseñaste**. Piensa cómo lo resolverías.

Para detener la app: `Ctrl` + `C`.

👉 **Siguiente:** [Capítulo 5 · Subir a GitHub](05_Subir_a_GitHub.md)
