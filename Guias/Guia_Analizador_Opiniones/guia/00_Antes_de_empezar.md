# Capítulo 0 · Antes de empezar

## ¿Qué vamos a construir?

```
 entrenamiento/entrenar.py ─► backend/modelo/opiniones.keras
 navegador (frontend) ──► API (backend) ──► la red ──► positiva / negativa
```

## ¿Cómo lee texto una red neuronal?

| Paso | Ejemplo |
|---|---|
| 1. Limpiar | `¡La comida llegó FRÍA!` → `la comida llegó fría` |
| 2. Vocabulario | cada palabra conocida tiene un número; la desconocida es `1` |
| 3. Embedding | cada número pasa a ser 64 valores que la red aprende |
| 4. Convolución | mira grupos de 3 palabras seguidas |
| 5. Salida | de 0 (negativa) a 1 (positiva) |

## Lo que necesitas

- **Python 3.12** (<https://www.python.org/downloads/>), marcando *Add python.exe to PATH*.
- **Visual Studio Code** con la extensión Python.
- Unos **5 GB libres** (TensorFlow y, para la comparación, PyTorch).
- Cuentas de **ngrok**, **GitHub** y **Render** (para los últimos capítulos).

No hace falta tarjeta gráfica.

👉 **Siguiente:** [Capítulo 1](01_Crear_el_proyecto.md)
