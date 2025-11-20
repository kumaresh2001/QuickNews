# embeddings.py
from sentence_transformers import SentenceTransformer
import numpy as np
import os

# Load model once
_model = None
EMBEDDING_MODEL_NAME = os.environ.get("EMBEDDING_MODEL_NAME")

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL_NAME)
    return _model

def embed_text(text):
    model = get_model()
    vec = model.encode([text], convert_to_numpy=True)[0].astype("float32")
    # normalize
    norm = np.linalg.norm(vec)
    if norm > 0:
        vec = vec / norm
    return vec
