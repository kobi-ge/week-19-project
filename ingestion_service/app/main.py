from fastapi import FastAPI
from dotenv import load_dotenv
import logging 


load_dotenv()

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/start")
def start_proccess():
    return {"status": "program started"}


logger = logging.getLogger(__name__)
def main():
    logging.basicConfig(filename='myapp.log', level=logging.INFO)
    logger.info('Started')

    logger.info('Finished')