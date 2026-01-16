# AI Image Studio

Aplicação interativa desenvolvida em Python com **Streamlit** que utiliza as APIs da OpenAI para transformar descrições textuais em imagens de alta qualidade e criar variações de arquivos existentes.

---

## Funcionalidades

O projeto é dividido em duas frentes principais:

1.  **Gerar Imagem (DALL-E 3):**
    * Interface para entrada de prompts detalhados.
    * Geração de imagens em alta resolução (1024x1024).
    * Botão de download direto para a imagem gerada.
2.  **Criar Variações (DALL-E 2):**
    * Upload de imagens locais (formatos PNG/JPG).
    * Criação de até 3 variações baseadas na imagem original.
    * Visualização lado a lado das variações geradas.

---

## Diferencial de Design

A aplicação utiliza um **CSS customizado** (`style.css`) para garantir uma experiência de utilizador moderna:
- Fundo em degradê suave (Linear Gradient).
- Tipografia estilizada para títulos e subtítulos.
- Botões e abas personalizados com as cores da identidade visual do projeto.

---

## Tecnologias Utilizadas

- **Python 3.x**
- **Streamlit**: Framework para a interface web.
- **OpenAI API**: Modelos DALL-E 2 e DALL-E 3.
- **Python-dotenv**: Gestão segura de variáveis de ambiente.
- **Requests**: Processamento de downloads de imagens.

---

## 🔧 Configuração e Instalação

### 1. Clonar o Repositório
```bash
git clone [https://github.com/devictormenezes079/ai-image-studio-python.git](https://github.com/devictormenezes079/ai-image-studio-python.git)
cd ai-image-studio-python