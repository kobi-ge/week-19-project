from fastapi import FastAPI
from dotenv import load_dotenv

from data_loader import run


load_dotenv()

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/start")
def start_process():
    run()
    return {"status": "program started"}


