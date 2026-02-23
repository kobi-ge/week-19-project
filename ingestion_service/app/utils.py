from PIL import Image, UnidentifiedImageError
import easyocr
import os
from main import logging
import requests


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
                "img_bytes_size": img_bytes_size
            }
        except UnidentifiedImageError as e:
            logging.ERROR(e)
    
    def get_img_bytes(image_path: str):
        try:
            img = Image.open(image_path)
            img_bytes = img.tobytes()
            return img_bytes
        except UnidentifiedImageError as e:
            logging.ERROR(e)

class SendToMonogLoader:
    def send(data):
        url = os.getenv("MONGODB_LOADER_URL")
        try:
            requests.post(url=url, data=data)
        except requests.exceptions.RequestException as e:
            logging.ERROR(e)
            