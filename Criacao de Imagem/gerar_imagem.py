''' Digita no Google: OpenAI API
    - Procura Image generation 
    
OBS: Necessário Utilizar as bibliotecas:
    Openai
    python-dotenv
    dall e
    
# 1. Criar o ambiente virtual
python -m venv venv

# 2. Ativar o ambiente
.\venv\Scripts\activate

# 3. Instalar as bibliotecas iniciais (OpenAI para gerar e Streamlit para o Front)
pip install openai streamlit python-dotenv'''

from openai import OpenAI
from dotenv import load_dotenv
import requests

def executar_geracao(prompt_texto):
    load_dotenv()
    client = OpenAI()
    
    try:
        print(f"Gerando: {prompt_texto}")
        resposta = client.images.generate(
            model='dall-e-3',
            prompt=prompt_texto,
            size="1024x1024"
        )
        url = resposta.data[0].url
        
        # Download automático para teste
        img_data = requests.get(url).content
        with open("teste_geracao.jpg", "wb") as f:
            f.write(img_data)
        
        print(f"Sucesso! Link: {url}")
        return url
    except Exception as e:
        print(f"Erro na geração: {e}")

if __name__ == "__main__":
    # Teste rápido se rodar este arquivo diretamente
    prompt_teste = "Um rato geólogo analisando uma rocha de quartzo, estilo realista"
    executar_geracao(prompt_teste)