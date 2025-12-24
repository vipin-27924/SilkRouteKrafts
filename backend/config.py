import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
import razorpay

MONGO_URI = os.getenv("MONGO_URI")
client = razorpay.Client(auth=(os.getenv("RAZORPAY_KEY_ID"), os.getenv("RAZORPAY_KEY_SECRET")))
db = client["my_database"]