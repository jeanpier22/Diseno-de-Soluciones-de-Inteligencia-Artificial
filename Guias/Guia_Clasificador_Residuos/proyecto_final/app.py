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
