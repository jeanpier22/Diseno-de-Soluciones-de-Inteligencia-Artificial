# Capítulo 8 · Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| Colab entrena muy lento | Sin GPU | Cambia el tipo de entorno a GPU y ejecuta todo de nuevo |
| `Se necesitan al menos 2 carpetas` | El zip no tiene una carpeta por clase | Revisa la estructura del Capítulo 1 |
| `UnidentifiedImageError` en el Paso 3 | Hay un archivo dañado o que no es imagen | Bórralo y vuelve a comprimir |
| `streamlit no se reconoce` | Entorno no activado | `.venv\Scripts\activate` |
| Error al cargar `clasificador.keras` | Versiones distintas a las de Colab | Copia en `requirements.txt` las del Paso 9 y reinstala |
| `No such file or directory: modelo/...` | Falta la carpeta `modelo` o está anidada (`modelo/modelo`) | Corrige la estructura, en tu PC y en GitHub |
| La nube dice `ModuleNotFoundError` | `requirements.txt` falta o no está junto a `app.py` | Súbelo a la raíz |
| La instalación falla en la nube | Versión de Python incompatible | Borra la app y despliega con Python 3.12 |
| "Gone over its resource limits" | Falta de memoria | Reinicia la app desde su menú; no cargues el modelo fuera de `@st.cache_resource` |
| La cámara no se activa | Permiso denegado | Permite la cámara en el navegador |
| Acierta en Colab y falla con tu celular | Fotos de entrenamiento poco variadas | Agrega fotos parecidas a las del uso real y vuelve a entrenar |

## Actualizar el modelo

Entrena de nuevo, reemplaza los **dos** archivos de `modelo/` y súbelos a GitHub.
