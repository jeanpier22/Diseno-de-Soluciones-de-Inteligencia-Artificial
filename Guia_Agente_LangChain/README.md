# Guía paso a paso: tu chatbot con LangChain, de cero a internet

**Curso:** Diseño de Soluciones de Inteligencia Artificial · CERTUS

Esta guía te lleva **desde cero** hasta tener un **chatbot con LangChain** funcionando en internet, con un **backend** (API con FastAPI y el agente) y un **frontend** (página de chat). Está pensada para que la sigas **tú solo**: cada comando está escrito, explicado y con lo que deberías ver.

> **Resultado final:** una dirección como `https://chatbot-agente-xxxx.onrender.com` donde cualquiera puede conversar con tu agente, que **recuerda** la conversación y habla con la personalidad que tú definas.

---

## Cómo usar esta guía

1. **Sigue los capítulos en orden.** Cada uno termina con una prueba; si no pasa, no avances.
2. **Copia y pega el código** de los recuadros. Respeta mayúsculas, espacios y comillas.
3. **Lee los "✅ Deberías ver"** para comparar con tu pantalla, y los "⚠️ Si algo falla" cuando te atasques.
4. Si te pierdes, compara tus archivos con la carpeta **`proyecto_final`**.

## Los capítulos

| # | Capítulo | Tiempo | Qué logras |
|---|---|---|---|
| 0 | [Antes de empezar](guia/00_Antes_de_empezar.md) | 30-40 min | Entender qué construirás, instalar todo y obtener tu clave de OpenAI |
| 1 | [Crear el proyecto](guia/01_Crear_el_proyecto.md) | 20 min | Carpetas, entorno virtual, librerías y `.env` seguro |
| 2 | [Tu primer agente](guia/02_Tu_primer_agente.md) | 30 min | Un agente de LangChain con instrucciones y memoria, en la terminal |
| 3 | [Crear la API](guia/03_Crear_la_API.md) | 30 min | Backend con FastAPI (`POST /chat`), probado en `/docs` |
| 4 | [Frontend y prueba en local](guia/04_Frontend_y_prueba_local.md) | 25 min | Página de chat conectada a la API |
| 5 | [Compartir con ngrok](guia/05_Compartir_con_ngrok.md) | 15 min | URL temporal para probar desde el celular |
| 6 | [Empaquetar con Docker](guia/06_Empaquetar_con_Docker.md) | 30 min | Imagen y contenedor `(healthy)`, con la clave por fuera |
| 7 | [Subir a GitHub](guia/07_Subir_a_GitHub.md) | 20 min | Tu código en internet, **sin tu clave** |
| 8 | [Desplegar en Render](guia/08_Desplegar_en_Render.md) | 30 min | **URL permanente** |
| 9 | [Problemas frecuentes](guia/09_Problemas_frecuentes.md) | consulta | Tabla de errores y soluciones |

**Tiempo total aproximado:** 3 a 4 horas, con calma.

## Qué necesitas

- Un computador con Windows, y los programas del Capítulo 0 (Python, VS Code, Git, Docker).
- Una **clave de API de OpenAI** con algo de saldo (con 5 USD sobra). El Capítulo 0 explica cómo obtenerla y cómo **limitar el gasto**.

## Qué hay en esta carpeta

```
Guia_Agente_LangChain/
├── README.md              ← estás aquí
├── guia/                  los capítulos, del 00 al 09
└── proyecto_final/        el proyecto completo (para comparar)
```

## El proyecto de un vistazo

```
chatbot-agente/
├── backend/
│   ├── app/
│   │   ├── agente.py          el agente: modelo + instrucciones + memoria (LangChain)
│   │   └── main.py            la API (FastAPI): POST /chat
│   ├── probar_agente.py       conversar con el agente en la terminal
│   ├── .env                   tu clave (secreta, NO se sube a GitHub)
│   └── requirements.txt
├── frontend/
│   └── index.html             la página de chat
├── Dockerfile                 la receta para empaquetar todo
├── .dockerignore
└── .gitignore
```

## Reglas de oro

1. 🔒 **Tu clave de OpenAI es secreta.** Vive solo en `.env` y en las variables de Render. Nunca en el código, nunca en GitHub.
2. 💸 **Cada mensaje cuesta.** Fija un límite mensual en OpenAI antes de publicar tu chatbot.
3. 🔁 **Activa el entorno** (`.venv\Scripts\activate`) en cada terminal nueva.
