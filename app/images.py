from PIL import Image


def thumbnail(path, size=(128, 128)):
    img = Image.open(path)
    img.thumbnail(size)
    return img
