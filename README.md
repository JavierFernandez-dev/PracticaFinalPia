# 📰 Detector de Fake News e Intención de Titulares con IA

Este proyecto es una aplicación web interactiva desarrollada con **Streamlit** que utiliza modelos avanzados de Procesamiento de Lenguaje Natural (NLP) para analizar flujos de noticias y URLs directas. Su objetivo principal es identificar la veracidad del contenido (posibles noticias falsas) y evaluar el estilo de redacción (detección de clickbait y sensacionalismo).

El sistema utiliza técnicas de clasificación *Zero-Shot* en español, permitiendo evaluar textos en tiempo real sin necesidad de un entrenamiento previo con conjuntos de datos estáticos.

##Configuracion de env
# 1. Desbloquear la ejecución de scripts en la terminal actual
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force

# 2. Crear el entorno virtual aislado
python -m venv env

# 3. Activar el entorno virtual
.\env\Scripts\Activate.ps1

# 4. Instalar las dependencias de Inteligencia Artificial
Ejecutar el comando: pip install -r requirements.txt

# 5. Lanzar la aplicación web
.\env\Scripts\python.exe -m streamlit run app.py

## 🚀 Características Principales

1. **Buscador Temático Global (API):** Conexión directa con `NewsAPI` para buscar y descargar artículos de prensa sobre cualquier palabra clave o tema de actualidad en español.
2. **Web Scraping Integrado:** Extracción automatizada del título y cuerpo de texto de artículos mediante enlaces directos utilizando `BeautifulSoup4`.
3. **Clasificación NLP Avanzada:** Inferencia en español mediante el transformador `Recognai/bert-base-spanish-wwm-cased-xnli`.
4. **Análisis Multidimensional:** Cada texto recibe una doble evaluación simultánea:
   - **Veracidad:** Clasificación entre contenido objetivo/real o fraudulento/engañoso.
   - **Intención:** Evaluación del nivel de sensacionalismo (Clickbait vs. Titular legítimo).
5. **Interfaz de Usuario Fluida:** Diseño web intuitivo y responsive estructurado en pestañas de trabajo independientes.

---

## 🛠️ Requisitos del Sistema

- **Python:** Versión 3.8 o superior.
- **Espacio en Disco:** ~500 MB libres para la descarga automática del modelo transformador de Hugging Face durante la primera ejecución.
- **Conectividad:** Conexión a Internet activa para realizar peticiones de scraping, consultas a la API de noticias y descarga de tensores.

---

## 📦 Instalación y Configuración

1. **Clonar o descargar el repositorio:**
   Asegúrate de tener el archivo `app.py` en tu directorio local de trabajo.

2. **Configurar la API Key:**
   El archivo `app.py` viene preconfigurado con una clave de acceso funcional para `NewsAPI`. Si deseas sustituirla por tu clave personal, edita la variable global en el script:
   ```python
   N_API_KEY = "TU_API_KEY_AQUÍ"
   ```

---

## 💻 Ejecución de la Aplicación

Para iniciar el servidor local de la aplicación, abre tu terminal, sitúate en la carpeta del proyecto y ejecuta:

```bash
.\env\Scripts\python.exe -m streamlit run app.py
```

### Notas de Ejecución en Windows (PowerShell):
Si Windows bloquea la ejecución directa de scripts o no localiza el comando global, puedes forzar el arranque a través del módulo ejecutable de Python:

```powershell
.\env\Scripts\python.exe -m streamlit run app.py
```

*Nota: Durante el primer análisis, la aplicación tardará unos minutos mientras descarga los pesos del modelo BERT en español (`Recognai/bert-base-spanish-wwm-cased-xnli`). Las ejecuciones posteriores serán casi instantáneas gracias al almacenamiento en la caché local (`@st.cache_resource`).*

---

## 👥 Estructura del Proyecto

```text
├── app.py              # Script principal con la lógica de Streamlit, Scraping e Inferencia.
└── README.md           # Archivo de presentación e instrucciones técnicas de despliegue.
```

---

## 📄 Licencia y Créditos
Proyecto desarrollado como propuesta práctica de NLP y Big Data, utilizando modelos abiertos provistos por la comunidad de Hugging Face y la suite de interfaces ágiles de Streamlit.
