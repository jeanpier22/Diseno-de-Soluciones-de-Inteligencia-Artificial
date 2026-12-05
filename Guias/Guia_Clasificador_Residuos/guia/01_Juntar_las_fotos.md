# Capítulo 1 · Juntar y ordenar las fotos

**Tiempo estimado:** 45 minutos.

> 💡 Si solo quieres aprender el flujo, **sáltate este capítulo**: el cuaderno puede descargar fotos de ejemplo.

## 1.1 · Cuántas fotos

- Mínimo **60 por clase**; mejor **150 o más**.
- Cantidades **parecidas** en todas las clases.

## 1.2 · Cómo tomarlas

| Haz esto | Por qué |
|---|---|
| Fotografía **muchos objetos distintos** | 100 fotos de la misma botella enseñan a reconocer *esa* botella |
| Cambia fondo, luz, ángulo y distancia | La red no debe aprender el fondo |
| Un solo objeto, **al centro** | El programa recorta el centro de la foto |
| Usa los mismos fondos en todas las clases | Si todo el vidrio está sobre la mesa roja, la red aprenderá "rojo = vidrio" |

⚠️ **No uses ráfagas.** Fotos casi iguales pueden caer unas en entrenamiento y otras en prueba, y la precisión saldrá engañosamente alta.

🔒 **Privacidad:** sin rostros, documentos, placas ni nombres en las fotos.

## 1.3 · Ordenarlas

Formato **JPG o PNG**. Si tu iPhone guarda en HEIC, cambia a *Ajustes → Cámara → Formatos → Más compatible*.

```
fotos/
├── papel/
├── plastico/
└── vidrio/
```

El **nombre de cada carpeta es el nombre de la clase**: en minúsculas, sin espacios ni tildes.

Clic derecho sobre `fotos` → **Comprimir en archivo ZIP**. Obtendrás `fotos.zip`.

👉 **Siguiente:** [Capítulo 2 · Entrenar en Colab](02_Entrenar_en_Colab.md)
