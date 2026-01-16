"""Rodando o Streamlit
        .\venv\Scripts\activate
        cd "Pasta_local"
        streamlit run nome_arquivo.py
"""

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import requests
import os

# Configuração da página - Deve ser o primeiro comando Streamlit
st.set_page_config(page_title="AI Image Studio", page_icon="🎨", layout="centered")

def local_css(file_name):
    """Carrega o arquivo CSS para estilização."""
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def main():
    # Inicialização
    load_dotenv()
    client = OpenAI()
    local_css("style.css")

    st.title("🎨 Criação de Imagens com Inteligência Artificial")
    st.markdown("Crie imagens do zero com <span class='tech-orange'>DALL-E 3</span> ou variações com <span class='tech-orange'>DALL-E 2</span>.", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Gerar Imagem", "Criar Variações"])

    # --- ABA 1: GERAR ---
    with tab1:
        prompt = st.text_area("Descreva sua ideia:", placeholder="Ex: Um astronauta geólogo em Marte...")
        if st.button("Gerar com DALL-E 3"):
            if prompt:
                try:
                    with st.spinner("Pintando..."):
                        res = client.images.generate(model='dall-e-3', prompt=prompt, size="1024x1024")
                        url = res.data[0].url
                        st.image(url, caption="Resultado", use_container_width=True)
                        
                        # Download
                        img_bytes = requests.get(url).content
                        st.download_button("📥 Baixar Agora", img_bytes, "ia_gerada.jpg", "image/jpg")
                except Exception as e:
                    st.error(f"Erro: {e}")

    # --- ABA 2: VARIAR ---
    with tab2:
        arquivo = st.file_uploader("Suba uma imagem (PNG quadrada < 4MB)", type=['png', 'jpg'])
        n_var = st.slider("Variações:", 1, 3, 2)
        if st.button("Criar Variações"):
            if arquivo:
                try:
                    with st.spinner("Variando..."):
                        res_v = client.images.create_variation(model="dall-e-2", image=arquivo.read(), n=n_var)
                        cols = st.columns(n_var)
                        for i, data in enumerate(res_v.data):
                            with cols[i]:
                                st.image(data.url, caption=f"Variação {i+1}")
                                v_bytes = requests.get(data.url).content
                                st.download_button(f"Baixar V{i+1}", v_bytes, f"var_{i+1}.jpg", "image/jpg")
                except Exception as e:
                    st.error(f"Erro: {e}")

if __name__ == "__main__":
    main()