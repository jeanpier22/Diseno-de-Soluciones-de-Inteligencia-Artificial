# Capítulo 5 · Compartir tu clasificador con ngrok

**Tiempo estimado:** 15 minutos.
**Qué vas a lograr:** que tu celular (con datos móviles) o un compañero abra tu clasificador por internet y dibuje números.

---

## 5.1 · La idea

Hasta ahora tu app solo se ve desde **tu** computador (`localhost`). **ngrok** abre un "túnel": te da una dirección pública que apunta a tu computador.

```
 Celular / compañero ──► https://xxxx.ngrok-free.app ──► túnel ngrok ──► localhost:8000 (tu API + red)
```

⚠️ **ngrok sirve para probar, no para producción:**

- La dirección **cambia** cada vez que reinicias ngrok.
- Si apagas tu computador o cierras ngrok, deja de funcionar.
- Mientras está abierto, tu app es **pública**: comparte el enlace solo con gente de confianza y ciérralo al terminar.
- 💚 **No gastas dinero:** la red corre en *tu* computador (no hay clave ni saldo de ningún servicio). Lo que sí se usa es la CPU de tu PC, que trabaja un poco por cada dibujo.

---

## 5.2 · Instalar ngrok y conectar tu cuenta (solo la primera vez)

1. Entra a <https://ngrok.com> e **inicia sesión**.
2. En el panel, busca **Getting Started → Setup & Installation**, elige **Windows** y sigue las instrucciones.
3. **Cierra y abre** la terminal de VS Code y comprueba:

```powershell
ngrok version
```

✅ **Deberías ver:** `ngrok version 3.x.x`.

4. ngrok te muestra un comando con **tu token personal**. Ejecútalo con **tu** token:

```powershell
ngrok config add-authtoken TU_TOKEN_AQUI
```

✅ **Deberías ver:** `Authtoken saved to configuration file...`

> 🔒 **El token de ngrok es secreto.** No lo compartas con nadie.

---

## 5.3 · Abrir el túnel

Necesitas **dos terminales**: una con la API y otra con ngrok.

**Terminal 1 (la API).** Sigue encendida del capítulo anterior. Si no:

```powershell
cd backend
uvicorn app.main:app --port 8000
```

**Terminal 2 (ngrok).** Abre una terminal nueva con el botón **`+`** de VS Code:

```powershell
ngrok http 8000
```

✅ **Deberías ver:**

```
Session Status     online
Forwarding         https://a1b2-c3d4.ngrok-free.app -> http://localhost:8000
```

---

## 5.4 · Probarlo

1. Copia la dirección `https://....ngrok-free.app` de **Forwarding** y ábrela en el navegador. La primera vez ngrok muestra un aviso: presiona **Visit Site**.
2. ✅ Debe aparecer **tu lienzo**. Dibuja un número y comprueba que responde.
3. 📱 **Pásalo a tu celular** (con datos móviles, no con tu WiFi) y dibuja con el dedo. Pídele a un compañero que lo pruebe también.

📸 **Evidencia sugerida:** captura del celular con la URL de ngrok visible y una predicción.

---

## 5.5 · Cerrar (importante)

Cuando termines, en la terminal de ngrok presiona `Ctrl` + `C`: tu app deja de ser pública.

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `ngrok no se reconoce como un comando` | Cierra y reabre la terminal tras instalar. |
| `ERR_NGROK_4018` / "authentication failed" | Falta el token: repite el paso 4 de la sección 5.2. |
| La URL abre pero dice **"Bad Gateway"** / `ERR_NGROK_8012` | La API no está encendida en la Terminal 1. |
| Se ve la página pero al dibujar dice *"No pude conectar con la API"* | Usa la URL **https** completa de ngrok y recarga la página. |

---

## ✔️ Fin del Capítulo 5

🎓 **¡Lo lograste!** Recorriste el camino completo de un modelo de IA:

```
 Datos (MNIST) → Entrenar la CNN (Colab) → Modelo guardado (.keras)
     → API (FastAPI) + preprocesamiento → Página con lienzo → ngrok (otro dispositivo)
```

**Siguientes pasos** (para llevarlo más lejos):

1. **Otro dataset:** cambia MNIST por **Fashion-MNIST** (`keras.datasets.fashion_mnist`: prendas de ropa) y adapta los nombres de las clases. La arquitectura sirve igual.
2. **Tus propias imágenes:** entrena con fotos tuyas (por ejemplo, 2 o 3 objetos de tu escritorio) usando *transfer learning* con un modelo preentrenado como MobileNetV2.
3. **"No estoy seguro":** que la página avise cuando la confianza sea baja.
4. **Contenedores:** empaquetar la API con Docker para llevarla a un servidor real (ver la guía de despliegue del curso).

👉 Si te atascas, revisa el [Capítulo 6 · Problemas frecuentes](06_Problemas_frecuentes.md).
