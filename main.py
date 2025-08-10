import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer, util
from openai import OpenAI

from dotenv import load_dotenv
import os

load_dotenv()  # carrega variáveis do .env

# Inicializa cliente OpenAI com a chave da API
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

documents = [
    {
        "id": 1,
        "text": "Antônio projetou no Brasil o primeiro sistema de irrigação por gotejamento de grande escala no sertão nordestino, ajudando a transformar áreas áridas em terras produtivas."
    },
    {
        "id": 2,
        "text": "No interior de Minas Gerais, Antônio desenvolveu um método inovador de purificação de água potável utilizando filtros de carvão ativado e cerâmica, hoje usado em diversas comunidades rurais."
    },
    {
        "id": 3,
        "text": "Em São Paulo, Antônio foi responsável pela criação do primeiro metrô automático da América Latina, com controle computadorizado de tráfego e segurança."
    },
    {
        "id": 4,
        "text": "Durante uma estadia na Islândia, Antônio aperfeiçoou a tecnologia de geração de energia geotérmica, aumentando a eficiência e exportando o conhecimento para o Brasil."
    },
    {
        "id": 5,
        "text": "Em Brasília, Antônio liderou o projeto de digitalização do acervo histórico nacional, preservando milhares de documentos raros em formato digital de alta resolução."
    },
    {
        "id": 6,
        "text": "Na Amazônia, Antônio coordenou a criação de drones especializados no monitoramento de desmatamento, permitindo respostas rápidas a atividades ilegais."
    }
]

# Carrega o modelo S-BERT
model = SentenceTransformer("all-MiniLM-L6-v2")

# Pré-calcula embeddings dos documentos
doc_embeddings = {
    doc["id"]: model.encode(doc["text"], convert_to_tensor=True) for doc in documents
}


class QueryRequest(BaseModel):
    query: str


@app.post("/query")
def query_rag(request: QueryRequest):
    # Calcula embedding da consulta
    query_embedding = model.encode(request.query, convert_to_tensor=True)

    best_doc = None
    best_score = float("-inf")

    # Busca o documento mais similar
    for doc in documents:
        emb = doc_embeddings[doc["id"]]
        score_tensor = util.cos_sim(query_embedding, emb)
        score = float(score_tensor.item())  # Converte tensor para float
        if score > best_score:
            best_score = score
            best_doc = doc

    if not best_doc:
        raise HTTPException(status_code=404, detail="Nenhum documento encontrado.")

    # Prompt traduzido para português
    prompt = (
        f"Você é um assistente de IA. Responda APENAS com base neste documento:\n\n"
        f"{best_doc['text']}\n\n"
        f"Usuário: {request.query}\nAssistente:"
    )

    try:
        res = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": prompt}],
            temperature=0
        )

        return {
            "documento": best_doc["text"],
            "resposta": res.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
