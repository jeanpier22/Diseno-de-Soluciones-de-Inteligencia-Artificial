# Capítulo 1 · Entrenar la red en Colab

**Tiempo estimado:** 30 a 40 minutos.
**Qué vas a lograr:** entrenar una red neuronal que acierta entre 98 y 99 % de los dígitos, probarla con tu propia letra y **descargar el archivo `digitos_cnn.keras`**.

---

## 1.1 · Abrir el cuaderno

Abre este enlace (necesitas estar con tu cuenta de Google):

👉 **[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Red_Neuronal_Imagenes/colab/Entrenar_CNN_Digitos_Colab.ipynb)**

> Si prefieres, el archivo está en esta guía: `colab/Entrenar_CNN_Digitos_Colab.ipynb`. En Colab: **Archivo → Subir cuaderno**.

Guárdate **tu propia copia** (**Archivo → Guardar una copia en Drive**) para poder modificarla.

### Cómo se usa un cuaderno de Colab

- Está hecho de **celdas**: unas de **texto** (explican) y otras de **código** (se ejecutan).
- Para ejecutar una celda de código: haz clic en ella y presiona **`Shift` + `Enter`** (o el botón ▶ a su izquierda).
- Ejecuta **en orden, de arriba hacia abajo**, y **espera** a que termine (el círculo ▶ deja de girar) antes de pasar a la siguiente.
- La primera vez puede decir *"Esta aplicación no fue creada por Google"*: es normal, elige **Ejecutar de todos modos**.

---

## 1.2 · Recorrido por el cuaderno

El cuaderno tiene 8 pasos. Aquí tienes qué hace cada uno y **qué deberías ver**, para que compruebes que vas bien.

### Paso 1 · Preparar el entorno
Importa las librerías (NumPy, Matplotlib, Keras). ✅ Imprime `Keras: 3.x.x`.

### Paso 2 · Conocer los datos
Descarga **MNIST**: 60 000 imágenes para entrenar y 10 000 para probar.
✅ Debe mostrar `(60000, 28, 28)` y una fila de dígitos dibujados con su etiqueta.

> 🧠 **Concepto: ¿por qué separar "entrenamiento" y "prueba"?** Para saber si la red *aprendió* o solo *memorizó*. Es como un examen: no puedes evaluarte con las mismas preguntas que estudiaste. Las 10 000 imágenes de prueba la red **nunca las ve** al entrenar.

### Paso 3 · Preparar los datos
Le agrega a cada imagen un canal: `(28, 28)` → `(28, 28, 1)`. ✅ `(60000, 28, 28, 1)`.

> 🧠 La división entre 255 (normalizar) **no se hace aquí sino dentro de la red** (capa `Rescaling`). Así la API, más adelante, le pasará la imagen tal cual y no habrá errores de "olvidé normalizar".

### Paso 4 · Construir la red
Define las capas con `keras.Sequential([...])`. El cuaderno explica cada una en una tabla. ✅ `modelo.summary()` muestra la arquitectura y unos **35 000 parámetros**.

Lo esencial:

| Capa | Para qué |
|---|---|
| `Conv2D` + `MaxPooling2D` (×2) | Detectar bordes y curvas, de simples a complejas |
| `Dropout` | Evitar que memorice |
| `Dense(10, softmax)` | Las 10 probabilidades finales |
| `RandomTranslation/Zoom/Rotation` | **Aumento de datos:** mueve y gira un poco las imágenes *al entrenar*, para que luego entienda dígitos mal centrados |

### Paso 5 · Entrenar
`modelo.fit(...)` hace el aprendizaje. Verás una línea por época con `accuracy` (aciertos en entrenamiento) y `val_accuracy` (aciertos en validación).

✅ **Deberías ver** que ambas suben rápido: ~95 % en la primera época y **más de 98 %** pronto. Tarda de 1 a 5 minutos según uses GPU o no.

⚠️ **Señal de alerta (sobreajuste):** si `accuracy` sigue subiendo pero `val_accuracy` se estanca o baja, la red está memorizando. Por eso el cuaderno incluye `EarlyStopping` y `Dropout`.

### Paso 6 · Medir
`modelo.evaluate(...)` con las 10 000 imágenes de prueba. ✅ Precisión de **98 a 99 %**.

Después verás la **matriz de confusión** (fila = dígito real, columna = lo que predijo; cuanto más fuerte la diagonal, mejor) y **ejemplos donde falló**. Mira esos errores: muchos son ambiguos incluso para ti.

### Paso 7 · Probarla con tu propio dígito
La parte más divertida:

1. Escribe **un dígito grande** en una hoja con marcador grueso y tómale una foto (o dibújalo en una app y guarda la imagen).
2. Ejecuta la celda y presiona **Elegir archivos** para subirla.

✅ Verás el dígito ya "limpio y centrado" (lo que de verdad ve la red) y un gráfico de probabilidades.

> 🧠 **Concepto clave: el preprocesamiento.** La función `preparar` recorta el dígito, lo escala a 20 píxeles y lo centra en 28×28, **como en MNIST**. Una foto cruda (enorme, torcida, con fondo) no se parece a lo que la red aprendió y fallaría. **En producción debes preparar la entrada exactamente igual que en el entrenamiento.** En el Capítulo 3 tu API usará esta misma función.

### Paso 8 · Guardar y descargar
`modelo.save("digitos_cnn.keras")` guarda arquitectura y parámetros en **un solo archivo**, y `files.download(...)` lo baja a tu computador.

✅ El navegador descarga **`digitos_cnn.keras`** (~400 KB). **Guárdalo**: es el producto de este capítulo.

---

## 1.3 · Experimenta (opcional, muy recomendable)

Cambia **una cosa a la vez** en el Paso 4 o 5, vuelve a ejecutar desde ahí y mira qué pasa con la precisión:

| Prueba | Qué aprenderás |
|---|---|
| Quita `layers.Dropout(0.3)` | ¿Sube el sobreajuste? |
| Quita las 3 capas de aumento de datos | ¿Falla más con tus dibujos del Paso 7? |
| Cambia `Conv2D(32, ...)` a `Conv2D(8, ...)` | ¿Cuánta red necesitas realmente? |
| Cambia `epochs=12` a `epochs=2` | ¿Cuánto aprende en tan poco tiempo? |

---

## ✔️ Fin del Capítulo 1

- [ ] Ejecuté todas las celdas sin errores
- [ ] Obtuve entre 98 y 99 % de precisión en el Paso 6
- [ ] Probé la red con mi propio dígito (Paso 7)
- [ ] Descargué `digitos_cnn.keras`

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `NameError: name 'modelo' is not defined` | Te saltaste una celda. Ejecuta el cuaderno de nuevo **desde arriba** (*Entorno de ejecución → Ejecutar todas*). |
| Descarga muy lenta de MNIST | Espera; solo es la primera vez. |
| `files.upload()` no abre el selector | Tu navegador bloqueó la ventana: permite ventanas emergentes para colab.research.google.com. |
| Se desconectó el entorno | Normal tras un rato inactivo. Ejecuta todo otra vez (son pocos minutos). |
| La red falla siempre con tu foto | Escribe más grueso y grande, con buena luz y fondo liso. Si la foto es muy oscura, la binarización no ve el trazo. |

👉 **Siguiente:** [Capítulo 2 · Crear el proyecto y cargar el modelo](02_Crear_el_proyecto.md)
