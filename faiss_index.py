# faiss_index.py
import faiss
import numpy as np
import sqlite3
import os
from db import get_session
from models import NewsArticle

EMBEDDING_DIM = int(os.environ.get("EMBEDDING_DIM", "1024"))
SQLITE_DB_PATH = os.environ.get("SQLITE_DB_PATH", "blogs.db")


# ---------------------------
# Create FAISS Index (empty)
# ---------------------------
def create_index():
    index = faiss.IndexFlatIP(EMBEDDING_DIM)            # inner product = cosine sim (with normalized vectors)
    id_index = faiss.IndexIDMap(index)
    return id_index

# ---------------------------
# Load all embeddings from SQLite into FAISS
# ---------------------------
def load_index_from_sqlite():
    session = get_session()
    rows = (
        session.query(NewsArticle.id, NewsArticle.embedding)
        .filter(NewsArticle.embedding.isnot(None))
        .all()
    )

    if not rows:
        return create_index()

    ids = []
    vectors = []

    for row_id, emb_str in rows:
        emb = np.fromstring(emb_str, sep=',', dtype=np.float32)
        ids.append(row_id)
        vectors.append(emb)

    ids = np.array(ids, dtype=np.int64)
    vectors = np.vstack(vectors).astype("float32")

    # ensure correct shapes, dtypes and memory layout for faiss
    if vectors.ndim != 2:
        raise ValueError(f"vectors must be 2D, got shape {vectors.shape}")
    if vectors.shape[0] != ids.shape[0]:
        raise ValueError(f"number of vectors ({vectors.shape[0]}) != number of ids ({ids.shape[0]})")
    if vectors.shape[1] != EMBEDDING_DIM:
        raise ValueError(f"vector dim {vectors.shape[1]} != EMBEDDING_DIM {EMBEDDING_DIM}")

    vectors = np.ascontiguousarray(vectors, dtype=np.float32)
    ids = np.ascontiguousarray(ids.reshape(-1), dtype=np.int64)

    index = create_index()
    index.add_with_ids(vectors, ids)

    return index

# ---------------------------
# Perform FAISS Search
# ---------------------------
def search(query_vector: np.ndarray, top_k: int = 5):
    if query_vector.ndim == 1:
        q = query_vector.reshape(1, -1)
    else:
        q = query_vector

    index = load_index_from_sqlite()   # Build index dynamically from DB
    D, I = index.search(q.astype("float32"), top_k)

    return I[0], D[0]
