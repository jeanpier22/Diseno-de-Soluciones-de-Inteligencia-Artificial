# Capítulo 0 · Antes de empezar

**Tiempo estimado:** 20 minutos.

## 0.1 · ¿Qué vamos a construir?

```
 tus fotos ─► Google Colab ─► clasificador.keras ─► app.py ─► GitHub ─► Streamlit Community Cloud
              (entrenar)        (el "cerebro")      (página)   (código)    (dirección en internet)
```

## 0.2 · ¿Qué es el *transfer learning*?

En la guía de dígitos entrenaste una red **desde cero** con 60 000 imágenes. Casi nunca se tienen tantas.

Con **transfer learning** tomas una red que **ya aprendió a ver** (MobileNetV2, entrenada con más de un millón de fotos), la **congelas** y le agregas una capa nueva que aprende **tus clases**. Con unos cientos de fotos ya se logran buenos resultados.

Es como contratar a alguien que ya sabe observar y solo enseñarle a separar tu basura.

| Palabra | En simple |
|---|---|
| **Modelo preentrenado** | Red que ya fue entrenada por otros con muchos datos |
| **Congelar** | No modificar sus parámetros al entrenar |
| **Ajuste fino** (*fine-tuning*) | Descongelar las últimas capas y afinarlas con mucho cuidado |
| **Desplegar** | Publicar la aplicación para que otros la usen |
| **Repositorio** | La carpeta de tu proyecto guardada en GitHub |

## 0.3 · Lo que necesitas

1. **Cuenta de Google** para <https://colab.research.google.com>.
2. **Python 3.12** de <https://www.python.org/downloads/>. Al instalar marca **"Add python.exe to PATH"**.
3. **Visual Studio Code** (<https://code.visualstudio.com/>) con la extensión **Python**.
4. **Cuenta de GitHub** (<https://github.com>).
5. Para el despliegue entrarás a <https://share.streamlit.io> con tu cuenta de GitHub.

Comprueba en PowerShell:

```powershell
python --version
```

✅ **Deberías ver:** `Python 3.12.x`.

👉 **Siguiente:** [Capítulo 1 · Juntar y ordenar las fotos](01_Juntar_las_fotos.md)
