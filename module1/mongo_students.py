from getpass import getpass
from pymongo import MongoClient
from pymongo.errors import PyMongoError

uri = "mongodb://localhost:27017/"
client = None

try:
    client = MongoClient(uri, serverSelectionTimeoutMS=15000)

    # Test the connection
    client.admin.command("ping")
    print("\nConnected to local MongoDB successfully!")
    # Select database and collection
    db = client["college_db"]
    collection = db["students"]

    # Sample student records
    students = [
        {"id": 1, "name": "Rahul", "department": "CSE",
         "age": 21, "marks": 85},
        {"id": 2, "name": "Priya", "department": "ISE",
         "age": 22, "marks": 90},
        {"id": 3, "name": "Amit", "department": "ECE",
         "age": 20, "marks": 78}
    ]

    # Insert or update records without duplication
    for student in students:
        collection.update_one(
            {"id": student["id"]},
            {"$set": student},
            upsert=True
        )

    # Retrieve records
    print("\nStudent records:")
    for student in collection.find({}, {"_id": 0}).sort("id", 1):
        print(student)

    print("\nTotal records:",
          collection.count_documents({}))

except PyMongoError as error:
    print("\nMongoDB error:", error)

finally:
    if client is not None:
        client.close()
