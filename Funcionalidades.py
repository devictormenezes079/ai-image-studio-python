from openai import OpenAI
from dotenv import load_dotenv
load_dotenv() #Executando essa função, ele carrega qualquer arquivo .env que estiver na pasta.

client = OpenAI()

#Parâmetros para resposta
resposta = client.chat.completions.create(
    messages=[{"role": "user", "content": "Porque python é uma boa linguagem de programação?"}],
    model="gpt-4o"
)

#print(resposta.choices[0].message)

#Comandos
#(content = conteudo)
mensagem_resposta = resposta.choices[0].message
conteudo_mensagem = mensagem_resposta.content
#(Role = quem dá a resposta)
role_mensagem = resposta.choices[0].message.role

print("Role", role_mensagem)
print("Content", conteudo_mensagem)