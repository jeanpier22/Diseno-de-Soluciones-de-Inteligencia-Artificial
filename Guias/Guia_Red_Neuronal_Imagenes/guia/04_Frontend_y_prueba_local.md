# Capítulo 4 · Frontend y prueba en local

**Tiempo estimado:** 25 minutos.
**Qué vas a lograr:** una página con un **lienzo donde dibujas** un número y ves, al soltar el dedo, qué dígito reconoce la red y con cuánta seguridad.

---

## 4.1 · La idea

El **frontend** es la parte que ve y toca el usuario. Será **un solo archivo** (`index.html`) con HTML (la estructura), CSS (el estilo) y JavaScript (la lógica). No hay que instalar nada.

```
 dibujas en el lienzo ─► al soltar, se convierte en PNG ─► POST /predecir ─► el dígito y 10 barras
```

Detalles importantes del código:

- El lienzo tiene **fondo negro y trazo blanco**, igual que MNIST (así la imagen llega ya en el formato natural de la red).
- Usa **Pointer Events**: una sola forma de programar que sirve para **mouse y dedo** en el celular.
- La dirección de la API es `window.location.origin`: la misma que sirve la página. Por eso funciona igual en `localhost` que con **ngrok**, sin cambiar nada.
- También permite **subir una foto** de un dígito.

---

## 4.2 · Crear `index.html`

1. Clic derecho sobre la carpeta **`frontend`** → **Nuevo archivo** → `index.html`.
2. Pega **todo** este código y guarda:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>¿Qué dígito dibujaste?</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #0f172a;
           color: #e2e8f0; font-family: system-ui, sans-serif; padding: 16px; }
    main { width: 100%; max-width: 420px; background: #1e293b; border-radius: 20px; padding: 24px;
           box-shadow: 0 10px 40px #0006; }
    h1 { margin: 0 0 4px; font-size: 1.4rem; }
    p.sub { margin: 0 0 16px; color: #94a3b8; font-size: .9rem; }
    canvas { width: 100%; aspect-ratio: 1; background: #000; border-radius: 12px; touch-action: none;
             cursor: crosshair; display: block; }
    .botones { display: flex; gap: 8px; margin: 12px 0; }
    button, label.boton { flex: 1; padding: 10px; border: 0; border-radius: 10px; font-size: .95rem;
             font-weight: 600; cursor: pointer; text-align: center; background: #334155; color: #e2e8f0; }
    button.principal { background: #3b82f6; color: white; }
    button:hover, label.boton:hover { filter: brightness(1.15); }
    #resultado { text-align: center; margin: 8px 0 12px; min-height: 92px; }
    #digito { font-size: 4rem; font-weight: 800; line-height: 1; color: #60a5fa; }
    #confianza { color: #94a3b8; font-size: .9rem; }
    #error { color: #fca5a5; }
    .barra { display: grid; grid-template-columns: 14px 1fr 44px; gap: 8px; align-items: center;
             font-size: .8rem; margin: 3px 0; }
    .pista { height: 8px; background: #0f172a; border-radius: 4px; overflow: hidden; }
    .relleno { height: 100%; width: 0; background: #475569; transition: width .25s; }
    .relleno.mayor { background: #3b82f6; }
    .num { text-align: right; color: #94a3b8; }
  </style>
</head>
<body>
<main>
  <h1>¿Qué dígito dibujaste?</h1>
  <p class="sub">Dibuja un número del 0 al 9 con el dedo o el mouse.</p>

  <canvas id="lienzo" width="280" height="280"></canvas>

  <div class="botones">
    <button id="borrar">Borrar</button>
    <label class="boton">Subir foto<input id="archivo" type="file" accept="image/*" hidden></label>
    <button id="predecir" class="principal">Predecir</button>
  </div>

  <div id="resultado"><div id="digito">?</div><div id="confianza">Aún no he visto nada</div></div>
  <div id="barras"></div>
</main>

<script>
  // Misma direccion que sirve esta pagina: funciona en localhost y tambien con ngrok.
  const API = window.location.origin;
  const lienzo = document.getElementById("lienzo");
  const ctx = lienzo.getContext("2d");

  function limpiar() {
    ctx.fillStyle = "#000";            // fondo negro
    ctx.fillRect(0, 0, 280, 280);
    ctx.strokeStyle = "#fff";          // trazo blanco, como MNIST
    ctx.lineWidth = 20;
    ctx.lineCap = ctx.lineJoin = "round";
  }
  limpiar();

  // ---- Dibujar (mouse y dedo con la misma API: Pointer Events) ----
  let dibujando = false;
  function punto(e) {
    const r = lienzo.getBoundingClientRect();
    return [(e.clientX - r.left) * 280 / r.width, (e.clientY - r.top) * 280 / r.height];
  }
  lienzo.addEventListener("pointerdown", (e) => {
    dibujando = true;
    lienzo.setPointerCapture(e.pointerId);
    const [x, y] = punto(e);
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 0.1, y); ctx.stroke();
  });
  lienzo.addEventListener("pointermove", (e) => {
    if (!dibujando) return;
    const [x, y] = punto(e);
    ctx.lineTo(x, y); ctx.stroke();
  });
  lienzo.addEventListener("pointerup", () => { dibujando = false; predecir(); });

  // ---- Barras de probabilidad ----
  const barras = document.getElementById("barras");
  for (let i = 0; i < 10; i++) {
    barras.insertAdjacentHTML("beforeend",
      `<div class="barra"><span>${i}</span><div class="pista"><div class="relleno" id="b${i}"></div></div><span class="num" id="n${i}">0%</span></div>`);
  }

  function mostrar(r) {
    document.getElementById("digito").textContent = r.digito;
    document.getElementById("confianza").textContent = `Estoy ${Math.round(r.confianza * 100)} % seguro`;
    r.probabilidades.forEach((p, i) => {
      const b = document.getElementById("b" + i);
      b.style.width = (p * 100) + "%";
      b.classList.toggle("mayor", i === r.digito);
      document.getElementById("n" + i).textContent = Math.round(p * 100) + "%";
    });
  }

  function mostrarError(texto) {
    document.getElementById("digito").textContent = "?";
    document.getElementById("confianza").innerHTML = `<span id="error">${texto}</span>`;
  }

  async function enviar(blob) {
    const datos = new FormData();
    datos.append("imagen", blob, "digito.png");
    try {
      const resp = await fetch(API + "/predecir", { method: "POST", body: datos });
      const json = await resp.json();
      if (!resp.ok) return mostrarError(json.detail);
      mostrar(json);
    } catch {
      mostrarError("No pude conectar con la API. ¿Está encendida?");
    }
  }

  function predecir() { lienzo.toBlob(enviar, "image/png"); }

  document.getElementById("predecir").onclick = predecir;
  document.getElementById("borrar").onclick = () => {
    limpiar();
    document.getElementById("digito").textContent = "?";
    document.getElementById("confianza").textContent = "Aún no he visto nada";
    document.querySelectorAll(".relleno").forEach((b) => { b.style.width = 0; b.classList.remove("mayor"); });
    document.querySelectorAll(".num").forEach((n) => (n.textContent = "0%"));
  };
  document.getElementById("archivo").onchange = (e) => {
    if (e.target.files[0]) enviar(e.target.files[0]);
    e.target.value = "";
  };
</script>
</body>
</html>
```

---

## 4.3 · Probar todo junto

1. Con `(.venv)` activo y desde `backend`, enciende la API (si no lo está):

```powershell
uvicorn app.main:app --reload
```

2. Abre <http://localhost:8000> (la API sirve la página).
3. **Dibuja un 3** con el mouse. Al soltar debe aparecer el dígito grande y las barras.

✅ **Deberías ver:** el número, `Estoy 99 % seguro` y la barra del 3 casi llena.

### Pruebas que debes hacer

| Prueba | Qué esperar |
|---|---|
| Dibuja del **0 al 9**, uno por uno | La mayoría correctos. Anota los que falla. |
| Dibuja un dígito **muy pequeño** o **en una esquina** | Aun así acierta: el preprocesamiento lo recorta y centra. |
| Pulsa **Predecir** con el lienzo vacío | Mensaje rojo *"No se ve ningun trazo"*. |
| Dibuja una **letra** (una "A") | Responde un dígito igual (la red solo conoce 10 clases). Fíjate en que la **confianza baja**. |
| Con el dedo, desde el celular en la misma red WiFi | Funciona: usa Pointer Events. (Con ngrok lo harás fuera de tu casa en el capítulo 5.) |
| **Subir foto** de un dígito escrito en papel | Predice. Si falla, escribe más grueso y con buena luz. |

📸 **Evidencia sugerida:** captura de la página con un dígito dibujado y su predicción.

---

## 4.4 · Para pensar

- La red falla más con ciertos números (4/9, 3/5, 1/7). ¿Coincide con la matriz de confusión del Capítulo 1?
- Una buena app no debería afirmar un dígito si la confianza es baja. ¿Cómo mostrarías *"no estoy seguro"* cuando la confianza sea menor a 60 %? (Pista: `r.confianza` ya viene en la respuesta.)

---

## ✔️ Fin del Capítulo 4

- [ ] Abro <http://localhost:8000> y veo el lienzo
- [ ] Dibujo un dígito y obtengo la predicción con sus barras
- [ ] Probé con lienzo vacío y con una letra

👉 **Siguiente:** [Capítulo 5 · Compartir con ngrok](05_Compartir_con_ngrok.md)
