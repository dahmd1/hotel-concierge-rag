EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
from sentence_transformers import SentenceTransformer
from functools import lru_cache
import numpy as np
@lru_cache(maxsize=1)
def get_embedder() -> SentenceTransformer:
    return SentenceTransformer(EMBEDDING_MODEL)

def embed_texts(texts: list[str], batch_size: int = 32) -> np.ndarray:
    embedder = get_embedder()
    embeddings = embedder.encode(texts,normalize_embeddings=True,batch_size= batch_size)
    return embeddings
