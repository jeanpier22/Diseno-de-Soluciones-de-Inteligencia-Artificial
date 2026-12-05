# Capítulo 3 · La aplicación y la prueba en local

## `app.py`

```python
"""Pagina web del analizador. Se ejecuta con:  streamlit run app.py"""
import streamlit as st

from analizador import analizar, cargar_modelo, limpiar, palabras_desconocidas

# --- Cambia estos textos para tu tema -------------------------------------
TITULO = "💬 Analizador de opiniones"
DESCRIPCION = "Escribe una opinión sobre un hotel o su comida y la red dirá si es positiva o negativa."
EJEMPLO = "La habitación estaba sucia y nadie nos ayudó"
POSITIVA_DESDE = 0.65  # desde aqui se considera positiva
NEGATIVA_HASTA = 0.35  # hasta aqui se considera negativa
# --------------------------------------------------------------------------

st.set_page_config(page_title="Analizador de opiniones", page_icon="💬")


@st.cache_resource(show_spinner="Cargando la red neuronal...")
def obtener_modelo():
    """La red se carga una sola vez y la comparten todos los visitantes."""
    return cargar_modelo()


st.title(TITULO)
st.write(DESCRIPCION)

modelo = obtener_modelo()

texto = st.text_area("Tu opinión", placeholder=EJEMPLO, max_chars=2000)
if not st.button("Analizar", type="primary"):
    st.stop()

if not limpiar(texto):
    st.warning("Escribe una opinión con palabras.")
    st.stop()

positiva = analizar(modelo, texto)

if positiva >= POSITIVA_DESDE:
    st.success(f"😊 **Positiva** ({positiva:.0%})")
elif positiva <= NEGATIVA_HASTA:
    st.error(f"😞 **Negativa** ({1 - positiva:.0%})")
else:
    st.warning("🤔 **No estoy seguro.** Puede ser una opinión mixta.")

st.progress(positiva, text=f"positiva: {positiva:.1%}")
st.progress(1 - positiva, text=f"negativa: {1 - positiva:.1%}")

nuevas = palabras_desconocidas(modelo, texto)
if nuevas:
    st.info("Palabras que la red no conoce: " + ", ".join(nuevas))

st.caption("La red aprendió con reseñas de hoteles. Con otros temas, ironía o jerga puede equivocarse.")
```

## Probar

```powershell
streamlit run app.py
```

✅ Se abre `http://localhost:8501`. Si pide un correo la primera vez, presiona Enter. Para detenerla: `Ctrl` + `C`.

Prueba:

1. Una opinión claramente positiva y una negativa.
2. `No está nada mal`.
3. Una frase con jerga. Mira la lista de **palabras que la red no conoce**.
4. La misma palabra con y sin tilde (`pésimo` / `pesimo`): para la red son palabras distintas.

👉 **Siguiente:** [Capítulo 4 · Subir a GitHub y desplegar](04_Subir_y_desplegar.md)
