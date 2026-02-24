from PIL import Image, UnidentifiedImageError
import easyocr
import os
import requests
import logging 
import uuid


class ImageService:
    def read_from_image(self, img: str):
        try:
            reader = easyocr.Reader(['en'])
            result = reader.readtext(img)
            words = ''
            for (bbox, text, prod) in result:
                words += text
            return words
        except Exception as e:
            logging.ERROR(e)

    def get_metadata(self, image_path: str):
        try:
            img = Image.open(image_path)
            img_size = img.size
            img_format = img.format
            img_bytes_size = os.path.getsize(image_path)
            return {
                "img_width_size": img_size[0],
                "img_height_size": img_size[1],
                "img_format": img_format,
                "img_bytes_size": img_bytes_size,
                "imd_id": str(uuid.uuid4())
            }
        except UnidentifiedImageError as e:
            logging.ERROR(e)
    
    def get_img_bytes(self, image_path: str):
        try:
            with open(image_path, "rb") as file:
                return file.read()
        except Exception as e:
            logging.ERROR(e)

    def get_data_for_kafka(self, file_path):
        data = {
            "text": self.read_from_image(file_path),
            "metadata": self.get_metadata(file_path)
        }
        return data
        





def send(data):
    host = os.getenv("MONGO_LOADER_HOST")
    port = int(os.getenv("MONGO_LOADER_PORT"))
    url = f"http://{host}:{port}/send_to_mongo"
    try:
        requests.post(url=url, data=data)
        return "success"
    except requests.exceptions.RequestException as e:
        logging.ERROR(e)


logger = logging.getLogger(__name__)
def main():
    logging.basicConfig(filename='myapp.log', level=logging.INFO)
    logger.info('Started')

    logger.info('Finished')