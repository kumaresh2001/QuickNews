from db import Base, engine, get_session
from models import NewsArticle
from datetime import datetime
from flask import request, jsonify
from sqlalchemy import asc, desc


def fetch_blogs(request = request):
    # Extract params from GET request
    params = request.args

    title = params.get("title")
    author = params.get("author")
    tag = params.get("tag")
    searchTerm = params.get("searchTerm")

    start_date = params.get("start_date")
    end_date = params.get("end_date")

    sort_by = params.get("sort_by", "created_at")
    sort_order = params.get("sort_order", "desc")

    limit = int(params.get("limit", 10))
    # Convert dates (if present)
    if start_date:
        start_date = datetime.fromisoformat(start_date)

    if end_date:
        end_date = datetime.fromisoformat(end_date)

    blogs = fetch_blogs_query(
        title=title,
        author=author,
        tag=tag,
        start_date=start_date,
        end_date=end_date,
        sort_by=sort_by,
        sort_order=sort_order,
        limit=limit,
        searchTerm=searchTerm
    )

    return jsonify([NewsArticle.serialize(b) for b in blogs])

def fetch_blogs_query(
    title=None,
    author=None,
    tag=None,
    start_date=None,
    end_date=None,
    sort_by="published_at",
    sort_order="desc",
    limit=20,
    searchTerm=None
):
    try:
        db = get_session()
        query = db.query(NewsArticle)

        # -------- Filtering --------
        if title:
            query = query.filter(NewsArticle.title.ilike(f"%{title}%"))

        if author:
            query = query.filter(NewsArticle.author.ilike(f"%{author}%"))

        if tag:
            query = query.filter(NewsArticle.content.ilike(f"%{tag}%"))

        if start_date:
            query = query.filter(NewsArticle.published_at >= start_date)

        if end_date:
            query = query.filter(NewsArticle.published_at <= end_date)
        
        if searchTerm:
            query = query.filter(NewsArticle.content.ilike(f"%{searchTerm}%"))
        # -------- Sorting --------
        valid_sort_fields = {
            "id": NewsArticle.id,
            "title": NewsArticle.title,
            "author": NewsArticle.author,
            "published_at": NewsArticle.published_at
        }

        sort_column = valid_sort_fields.get(sort_by, NewsArticle.published_at)

        if sort_order.lower() == "asc":
            query = query.order_by(asc(sort_column))
        else:
            query = query.order_by(desc(sort_column))

        # -------- Pagination --------
        query = query.limit(limit)

        return query.all()
    except Exception as e:
        print("Error fetching blogs:", str(e))
        return []
    finally:
        db.close()
