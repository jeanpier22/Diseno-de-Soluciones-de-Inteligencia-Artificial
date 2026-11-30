# Capítulo 0 · Antes de empezar

**Tiempo estimado:** 20 minutos (leer, instalar y crear cuentas).

Esta guía te lleva **desde cero** hasta tener una **red neuronal que reconoce números dibujados**, entrenada por ti en **Google Colab** y publicada como una **API + página web** donde dibujas un dígito con el dedo y la red te dice cuál es. Está pensada para que la sigas **tú solo**: cada paso está escrito, explicado y con lo que deberías ver.

---

## 0.1 · ¿Qué vamos a construir?

```
   ENTRENAR (Google Colab, en la nube)                 DESPLEGAR (tu computador)
 ┌───────────────────────────────────────┐   ┌──────────────────────────────────────────────┐
 │ datos MNIST ─► red neuronal (CNN) ─►  │   │  página web  ─►  API (FastAPI)  ─►  la red   │
 │ aprende a leer dígitos ─► digitos_    │──►│  (dibujas)       preprocesa la      predice  │
 │ cnn.keras (el "cerebro" guardado)     │   │                  imagen             el dígito│
 └───────────────────────────────────────┘   └──────────────────────────────────────────────┘
        Capítulo 1                                    Capítulos 2 a 5
```

**La idea clave:** entrenar y usar un modelo son **dos momentos distintos**. Entrenar es lento y pesado (se hace una vez, en Colab). Usarlo es rápido (se hace miles de veces, en tu API). El puente entre ambos es **un archivo**: `digitos_cnn.keras`.

| Capítulo | Qué logras |
|---|---|
| 1 | **Entrenar** la red en Colab (con explicaciones celda por celda) y descargar el modelo |
| 2 | Crear el proyecto en tu computador y comprobar que el modelo carga |
| 3 | Una **API** (backend) que recibe una imagen y devuelve el dígito |
| 4 | Una **página con lienzo** (frontend) para dibujar y ver la respuesta |
| 5 | Compartirla con **ngrok** para probarla desde tu celular |
| 6 | Consulta: problemas frecuentes |

---

## 0.2 · ¿Qué es una red neuronal? (en 2 minutos)

Una **red neuronal** es una función con **miles de "perillas"** (los *parámetros*). Al principio las perillas están al azar y la red responde cualquier cosa. **Entrenar** es mostrarle ejemplos con su respuesta correcta y **ajustar un poquito las perillas** cada vez que se equivoca, millones de veces, hasta que acierta.

Para imágenes se usa una **red convolucional (CNN)**. En lugar de mirar los píxeles sueltos, desliza pequeños filtros por la imagen:

```
 imagen ─► filtros que detectan bordes ─► filtros que combinan bordes en curvas
        ─► decisión final: "esto parece un 7 con 97 % de seguridad"
```

Esa es la base de cómo los celulares reconocen caras o cómo un hospital revisa radiografías.

---

## 0.3 · Palabras que vas a escuchar (glosario rápido)

| Palabra | Qué significa, en simple |
|---|---|
| **Red neuronal / CNN** | Modelo de IA con capas de cálculo; la CNN es la especializada en imágenes. |
| **Parámetro** | Una "perilla" de la red. Entrenar = ajustarlas. |
| **Dataset (MNIST)** | El conjunto de ejemplos: 70 000 dígitos escritos a mano con su respuesta. |
| **Época** | Una pasada completa de la red por todos los ejemplos de entrenamiento. |
| **Precisión (accuracy)** | % de aciertos. |
| **Sobreajuste** | La red memoriza los ejemplos en vez de aprender y falla con datos nuevos. |
| **Softmax / probabilidades** | La salida final: 10 números (uno por dígito) que suman 100 %. |
| **Modelo guardado (`.keras`)** | El archivo con la arquitectura y los parámetros aprendidos. |
| **Inferencia** | *Usar* el modelo ya entrenado para predecir. |
| **API / Backend / Frontend** | La "ventanilla" que recibe pedidos / lo que corre en el servidor / lo que ve el usuario. |
| **Endpoint** | Una dirección concreta de la API. Ejemplo: `/predecir`. |
| **localhost** | "Mi propio computador". `http://localhost:8000` = el programa que corre aquí. |
| **Entorno virtual (.venv)** | Carpeta con las librerías de Python solo de este proyecto. |
| **ngrok** | Un "túnel": te da una dirección de internet que apunta a tu computador. |

---

## 0.4 · Instalar lo necesario

Instala **una sola vez** lo siguiente.

> **Cómo abrir una terminal en Windows:** presiona la tecla `Windows`, escribe **PowerShell** y presiona Enter.

### 1) Cuenta de Google
Para usar **Google Colab** (<https://colab.research.google.com>). Es gratis y no instalas nada: el entrenamiento ocurre en la nube.

### 2) Python 3.12

1. Descarga Python 3.12 de <https://www.python.org/downloads/>.
2. En el instalador marca **"Add python.exe to PATH"** antes de presionar *Install Now*.
3. Cierra y abre PowerShell y comprueba:

```powershell
python --version
```

✅ **Deberías ver:** `Python 3.12.x` (sirven 3.10 a 3.13).

⚠️ **Si dice** *"python no se reconoce como un comando"*: olvidaste marcar "Add to PATH". Desinstala, instala de nuevo y marca la casilla.

### 3) Visual Studio Code
Descárgalo de <https://code.visualstudio.com/>, instálalo y agrega la extensión **Python** (de Microsoft).

### 4) Cuenta de ngrok
Solo para el Capítulo 5: <https://ngrok.com>.

> 💡 **Buena noticia:** a diferencia de un chatbot con OpenAI, aquí **no necesitas clave de pago ni saldo**. El modelo corre en tu propio computador, así que compartirlo con ngrok **no te cuesta nada**.

---

## 0.5 · Lista de verificación

- [ ] Tengo cuenta de Google y puedo abrir <https://colab.research.google.com>
- [ ] `python --version` funciona
- [ ] VS Code instalado con la extensión Python
- [ ] Tengo cuenta de ngrok

👉 **Siguiente:** [Capítulo 1 · Entrenar la red en Colab](01_Entrenar_en_Colab.md)
