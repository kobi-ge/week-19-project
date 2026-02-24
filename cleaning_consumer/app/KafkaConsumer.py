from kafka import KafkaConsumer 
import json
import time
import os

host = os.getenv("KAFKA_SERVICE")
port = os.getenv("KAFKA_PORT")
kafka_uri = f"{host}:{port}"
    
def get_from_kafka():
    while True:
        try:
            consumer = KafkaConsumer(
                'raw',
                group_id= "team-raw", 
                bootstrap_servers=kafka_uri,
                auto_offset_reset='earliest',
                enable_auto_commit=False,
                max_poll_interval_ms=300000,
                value_deserializer=lambda x: json.loads(x.decode('utf-8'))
            )
            print("Connected to Kafka")
            return consumer
        except Exception:
            print("Waiting for Kafka...")
            time.sleep(2)



