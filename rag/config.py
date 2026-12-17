from pathlib import Path
import requests
import chromadb

BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_DIR = BASE_DIR / "knowledge-base"
CHROMA_DIR = BASE_DIR / "chroma_db"

OLLAMA_URL = "http://localhost:11434"

LLM_MODEL = "devops-assistant"
EMBEDDING_MODEL = "all-minilm"

COLLECTION_NAME = "devops_knowledge"

CHUNK_SIZE = 600
CHUNK_OVERLAP = 100
TOP_K = 3


def get_embeddings(texts):
    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": texts,
            "keep_alive": 0
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["embeddings"]


def get_collection():
    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        metadata={"hnsw:space": "cosine"}
    )

