# Capítulo 4 · Frontend y prueba en local

**Tiempo estimado:** 25 minutos.
**Qué vas a lograr:** una página de chat, con burbujas de mensajes, conectada a tu API.

---

## 4.1 · La idea

El **frontend** es la parte que ve el usuario. Será **un solo archivo** `index.html` (HTML + CSS + un poco de JavaScript), sin instalar nada más. Lo hace así:

1. El usuario escribe y presiona **Enviar**.
2. El JavaScript envía `POST /chat` a tu API con el mensaje y el `sesion_id`.
3. La API responde y el JavaScript muestra la respuesta como una burbuja.

Para que la API lo pueda mostrar, ya dejamos `app.mount("/", StaticFiles(...))` en `main.py`: la misma API sirve la página. **No hay dos servidores**: un solo programa, una sola dirección.

---

## 4.2 · Crear `index.html`

1. Clic derecho sobre la carpeta `frontend` → **Nuevo archivo** → `index.html`.
2. Pega **todo** esto y guarda:

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Chatbot del curso · CERTUS</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; font-family: system-ui, Arial, sans-serif; background: #eef2f7; color: #1e293b;
           height: 100vh; display: flex; justify-content: center; }
    .app { width: 100%; max-width: 720px; display: flex; flex-direction: column; background: #fff; }
    header { background: #1e3a8a; color: #fff; padding: 14px 18px; display: flex;
             align-items: center; justify-content: space-between; }
    header h1 { font-size: 1.05rem; margin: 0; }
    header small { opacity: .8; display: block; font-weight: normal; }
    header button { background: #fff2; color: #fff; border: 1px solid #fff5; border-radius: 8px;
                    padding: 6px 10px; cursor: pointer; }
    #chat { flex: 1; overflow-y: auto; padding: 16px; display: flex; flex-direction: column; gap: 10px; }
    .burbuja { max-width: 80%; padding: 10px 14px; border-radius: 14px; line-height: 1.45;
               white-space: pre-wrap; word-wrap: break-word; }
    .usuario { align-self: flex-end; background: #1e3a8a; color: #fff; border-bottom-right-radius: 4px; }
    .bot { align-self: flex-start; background: #e8edf5; border-bottom-left-radius: 4px; }
    .error { align-self: center; background: #fee2e2; color: #991b1b; font-size: .9rem; }
    .pensando { color: #64748b; font-style: italic; }
    form { display: flex; gap: 8px; padding: 12px; border-top: 1px solid #e2e8f0; }
    input { flex: 1; padding: 12px; border: 1px solid #cbd5e1; border-radius: 10px; font-size: 1rem; }
    form button { padding: 0 18px; border: 0; border-radius: 10px; background: #1e3a8a; color: #fff;
                  font-size: 1rem; cursor: pointer; }
    form button:disabled { opacity: .5; cursor: wait; }
  </style>
</head>
<body>
  <div class="app">
    <header>
      <h1>Asistente del curso <small>Diseño de Soluciones de IA · CERTUS</small></h1>
      <button id="nueva" type="button">Nueva conversación</button>
    </header>
    <div id="chat"></div>
    <form id="formulario">
      <input id="mensaje" autocomplete="off" maxlength="1000" placeholder="Escribe tu pregunta..." autofocus>
      <button id="enviar">Enviar</button>
    </form>
  </div>

  <script>
    const chat = document.getElementById("chat");
    const formulario = document.getElementById("formulario");
    const campo = document.getElementById("mensaje");
    const boton = document.getElementById("enviar");

    // El sesion_id es el "numero de conversacion". Lo guardamos para no perderlo al recargar.
    let sesionId = localStorage.getItem("sesion_id");

    function agregar(texto, clase) {
      const div = document.createElement("div");
      div.className = "burbuja " + clase;
      div.textContent = texto;          // textContent (no innerHTML): evita inyectar HTML
      chat.appendChild(div);
      chat.scrollTop = chat.scrollHeight;
      return div;
    }

    function saludo() {
      agregar("¡Hola! Soy el asistente del curso. Pregúntame sobre IA, tokens, embeddings o LLM.", "bot");
    }

    formulario.addEventListener("submit", async (evento) => {
      evento.preventDefault();              // evita que la pagina se recargue
      const texto = campo.value.trim();
      if (!texto) return;

      agregar(texto, "usuario");
      campo.value = "";
      boton.disabled = true;
      const espera = agregar("Escribiendo...", "bot pensando");

      try {
        const r = await fetch("/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ mensaje: texto, sesion_id: sesionId }),
        });
        const datos = await r.json();
        espera.remove();
        if (!r.ok) {
          agregar(typeof datos.detail === "string" ? datos.detail : "Revisa tu mensaje e intenta de nuevo.", "error");
        } else {
          sesionId = datos.sesion_id;
          localStorage.setItem("sesion_id", sesionId);
          agregar(datos.respuesta, "bot");
        }
      } catch (e) {
        espera.remove();
        agregar("No pude conectar con el servidor.", "error");
      }
      boton.disabled = false;
      campo.focus();
    });

    document.getElementById("nueva").addEventListener("click", () => {
      localStorage.removeItem("sesion_id");   // sin sesion_id, la API crea una conversacion nueva
      sesionId = null;
      chat.innerHTML = "";
      saludo();
    });

    saludo();
  </script>
</body>
</html>
```

### Lo importante del JavaScript

| Parte | Qué hace |
|---|---|
| `fetch("/chat", {method: "POST", ...})` | Envía el mensaje a **tu** API. La ruta es relativa (`/chat`) porque la página y la API viven en la misma dirección. |
| `body: JSON.stringify({mensaje, sesion_id})` | Arma el JSON exactamente como lo espera la clase `Pregunta` del backend. |
| `localStorage` | La "mochila" del navegador: guarda el `sesion_id` para que, aunque recargues, la conversación siga. |
| `div.textContent = texto` | Muestra el texto **como texto**, nunca como HTML. Si usaras `innerHTML`, alguien podría colar código en la página. |
| `if (!r.ok)` | Si la API responde un error (422, 429, 502...), se muestra el mensaje en una burbuja roja. |
| Botón **Nueva conversación** | Borra el `sesion_id`: la API crea otra conversación sin recuerdos. |

---

## 4.3 · Probarlo en local

Con la API encendida (si la apagaste: `cd backend` y `uvicorn app.main:app --reload`), abre:

### 👉 <http://localhost:8000/>

Haz esta secuencia:

1. Escribe: *"Hola, soy [tu nombre]. ¿Qué es un embedding?"* → **Enviar**. ✅ Aparece "Escribiendo..." y luego la respuesta.
2. Escribe: *"¿Cómo me llamo?"* → debe responder tu nombre (**memoria**).
3. Presiona **Nueva conversación** y pregunta *"¿Cómo me llamo?"* → ahora **no debe saberlo**.
4. **Recarga la página** (`F5`) en medio de una charla y vuelve a preguntar → **recuerda**, porque el `sesion_id` quedó guardado.
5. Pregúntale algo que no sea del curso (*"¿Quién ganó el último mundial?"*) → debe responder breve y volver al tema, como indican sus instrucciones.

📸 **Evidencia sugerida:** captura de la página con una conversación de 3 mensajes.

---

⚠️ **Si algo falla:**

| Síntoma | Qué hacer |
|---|---|
| `Not Found` al abrir `/` | `frontend/index.html` no existe o está en otra carpeta. Debe estar en `chatbot-agente\frontend\`. Reinicia `uvicorn`. |
| La página abre pero al enviar sale **"No pude conectar con el servidor."** | La API se apagó. Mira la terminal de `uvicorn`. |
| Sale una burbuja roja con **"El servidor no tiene configurada la clave..."** | Falta `OPENAI_API_KEY` en `backend\.env`. Corrígelo y reinicia `uvicorn`. |
| Sale **"No pude consultar al modelo..."** | Mira la terminal de `uvicorn`: ahí dice el motivo real (clave, saldo, modelo). |
| Cambié `index.html` y no veo el cambio | Recarga forzada con `Ctrl` + `F5`. |

---

## ✔️ Fin del Capítulo 4

Tienes un chatbot completo **en tu computador**. Ahora, a probarlo desde otro dispositivo.

👉 **Siguiente:** [Capítulo 5 · Compartir con ngrok](05_Compartir_con_ngrok.md)
