# Capítulo 1 · Entrenar y comparar en Colab

👉 **[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/jeanpier22/Diseno-de-Soluciones-de-Inteligencia-Artificial/blob/main/Guias/Guia_Analizador_Opiniones/colab/Entrenar_Analizador_Opiniones_Colab.ipynb)**

1. **Archivo → Guardar una copia en Drive**.
2. **Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU**.
3. Ejecuta las celdas en orden con `Shift` + `Enter`. Deja `ORIGEN = "ejemplo"` la primera vez.

## Resultados de referencia

Obtenidos al ejecutar el código del cuaderno en una PC con Windows, sin GPU. Los tuyos variarán.

| Prueba | Tu red | BERT preentrenado |
|---|---|---|
| Precisión en 300 reseñas de prueba | 96.0 % | 95.0 % |
| Segundos para esas 300 | 0.3 | 62.9 |
| Parámetros | 1.3 millones | 167 millones |

En las 656 reseñas de prueba completas, tu red acertó 94.7 %. En la comparación, una respuesta de 3 estrellas de BERT cuenta como fallo (ocurrió 9 veces).

> 🧠 **¿La red pequeña es "mejor"?** En reseñas de hoteles rindió parecido porque **se entrenó justo con ese tipo de texto**. No significa que entienda mejor el español.

## Frases que ponen a prueba

| Frase | Tu red (% positiva) | BERT |
|---|---|---|
| Todo excelente, volveremos | 100 % | 5 estrellas |
| Pésimo servicio y habitación sucia | 0 % | 1 estrella |
| No está nada mal | **0 %** ❌ | 3 estrellas |
| No me gustó la comida | 5 % | 1 estrella |
| Qué rico esperar dos horas para entrar | **66 %** ❌ | 3 estrellas |
| Bonito el local pero pésima la atención | 0 % | 3 estrellas |
| El cuarto estaba bien paja | **5 %** ❌ (en Perú es un elogio) | 3 estrellas |

Fíjate: tu red falla **con mucha seguridad**. Una probabilidad alta no garantiza que tenga razón.

## Usar tus propias opiniones

Prepara un CSV como [`plantilla_opiniones.csv`](../datos/plantilla_opiniones.csv), con las columnas `texto` y `etiqueta` (`positiva` o `negativa`), guardado en **UTF-8**. Usa `ORIGEN = "ambas"` para sumarlas a las de hoteles; con `"propias"` necesitarás varios cientos para obtener algo útil.

🔒 No incluyas nombres, teléfonos ni datos de personas.

📝 Descarga **`opiniones.keras`** y anota las versiones del Paso 9.

👉 **Siguiente:** [Capítulo 2 · Crear el proyecto](02_Crear_el_proyecto.md)
