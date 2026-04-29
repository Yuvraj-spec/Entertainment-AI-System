import json
from rank_bm25 import BM25Okapi
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DATA_PATH = "data/processed/moviesum_scene_chunks.json"
CHROMA_PATH = "rag/vector_store/chroma_db"


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def build_bm25(texts):
    tokenized = [t.lower().split() for t in texts]
    return BM25Okapi(tokenized)


def get_vector_db():
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )


def hybrid_search(query, k=5):
    scenes = load_data()
    texts = [s["text"] for s in scenes]

    bm25 = build_bm25(texts)
    vector_db = get_vector_db()

    # BM25
    tokenized_query = query.lower().split()
    scores = bm25.get_scores(tokenized_query)

    bm25_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
    bm25_results = [texts[i] for i in bm25_idx]

    # Vector
    vector_results = vector_db.similarity_search(query, k=k)
    vector_texts = [doc.page_content for doc in vector_results]

    # Merge + deduplicate
    combined = list(dict.fromkeys(vector_texts + bm25_results))

    return combined[:k]