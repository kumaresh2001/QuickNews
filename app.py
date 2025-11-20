from flask import Flask,request
from flask_scheduler import Scheduler
from search import search_docs
from db import Base, engine
from fetchBlogsAPI import fetch_blogs
from flask_cors import CORS
from flask_apscheduler import APScheduler
from tasks import fetchNewsUsingAPI
from openAIContentGeneration import generate_answer

Base.metadata.create_all(bind=engine)

app = Flask(__name__)


scheduler = APScheduler()
scheduler.init_app(app)
scheduler.start()

# Daily job (runs at midnight)
scheduler.add_job(
    id='fetch_blogs_daily',
    func=fetchNewsUsingAPI,
    trigger='interval',
    hours=24
)


CORS(app, resources={
    r"/*": {
        "origins": [
            "http://localhost:5173",
        ]
    }
})


@app.route("/search")
def generateSearchResults():
    userQuery = request.args.get("query")
    results = search_docs(userQuery)
    responseText = generate_answer(userQuery, results)
    blogData = []
    for retrievedDoc in results:
        blogData.append({"url":retrievedDoc[0].get("url"),"title":retrievedDoc[0].get("title")})
    response = {
        "answer": responseText,
        "blogData": blogData
    }

    return response

@app.route("/getBlogs")
def getBlogs():
    print("Fetching blogs...")
    response = fetch_blogs(request)
    return response

@app.route("/syncNews")
def syncNews():
    fetchNewsUsingAPI()
    response = "You've done it"
    return response


if __name__ == '__main__':
    app.run(debug=True)
    print(("flask is running..."))
