from fastapi import FastAPI
from dotenv import load_dotenv

from data_loader import manager


load_dotenv()

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/start")
def start_process():
    manager()
    return {"status": "program started"}


