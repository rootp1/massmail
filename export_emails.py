from pymongo import MongoClient
import csv
import json

# MongoDB connection settings
MONGO_URI = "mongodb://localhost:27017/"  # Update with your MongoDB URI
DATABASE_NAME = "your_database_name"  # Update with your database name
COLLECTION_NAME = "student_users"

def export_emails_to_txt(filename="exported_emails.txt"):
    """Export all emails to a text file (one email per line)"""
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    
    # Query all documents and get only the email field
    emails = collection.find({}, {"email": 1, "_id": 0})
    
    with open(filename, "w") as f:
        for doc in emails:
            if "email" in doc and doc["email"]:
                f.write(doc["email"] + "\n")
    
    client.close()
    print(f"✅ Emails exported to {filename}")

def export_emails_to_csv(filename="exported_emails.csv"):
    """Export all emails to a CSV file"""
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    
    # Query all documents with email field
    emails = collection.find({}, {"email": 1, "_id": 0})
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["email"])  # Header
        for doc in emails:
            if "email" in doc and doc["email"]:
                writer.writerow([doc["email"]])
    
    client.close()
    print(f"✅ Emails exported to {filename}")

def export_emails_to_json(filename="exported_emails.json"):
    """Export all emails to a JSON file"""
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    
    # Query all documents with email field
    emails = list(collection.find({}, {"email": 1, "_id": 0}))
    
    with open(filename, "w") as f:
        json.dump(emails, f, indent=2)
    
    client.close()
    print(f"✅ Emails exported to {filename}")

def get_collection_stats():
    """Get statistics about the email collection"""
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    
    total_docs = collection.count_documents({})
    docs_with_email = collection.count_documents({"email": {"$exists": True, "$ne": ""}})
    
    print(f"Total documents: {total_docs}")
    print(f"Documents with email: {docs_with_email}")
    
    client.close()

if __name__ == "__main__":
    print("Email Export Tool")
    print("-" * 50)
    
    # Show collection statistics
    print("\nCollection Statistics:")
    get_collection_stats()
    
    # Export to different formats
    print("\nExporting emails...")
    export_emails_to_txt("exported_emails.txt")
    export_emails_to_csv("exported_emails.csv")
    export_emails_to_json("exported_emails.json")
    
    print("\n✅ All exports completed!")
