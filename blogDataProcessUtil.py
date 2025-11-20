# blog_processor.py
import requests
from bs4 import BeautifulSoup
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy import select
from db import engine, get_session
from models import NewsArticle
from embeddings import embed_text   # your embedding function
import numpy as np
import traceback
from faiss_index import create_index


def extract_article_text(url):
    try:
        print(f"Extracting article text from {url}")
        html = requests.get(url, timeout=10).text
        soup = BeautifulSoup(html, "html.parser")
        paragraphs = soup.find_all("p")
        return " ".join(p.get_text() for p in paragraphs)
    except Exception:
        print(f"Error extracting article text from {url}")
        return ""


def process_blog(blog_source):
    try:
        print(f"Starting blog processing for source: {blog_source}")
        db = get_session()
        stmt = select(NewsArticle).where(
            NewsArticle.api_source == blog_source,
            NewsArticle.is_embedded == False
        )
        
        unembedded_articles = db.execute(stmt).scalars().all()

        for article in unembedded_articles:
            print(f"Processing article ID {article.id} for embedding")
            complete_content = extract_article_text(article.url)
            if(complete_content.strip() == ""):
                print("complete content is empty, using existing content")
                complete_content = article.content if article.content else ""
            vec = embed_text(complete_content)
            vec = np.asarray(vec, dtype="float32").reshape(1, -1)

            # Mark as embedded
            article.complete_content = complete_content[:20000]  # Truncate if too long
            article.embedding = ",".join([str(x) for x in vec.flatten()])
            article.is_embedded = True
            db.add(article)

        db.commit()
        print(f"Committed embeddings to DB for source: {blog_source}")

    except Exception as e:
        print(f"Error processing blog for source {blog_source}: ", str(e))
        traceback.print_exc()
    
    finally:
        db.close()