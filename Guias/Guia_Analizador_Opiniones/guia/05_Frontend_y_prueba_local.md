# Capítulo 5 · El frontend y la prueba en local

El frontend es lo que ve el usuario. Envía el texto a la API con `fetch` y muestra la respuesta.

## `frontend/index.html`

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Analizador de opiniones</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #0f172a;
           color: #e2e8f0; font-family: system-ui, sans-serif; padding: 16px; }
    main { width: 100%; max-width: 480px; background: #1e293b; border-radius: 20px; padding: 24px;
           box-shadow: 0 10px 40px #0006; }
    h1 { margin: 0 0 4px; font-size: 1.4rem; }
    p.sub { margin: 0 0 16px; color: #94a3b8; font-size: .9rem; }
    textarea { width: 100%; min-height: 110px; padding: 12px; border: 1px solid #334155; border-radius: 12px;
           background: #0f172a; color: inherit; font: inherit; resize: vertical; }
    button { width: 100%; margin: 12px 0; padding: 12px; border: 0; border-radius: 10px; font-size: 1rem;
           font-weight: 600; cursor: pointer; background: #3b82f6; color: white; }
    button:disabled { opacity: .6; cursor: wait; }
    #resultado { text-align: center; font-size: 1.5rem; font-weight: 700; min-height: 36px; }
    .pista { height: 10px; background: #0f172a; border-radius: 5px; overflow: hidden; margin: 10px 0 4px; }
    #relleno { height: 100%; width: 0; background: #22c55e; transition: width .3s; }
    #detalle, #desconocidas { color: #94a3b8; font-size: .85rem; text-align: center; margin: 4px 0; }
  </style>
</head>
<body>
<main>
  <h1>💬 Analizador de opiniones</h1>
  <p class="sub">Escribe una opinión sobre un hotel o su comida.</p>

  <textarea id="texto" maxlength="2000" placeholder="La habitación estaba sucia y nadie nos ayudó"></textarea>
  <button id="boton">Analizar</button>

  <div id="resultado" aria-live="polite"></div>
  <div class="pista"><div id="relleno"></div></div>
  <p id="detalle">Aún no he leído nada</p>
  <p id="desconocidas"></p>
</main>

<script>
  // Misma direccion que sirve esta pagina: funciona en localhost, ngrok y Render.
  const API = window.location.origin;
  const $ = (id) => document.getElementById(id);
  const NOMBRES = { positiva: "😊 Positiva", negativa: "😞 Negativa", dudosa: "🤔 No estoy seguro" };

  function mostrar(titulo, positiva, detalle, desconocidas) {
    // textContent (y no innerHTML): lo que escribe el usuario nunca se ejecuta como codigo
    $("resultado").textContent = titulo;
    $("relleno").style.width = (positiva * 100) + "%";
    $("detalle").textContent = detalle;
    $("desconocidas").textContent = desconocidas.length ? "Palabras que la red no conoce: " + desconocidas.join(", ") : "";
  }

  async function analizar() {
    const texto = $("texto").value.trim();
    if (!texto) return mostrar("", 0, "Escribe una opinión primero.", []);
    $("boton").disabled = true;
    try {
      const resp = await fetch(API + "/analizar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texto }),
      });
      const r = await resp.json();
      if (!resp.ok) return mostrar("", 0, typeof r.detail === "string" ? r.detail : "Texto no válido.", []);
      mostrar(NOMBRES[r.etiqueta], r.positiva, `Probabilidad de que sea positiva: ${(r.positiva * 100).toFixed(1)} %`, r.desconocidas);
    } catch {
      mostrar("", 0, "No pude conectar con la API. ¿Está encendida?", []);
    } finally {
      $("boton").disabled = false;
    }
  }

  $("boton").onclick = analizar;
</script>
</body>
</html>
```

## Probar

```powershell
cd backend
uvicorn app.main:app --reload
```

Abre <http://localhost:8000>. Prueba:

1. Una opinión positiva y una negativa.
2. `No está nada mal`.
3. Jerga: mira las **palabras que la red no conoce**.
4. `pésimo` y `pesimo`: para la red son palabras distintas.

Detén el servidor con `Ctrl` + `C`.

👉 **Siguiente:** [Capítulo 6](06_Compartir_con_ngrok.md)
