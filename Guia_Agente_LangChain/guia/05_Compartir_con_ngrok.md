# Capítulo 5 · Compartir tu chatbot con ngrok

**Tiempo estimado:** 15 minutos.
**Qué vas a lograr:** que otra persona (o tu celular, con datos móviles) abra tu chatbot por internet.

---

## 5.1 · La idea

Hasta ahora tu chatbot solo se ve desde **tu** computador (`localhost`). **ngrok** abre un "túnel": te da una dirección pública que apunta a tu computador.

```
 Celular / otra persona ──► https://xxxx.ngrok-free.app ──► túnel ngrok ──► localhost:8000 (tu API)
```

⚠️ **ngrok sirve para probar, no para producción:**

- La dirección **cambia** cada vez que reinicias ngrok.
- Si apagas tu computador o cierras ngrok, deja de funcionar.
- 💸 **Mientras está abierto, tu chatbot es público y sin clave: cada mensaje que escriban gasta TU saldo de OpenAI.** Por eso:
  - comparte el enlace **solo con compañeros de confianza**,
  - ciérralo apenas termines,
  - confirma que pusiste un **límite mensual** en OpenAI (Capítulo 0, sección 0.4),
  - recuerda que el proyecto corta cada conversación a los 30 mensajes y cada día a los 200.

---

## 5.2 · Instalar ngrok y conectar tu cuenta (solo la primera vez)

1. Entra a <https://ngrok.com> e **inicia sesión**.
2. En el panel, busca **Getting Started → Setup & Installation**. Elige **Windows** y sigue las instrucciones que muestra.
3. **Cierra y vuelve a abrir** la terminal de VS Code. Comprueba:

```powershell
ngrok version
```

✅ **Deberías ver:** `ngrok version 3.x.x`.

4. En esa misma página, ngrok te muestra un comando con **tu token personal**. Cópialo y ejecútalo (con **tu** token):

```powershell
ngrok config add-authtoken TU_TOKEN_AQUI
```

✅ **Deberías ver:** `Authtoken saved to configuration file...`

> 🔒 **El token de ngrok también es secreto**, como tu clave de OpenAI. No lo compartas con nadie.

---

## 5.3 · Abrir el túnel

Necesitas **dos terminales**: una con la API encendida y otra con ngrok.

**Terminal 1 (la API).** Debe seguir encendida del capítulo anterior. Si no:

```powershell
cd backend
uvicorn app.main:app --port 8000
```

**Terminal 2 (ngrok).** Abre una terminal nueva con el botón **`+`** de VS Code y ejecuta:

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

1. Copia la dirección `https://....ngrok-free.app` de la línea **Forwarding** y ábrela en el navegador. La primera vez ngrok muestra un aviso: presiona **Visit Site**.
2. ✅ Debe aparecer **tu chat**. Escribe un mensaje y comprueba que responde.
3. 📱 **Pásalo a tu celular** (ideal con datos móviles, no con el WiFi de tu casa) o a un compañero y pídele que converse con el bot.

📸 **Evidencia sugerida:** captura del chat funcionando con la URL de ngrok visible.

---

## 5.5 · Cerrar (importante)

Cuando termines, en la terminal de ngrok presiona `Ctrl` + `C`. Así tu chatbot deja de ser público.

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `ngrok no se reconoce como un comando` | Cierra y reabre la terminal tras instalar. |
| `ERR_NGROK_4018` / "authentication failed" | Falta el token: repite el paso 4 de la sección 5.2. |
| La URL abre pero dice **"Bad Gateway"** / `ERR_NGROK_8012` | La API no está encendida en la Terminal 1. |
| Funciona en tu PC pero no desde el celular | Verifica que copiaste la URL **https** completa. |

---

## ✔️ Fin del Capítulo 5

🎓 **¡Lo lograste!** Recorriste el camino completo de una aplicación con IA generativa:

```
 Clave OpenAI → Agente LangChain (prompt + memoria) → API (FastAPI) → Chat web (frontend)
      → Pruebas en local → ngrok (otro dispositivo)
```

**Siguientes pasos** (para llevar el chatbot más lejos):

1. **Herramientas:** dale a `tools=[]` funciones de Python (consultar el clima, una base de datos, tus propios documentos) y tu chatbot pasará a ser un **agente** de verdad.
2. **Streaming:** que la respuesta aparezca palabra por palabra, como ChatGPT.
3. **Memoria permanente:** guardar las conversaciones en una base de datos en lugar de la RAM (hoy se borran al apagar la API).
4. **RAG:** que responda usando tus propios PDF o documentos.
5. **Seguridad:** una clave de acceso para usar la página.

👉 Si te atascas, revisa el [Capítulo 6 · Problemas frecuentes](06_Problemas_frecuentes.md).
