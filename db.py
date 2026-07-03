from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["EmployeeDB"]

employees = db["employees"]
admin = db["admin"]