from abc import ABC, abstractmethod

class SyncNewsArticlesFromAPIs(ABC):
    data = []

    def fetchAndProcessLatestDataUsingAPI(self):
        self.fetchLatestDataUsingAPI()
        self.processAndStoreData()

    @abstractmethod
    def fetchLatestDataUsingAPI(self):
        pass
    
    @abstractmethod
    def processAndStoreData(self):
        pass

    @abstractmethod
    def getAPIName(self):
        pass