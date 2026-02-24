import json
import os

from dotenv import load_dotenv
from asyncio import log
from kafka import KafkaProducer 

load_dotenv()

host = os.getenv("KAFKA_SERVICE")
port = os.getenv("KAFKA_PORT")
kafka_uri = f"{host}:{port}"



class KafkaService:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=kafka_uri,
            max_request_size= 5*1024*1024, 
            value_serializer=lambda v: json.dumps(v, default=str).encode('utf-8')) 
          
    def on_send_success(self, record_metadata):
        print(record_metadata.topic)
        print(record_metadata.partition)
        print(record_metadata.offset)

    def on_send_error(self, excp):
        log.error('I am an errback', exc_info=excp)    

    def send_to_kafka(self, data: dict):
        self.producer.send(topic='clean', value=data).add_callback(self.on_send_success).add_errback(self.on_send_error)
        print('sent to kafka')