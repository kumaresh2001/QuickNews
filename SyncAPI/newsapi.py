from sqlalchemy import func
from SyncAPI.newsSync import SyncNewsArticlesFromAPIs
import os
import requests
from readability import Document
from bs4 import BeautifulSoup
from db import get_session
from models import NewsArticle
from embeddings import embed_text
import traceback
from threading import Thread
from datetime import datetime
from blogDataProcessUtil import process_blog

class NewsAPIClient(SyncNewsArticlesFromAPIs):

    def fetchLatestDataUsingAPI(self):
        print("Entering NewsAPIClient.fetchLatestDataUsingAPI")
        API_KEY = os.environ.get("NEWS_API_KEY")
        url = "https://newsapi.org/v2/everything"
        categoriesList = ["Business", "Entertainment", "General", "Health", "Science", "Sports", "Technology"]
        # Implementation for fetching latest data from News API
        print("Searching for news in News API...")
        #get latest news in db 
        pageSize = 100
        today = datetime.now()
        lastCreatedAt = datetime(today.year, today.month, 1).isoformat()

        try:
            db = get_session()
            lastArticle = db.query(NewsArticle).filter(NewsArticle.api_source == self.getAPIName()).order_by(NewsArticle.published_at.desc()).first()
            if lastArticle:
                lastCreatedAt = lastArticle.published_at.isoformat()
        except Exception as e:
            print("Error fetching last created at from DB:", str(e))
        finally:
            db.close()
        
        for query in categoriesList:
            params = {
            "q": query,
            "pageSize": pageSize,
            "sortBy": "publishedAt",
            "apiKey": API_KEY,
            "from": lastCreatedAt
            }

            response = requests.get(url, params=params)
            data = response.json()
            # print(data)

            for responseElement in data.get("articles"):
                responseElement['category'] = query
                self.data.append(responseElement)
        self.processAndStoreData()        


    def processAndStoreData(self):
        print("Entering NewsAPIClient.processAndStoreData")
         # Implementation for processing and storing data
        try:
            db = get_session()
            for newsArticle in self.data:
                url = newsArticle.get("url")

            # 1️⃣ Check if record exists
                exists = db.query(NewsArticle.id).filter(NewsArticle.url == url).first()
                if exists:
                    print(f"Skipping duplicate article: {url}")
                    continue

                published_at_str = newsArticle.get("publishedAt")   # e.g., "2024-02-10T14:22:15Z"
                published_at = datetime.fromisoformat(published_at_str.replace("Z", "+00:00"))
                dbNewsArticleEntry = NewsArticle(
                    title=newsArticle.get('title'),
                    source=newsArticle.get('source', {}).get('name'),
                    author=newsArticle.get('author'),
                    url=newsArticle.get('url'),
                    image_url=newsArticle.get('urlToImage'),
                    published_at=published_at,
                    category=newsArticle.get('category'),
                    content=newsArticle.get('content'),
                    api_source=self.getAPIName(),
                )
                db.add(dbNewsArticleEntry)
            db.commit()
            
            Thread(target=process_blog, args=(self.getAPIName(),), daemon=True).start()

        except Exception as e:
            print("Error processing and storing data from News API:", str(e))
            traceback.print_exc()
        finally:
            db.close()

        print("Processing and storing data from News API COMPLETED!!!")

        # Implementation for processing and storing data

    def getAPIName(self):
        return "NewsAPI"