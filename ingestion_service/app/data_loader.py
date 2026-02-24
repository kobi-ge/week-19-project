from utils import ImageService, send
import os
from kafka_producer import *



def get_file_path(file):
    filename = os.fsdecode(file)
    if filename.endswith(".png"): 
        file_path = "data/" + filename
        return file_path
    return None



def manager():
    image_service = ImageService()
    producer = KafkaService()
    directory = os.fsencode("data")
    for file in os.listdir(directory):
        file_path = get_file_path(file)
        print(file_path)
        if not file_path:
            print(f"file {file_path} is not image, skipping to next one")
            continue
        data = image_service.get_data_for_kafka(file_path)
        print(data)
        producer.send_to_kafka(data)
        image_bytes = image_service.get_img_bytes(file_path)
        result = send(image_bytes)
        print(result)




