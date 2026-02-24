from fastapi import FastAPI, Request

from mongo_connection import MongoService

app = FastAPI()


@app.post("/send_to_mongo")
async def send_mongo(request: Request):
    client = MongoService()
    client.connect()
    fs = client.create_fs()
    image_bytes = await request.body()
    print(f"mongodb loader recieved a new image")
    result = client.put(image_bytes)
    print(result)


    