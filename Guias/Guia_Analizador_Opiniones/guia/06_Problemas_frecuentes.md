# Capítulo 6 · Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `NameError` en una celda | Te saltaste una anterior | *Ejecutar todas* desde arriba |
| `UnicodeDecodeError` al subir tu CSV | No está en UTF-8 | En Excel: *Guardar como → CSV UTF-8* |
| `no attribute 'etiqueta'` | Columnas mal nombradas o separadas por `;` | Usa `texto,etiqueta` separadas por coma |
| El paso de BERT tarda mucho | Sin GPU, es normal | Activa la GPU o reduce la muestra |
| Error al cargar `opiniones.keras` | Versiones distintas a Colab | Copia en `requirements.txt` las del Paso 9 |
| `streamlit no se reconoce` | Entorno no activado | `.venv\Scripts\activate` |
| `ModuleNotFoundError` en la nube | `requirements.txt` no está junto a `app.py` | Súbelo a la raíz |
| Todo sale positivo o negativo | Datos desequilibrados o muy pocos | Revisa los conteos del Paso 2 y agrega opiniones |
| Falla con frases de otro tema | Solo aprendió reseñas de hoteles | Reentrena con opiniones de tu tema |
