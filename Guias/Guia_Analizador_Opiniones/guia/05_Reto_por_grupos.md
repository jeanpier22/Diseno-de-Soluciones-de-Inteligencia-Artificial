# Capítulo 5 · Reto por grupos

Elijan un tema: **delivery, cursos, películas, tiendas, transporte** u otro.

1. Escriban o recojan al menos **200 opiniones** (mitad positivas, mitad negativas), sin datos personales.
2. **Antes de reentrenar**, anoten cuánto acierta la red de hoteles en 40 opiniones de su tema. Aparten esas 40 y no las usen para entrenar.
3. Reentrenen con `ORIGEN = "ambas"` y midan otra vez en las mismas 40.
4. Pasen las 40 por BERT.
5. Cambien `TITULO`, `DESCRIPCION`, `EJEMPLO` y el texto final de `app.py`.
6. Desplieguen.

## Qué presentar

- [ ] Enlace de la app y del repositorio
- [ ] Tabla: red de hoteles, red reentrenada y BERT sobre las mismas 40
- [ ] Cinco frases donde falla y su explicación
- [ ] ¿Cuál modelo usarían en un negocio real y por qué?

## Para pensar

1. ¿Qué pasaría si una empresa borrara automáticamente las opiniones "negativas"?
2. ¿A qué formas de hablar perjudica una red entrenada con reseñas escritas por otras personas?
3. ¿Cómo tratarías una opinión que no es ni positiva ni negativa?
