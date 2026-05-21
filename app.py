import streamlit as st
from newsapi import NewsApiClient
from transformers import pipeline
import requests
from bs4 import BeautifulSoup

N_API_KEY = "0729573b9d3a4f07bf7ac0bf69ee0ac3"

newsapi = NewsApiClient(api_key=N_API_KEY)

@st.cache_resource
def cargar_ia():
    return pipeline("zero-shot-classification", model="Recognai/bert-base-spanish-wwm-cased-xnli")

modelo_nlp = cargar_ia()

# Función auxiliar para extraer contenido de una URL
def extraer_contenido_url(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        respuesta = requests.get(url, headers=headers, timeout=10)
        respuesta.raise_for_status()
        
        soup = BeautifulSoup(respuesta.text, "html.parser")
        
        titulo = soup.find("h1")
        titulo_texto = titulo.get_text().strip() if titulo else (soup.title.string.strip() if soup.title else "Noticia sin título")
        
        parrafos = soup.find_all("p")
        texto_cuerpo = " ".join([p.get_text().strip() for p in parrafos if len(p.get_text().strip()) > 30])
        
        return titulo_texto, texto_cuerpo[:1200]
    except Exception as e:
        return None, str(e)

# DISEÑO DE LA INTERFAZ DE USUARIO (Streamlit)
st.set_page_config(page_title="Proyecto IA - Detector Fake News", layout="wide")

st.title(" Buscador y Analizador de Noticias con IA")
st.subheader("Proyecto Final - NLP y Big Data")
st.markdown("---")

etiquetas_veracidad = ["noticia verdadera y objetiva", "noticia falsa o engañosa"]
etiquetas_clickbait = ["titular legítimo e informativo", "titular exagerado o clickbait"]

# Creamos dos pestañas en la aplicación principal
pestaña_buscador, pestaña_url = st.tabs([" Buscar por Tema (API)", " Analizar una URL directa"])

# PESTAÑA 1: BUSCADOR DE NOTICIAS POR PALABRA CLAVE
with pestaña_buscador:
    st.markdown("### Buscar noticias en la red")

    col_filtro1, col_filtro2 = st.columns([2, 1])
    with col_filtro1:
        tema_buscado = st.text_input("¿Qué tema quieres investigar?", value="Pedro Sanchez", key="txt_tema")
    with col_filtro2:
        cantidad_noticias = st.slider("¿Cuántas noticias analizar?", min_value=1, max_value=15, value=5, key="sld_noticias")
        
    boton_buscar = st.button("Buscar y Analizar Noticias", type="primary")

    if boton_buscar:
        st.info(f"Buscando noticias sobre '{tema_buscado}' en tiempo real desde la API...")
        resultado_api = newsapi.get_everything(q=tema_buscado, language="es", page_size=cantidad_noticias)
        lista_noticias = resultado_api.get("articles", [])
        
        if len(lista_noticias) == 0:
            st.warning("No se han encontrado noticias para esa palabra clave.")
        else:
            for i, noticia in enumerate(lista_noticias):
                st.write(f"### Noticia {i+1}: {noticia['title']}")
                st.write(f"**Medio de comunicación:** {noticia['source']['name']}")
                st.write(f"**Descripción:** {noticia['description']}")
                
                texto_completo = f"{noticia['title']}. {noticia['description']}"
                
                with st.spinner("La IA está analizando la noticia..."):
                    pred_veracidad = modelo_nlp(texto_completo, candidate_labels=etiquetas_veracidad)
                    pred_clickbait = modelo_nlp(texto_completo, candidate_labels=etiquetas_clickbait)
                
                col_res1, col_res2 = st.columns(2)
                
                with col_res1:
                    st.markdown("**1. Verificación de Contenido**")
                    label_v = pred_veracidad['labels'][0]
                    score_v = pred_veracidad['scores'][0] * 100
                    if "verdadera" in label_v:
                        st.success(f" Noticia Real ({score_v:.2f}% de confianza)")
                    else:
                        st.error(f" Posible Fake News ({score_v:.2f}% de confianza)")
                        
                with col_res2:
                    st.markdown("**2. Intención del Titular**")
                    label_c = pred_clickbait['labels'][0]
                    score_c = pred_clickbait['scores'][0] * 100
                    if "legítimo" in label_c:
                        st.info(f" Informativo ({score_c:.2f}% de confianza)")
                    else:
                        st.warning(f"Clickbait / Sensacionalista ({score_c:.2f}% de confianza)")
                
                st.markdown("---")

# PESTAÑA 2: LECTOR Y ANALIZADOR DE URL
with pestaña_url:
    st.markdown("### Analizar una noticia mediante su enlace")
    st.write("Copia la URL de cualquier periódico digital para extraer su contenido e inspeccionarlo con la IA.")
    
    url_usuario = st.text_input("Introduce la URL de la noticia:", placeholder="https://elpais.com/... o cualquier otro medio")
    boton_analizar_url = st.button("Extraer y Analizar URL", type="primary")
    
    if boton_analizar_url:
        if not url_usuario:
            st.warning("Por favor, introduce una dirección URL válida.")
        else:
            st.info("Extrayendo el contenido de la página web mediante Scraping...")
            titulo, cuerpo = extraer_contenido_url(url_usuario)
            
            if titulo is None:
                st.error(f"No se ha podido acceder a la web. Error: {cuerpo}")
                st.info("Nota: Algunos medios de comunicación bloquean el acceso automatizado a sus artículos.")
            else:
                st.markdown(f"##  {titulo}")
                
                with st.expander("Ver texto extraído de la página web"):
                    st.write(cuerpo if cuerpo else "*No se ha podido extraer texto del cuerpo, el análisis se basará en el título.*")
                
                texto_analisis = f"{titulo}. {cuerpo}"
                
                with st.spinner("La IA está evaluando los dos apartados..."):
                    pred_veracidad_url = modelo_nlp(texto_analisis, candidate_labels=etiquetas_veracidad)
                    pred_clickbait_url = modelo_nlp(texto_analisis, candidate_labels=etiquetas_clickbait)
                
                st.markdown("### Resultado del análisis predictivo de la URL:")
                
                col_url1, col_url2 = st.columns(2)
                
                with col_url1:
                    st.markdown("**Apartado A: Veracidad del Texto**")
                    label_uv = pred_veracidad_url['labels'][0]
                    score_uv = pred_veracidad_url['scores'][0] * 100
                    if "verdadera" in label_uv:
                        st.success(f" Fiabilidad alta: {score_uv:.2f}% - Probabilidad de ser real.")
                    else:
                        st.error(f" Alerta de fraude: {score_uv:.2f}% - Probabilidad de ser engañosa.")
                        
                with col_url2:
                    st.markdown("**Apartado B: Estilo de Redacción**")
                    label_uc = pred_clickbait_url['labels'][0]
                    score_uc = pred_clickbait_url['scores'][0] * 100
                    if "legítimo" in label_uc:
                        st.info(f" Estilo formal: {score_uc:.2f}% - Es un titular limpio.")
                    else:
                        st.warning(f" Estilo anzuelo: {score_uc:.2f}% - Es un titular Clickbait.")