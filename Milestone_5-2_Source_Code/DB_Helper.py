from pymongo import MongoClient
from datetime import datetime, timezone
MONGO_URI = "mongodb://localhost:27017/"

def getDB():
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    client.admin.command("ping")
    return client["name_chooser_bot"]

def getCollection():
    return getDB()["name_lists"]

def getAvailableLists():
    collection = getCollection()
    return [doc["list_name"] for doc in collection.find({}, {"list_name": 1, "_id":0})]

def getAvailableNames(listName):
    collection = getCollection()
    doc = collection.find_one({"list_name": listName})
    if not doc:
        return []

    allNames = doc.get("names", [])
    alreadyDrawn = set(doc.get("drawn_names", []))

    return [name for name in allNames if name not in alreadyDrawn]

def markNamesAsDrawn(listName, newlyDrawn):
    collection = getCollection()
    cleanedNames = [name.strip() for name in newlyDrawn]
    collection.update_one(
        {"list_name": listName},
        {"$addToSet": {"drawn_names": {"$each": cleanedNames}}}
    )

def getNamesFromList(listName):
    collection = getCollection()
    doc = collection.find_one({"list_name": listName})
    return doc["names"] if doc else []

def seedDefaultList(defaultList):
    collection = getCollection()
    if collection.count_documents({"list_name": "default"}) == 0:
        collection.insert_one({"list_name": "default", "names": defaultList})

def resetList(listName):
    collection = getCollection()
    collection.update_one(
        {"list_name": listName},
        {"$set": {"drawn_names": []}}
    )

def logDraw(listName, drawnNames):
    historyCol = getDB()["draw_history"]

    cleanedNames = [name.strip() for name in drawnNames]

    record = {
        "list_used": listName,
        "drawn_names": drawnNames,
        "count": len(drawnNames),
        "timestamp": datetime.now(timezone.utc)
    }
    historyCol.insert_one(record)

def getDrawHistory(limit=10):
    historyCol = getDB()["draw_history"]
    return list(historyCol.find({}, {"_id": 0}).sort("timestamp", -1).limit(limit))