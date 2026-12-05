# Capítulo 2 · Entrenar en Colab

**Tiempo estimado:** 30 a 40 minutos.

👉 **[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Clasificador_Residuos/colab/Entrenar_Clasificador_Residuos_Colab.ipynb)**

1. **Archivo → Guardar una copia en Drive**.
2. **Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU**.
3. En el Paso 2 elige `ORIGEN = "ejemplo"` o `ORIGEN = "propias"` (y subes `fotos.zip`).
4. Ejecuta las celdas **en orden** con `Shift` + `Enter`.

## Qué deberías ver

| Paso | Resultado esperado (con las fotos de ejemplo) |
|---|---|
| 2 | papel 594, plastico 482, vidrio 501 |
| 3 | Una cuadrícula de fotos con su clase |
| 5 | `val_accuracy` cerca de 0.85-0.90 |
| 6 | Una pequeña mejora o similar |
| 7 | Precisión de prueba cercana a **89 %** y la matriz de confusión |
| 9 | Se descarga **`modelo.zip`** y se imprimen las versiones |

Tus números variarán un poco. Con fotos propias pueden ser muy distintos.

## Cómo leer los resultados

- **Matriz de confusión:** la diagonal son los aciertos. Fuera de ella ves qué clases confunde (suele ser plástico con vidrio, porque ambos son transparentes).
- **Entrenamiento alto y validación baja:** está memorizando. Consigue más fotos y más variadas.
- **100 % de precisión:** desconfía. Revisa fotos repetidas o fondos distintos por clase.

📝 **Anota** las líneas `tensorflow==...` y `keras==...` del Paso 9. Las usarás en el siguiente capítulo.

👉 **Siguiente:** [Capítulo 3 · Crear el proyecto](03_Crear_el_proyecto.md)
