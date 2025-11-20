from SyncAPI.newsapi import NewsAPIClient

def fetchNewsUsingAPI():
    syncAPIObjectsList = [NewsAPIClient()]
    for syncAPIObject in syncAPIObjectsList:
        syncAPIObject.fetchAndProcessLatestDataUsingAPI()

