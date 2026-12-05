# Capítulo 6 · Desplegar en Streamlit Community Cloud

**Tiempo estimado:** 20 minutos.

> Los nombres de los botones pueden cambiar con el tiempo. Documentación oficial: <https://docs.streamlit.io/deploy/streamlit-community-cloud>

1. Entra a <https://share.streamlit.io> e inicia sesión **con GitHub** (autoriza el acceso).
2. Arriba a la derecha: **Create app** → indica que ya tienes una app.
3. Completa:

| Campo | Valor |
|---|---|
| Repository | `TU_USUARIO/clasificador-residuos` |
| Branch | `main` |
| Main file path | `app.py` |
| App URL | el nombre que quieras, por ejemplo `residuos-grupo3` |

4. **Advanced settings** → Python **3.12** → **Save**.
5. **Deploy**.

La primera vez tarda varios minutos porque instala TensorFlow. Puedes ver el avance en el registro de la derecha.

✅ **Deberías ver** tu aplicación en `https://...streamlit.app`. Ábrela desde el celular con datos móviles.

## Cosas que debes saber

- 😴 Tras **12 horas sin visitas** la app se duerme. Cualquiera puede despertarla con el botón que aparece.
- 📦 Los recursos gratuitos son limitados (memoria entre unos 690 MB y 2.7 GB según la documentación, con cifras de febrero de 2024). Esta app usó unos 450 MB en una prueba en Windows.
- 🔁 Cada vez que cambies algo en GitHub, la app se actualiza.
- 🐍 Para cambiar la versión de Python hay que **borrar la app y desplegarla de nuevo**.
- 🌍 La app es pública: no subas claves ni datos personales.

👉 **Siguiente:** [Capítulo 7 · Reto por grupos](07_Reto_por_grupos.md)
