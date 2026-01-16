from openai import OpenAI
from dotenv import load_dotenv
import requests

def criar_variacoes_locais(caminho_imagem, quantidade=2):
    load_dotenv()
    client = OpenAI()
    
    try:
        with open(caminho_imagem, "rb") as img_file:
            print(f"Criando {quantidade} variações de {caminho_imagem}...")
            resposta = client.images.create_variation(
                model="dall-e-2",
                image=img_file,
                n=quantidade
            )
            
            for i, item in enumerate(resposta.data, start=1):
                img_bytes = requests.get(item.url).content
                nome_arq = f"variacao_teste_{i}.jpg"
                with open(nome_arq, "wb") as f:
                    f.write(img_bytes)
                print(f"Salvo: {nome_arq}")
                
    except Exception as e:
        print(f"Erro na variação: {e}")

if __name__ == "__main__":
    # Certifique-se que o arquivo 'imagem.jpg' existe na pasta antes de rodar
    import os
    if os.path.exists("imagem.jpg"):
        criar_variacoes_locais("imagem.jpg")
    else:
        print("Erro: 'imagem.jpg' não encontrada para teste.")