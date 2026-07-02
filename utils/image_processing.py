from PIL import Image
import numpy as np

def load_image(file):

    image = Image.open(file)
    image = image.convert("RGB")

    return image

def resize_image(image):
    size = (200,200)
    resized = image.copy()
    resized.thumbnail(size)
    return resized

def image_to_rgb(image):
    image = image.convert("RGB")
    image_arr = np.array(image)
    pixels = image_arr.reshape(-1,3)
    return pixels

def preprocess(file):

    image = load_image(file)
    resized_image = resize_image(image)
    pixels = image_to_rgb(resized_image)

    return image,resized_image,pixels