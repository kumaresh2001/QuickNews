from embeddings import embed_text
from faiss_index import search
from db import get_session
from models import NewsArticle
from sqlalchemy import select


def search_docs(query: str, top_k: int = 5):
    vec = embed_text(query)
    ids, scores = search(vec, top_k)

    # filter out invalid ids (faiss returns -1 if fewer results)
    valid = [(int(i), float(s)) for i, s in zip(ids, scores) if i != -1]

    if not valid:
        return []

    ids_list = [v[0] for v in valid]
    # fetch docs by ids preserving order
    session = get_session()
    
    try:
        stmt = select(NewsArticle).where(NewsArticle.id.in_(ids_list))
        result = session.execute(stmt).scalars().all()

        # Build dict by id for ordering
        doc_by_id = {d.id: d for d in result}
        ordered = [
            (doc_by_id[_id].to_dict(), score)
            for _id, score in valid
            if _id in doc_by_id
        ]        
        return ordered
    finally:
        session.close()
