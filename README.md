
# Projeto RAG (Retrieval-Augmented Generation) com FastAPI

Este é um mini projeto que demonstra uma API simples de **RAG** utilizando:

- **FastAPI** para criar a API REST  
- **Sentence Transformers** para gerar embeddings e comparar similaridade textual  
- **OpenAI GPT-3.5 Turbo** para responder com base no documento mais relevante

---

## Estrutura do projeto

- `main.py` — código principal da API  
- `requirements.txt` — dependências necessárias  
- `.env` — arquivo para armazenar sua chave `OPENAI_API_KEY`

---

## Como executar

### 1. Clone o repositório ou copie os arquivos para sua máquina

Abra o terminal e navegue até a pasta do projeto.

---

### 2. Crie e ative um ambiente virtual

No **Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\activate
```

No **Linux/macOS (bash):**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Instale as dependências

Com o ambiente virtual ativado, rode:

```bash
pip install -r requirements.txt
```

---

### 4. Configure sua chave da OpenAI

Crie um arquivo `.env` na raiz do projeto e adicione:

```
OPENAI_API_KEY=sua_chave_aqui
```

Substitua `sua_chave_aqui` pela sua chave real da OpenAI.

---

### 5. Execute a API

Com o ambiente ativado, rode:

```bash
uvicorn main:app --reload
```

A API ficará disponível em: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Como testar

Faça uma requisição POST para o endpoint `/query` com um JSON, por exemplo:

```json
{
  "query": "sistema de irrigação eficiente para áreas áridas"
}
```

Você receberá uma resposta com o documento mais relevante e a resposta gerada pelo GPT.

---

## Tecnologias usadas

- [FastAPI](https://fastapi.tiangolo.com/)  
- [Sentence Transformers](https://www.sbert.net/)  
- [OpenAI GPT-3.5 Turbo](https://platform.openai.com/docs/models/gpt-3-5)  

---