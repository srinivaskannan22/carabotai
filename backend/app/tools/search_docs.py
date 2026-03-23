from service.openai_embedding_service import embedding_client
from service.qdrant_service import make_qdrant_client
from core.config import settings

embedding_client_qdrant = embedding_client()
qdrant = make_qdrant_client()


search_db_declaration = {
    "type": "function",
    "name": "search_documents",
    "description": (
        "Use this tool to search through the knowledge base to answer the user's question."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The user's query to look up in the knowledge base."
            }
        },
        "required": ["query"]
    }
}


def get_embedding(text: str) -> list[float]:
    """Get embedding from Azure OpenAI"""
    resp = embedding_client_qdrant.embeddings.create(
        model=settings.AZURE_OPENAI_EMBED_DEPLOYMENT,
        input=[text],
    )
    return resp.data[0].embedding

def search_documents(query: str) -> str:
    """Search Qdrant for the best matching chunk"""
    print(f">> search_db called with: {query}")

    emb = get_embedding(query)

    result = qdrant.query_points(
        collection_name=settings.QDRANT_COLLECTION,
        query=emb,
        limit=1
    )

    if not result.points:
        return ""

    return result.points[0].payload.get("text", "")