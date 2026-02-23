from utils import *
import os
from main import logging

def get_file_path(file):
    filename = os.fsdecode(file)
    if filename.endswith(".png"): 
        file_path = "data/" + filename
        return file_path
    return "not a png format"



def manager():
    directory = os.fsencode("data")
    for file in os.listdir(directory):
        file_path = get_file_path(file)
        print(file_path)
