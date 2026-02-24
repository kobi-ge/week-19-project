from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
import json
import gridfs

host = os.getenv("HOST" ,"localhost")
port = os.getenv("PORT" ,27017)
user = os.getenv("USER" ,"kodi")
password = os.getenv("PASSWORD" ,"word")
uri = f"mongodb://{user}:{password}@{host}:{port}"

class MongoService:
    def __init__(self):
        self.client = None
        self.db = None

    def connect(self):
        try:
            self.client = MongoClient(uri)
            print(uri)
            self.client.admin.command('ping')
            print("connection established")
        except ConnectionFailure as e:
            print(f"connection failed")
            raise e
        
    def create_fs(self):
        self.db = self.client['images_db']
        self.fs = gridfs.GridFS(self.db)
        return self.fs
        
    def put(self, value):
        try:
            result = self.fs.put(value)
            return result
        except Exception as e:
            print("put operation failed")
            raise e
    

