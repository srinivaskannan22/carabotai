import os
import uuid
from typing import List
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from openai import AzureOpenAI
from app.core.config import settings

def make_qdrant_client() -> QdrantClient:
    return QdrantClient(url=settings.QDRANT_URL)

def load_and_chunk_pdf(pdf_path: str) -> List[str]:
    loader = PyPDFLoader(pdf_path)
    pages: List[Document] = loader.load()
    texts = [p.page_content for p in pages if p.page_content]

    splitter = RecursiveCharacterTextSplitter(chunk_size=settings.CHUNK_SIZE, chunk_overlap=settings.CHUNK_OVERLAP)
    docs: List[Document] = splitter.create_documents(texts)
    return [d.page_content for d in docs]

def chunk_text(text: str) -> List[str]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP
    )
    docs = splitter.create_documents([text])
    return [d.page_content for d in docs]

def get_embeddings_in_batches(client: AzureOpenAI, texts: List[str], model: str, batch_size: int):
    all_embeddings: List[List[float]] = []
    for i in range(0, len(texts), batch_size):
        chunk = texts[i:i+batch_size]
        resp = client.embeddings.create(model=model, input=chunk)
        for item in resp.data:
            all_embeddings.append(item.embedding)
    return all_embeddings

def upsert_points(
    qdrant: QdrantClient,
    collection_name: str,
    embeddings: List[List[float]],
    chunk_texts: List[str],
    source_url: str,
    filename: str,
    file_type: str
):
    vector_size = len(embeddings[0])
    existing_collections = [c.name for c in qdrant.get_collections().collections]
    if collection_name not in existing_collections:
        qdrant.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )

    points: List[PointStruct] = []
    for i, (text, emb) in enumerate(zip(chunk_texts, embeddings)):
        payload = {
            "text": text,
            "source_pdf": source_url,
            "filename": filename,
            "file_type": file_type,
            "chunk_index": i,
        }
        points.append(PointStruct(id=str(uuid.uuid4()), vector=emb, payload=payload))

    qdrant.upsert(collection_name=collection_name, points=points)
    return len(points)

def delete_doc_from_qdrant(qdrant: QdrantClient, collection_name: str, filename: str):
    qdrant.delete(
        collection_name=collection_name,
        points_selector=Filter(
            must=[
                FieldCondition(
                    key="filename",
                    match=MatchValue(value=filename)
                )
            ]
        ),
    )

def list_all_docs(qdrant: QdrantClient, collection_name: str):
    records = qdrant.scroll(collection_name=collection_name, limit=1000)
    filenames = {r.payload["filename"] for r in records[0] if "filename" in r.payload}
    return list(filenames)