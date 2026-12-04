import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def load_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError("Image not found!")

    return image


def preprocess_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    resized = cv2.resize(gray, (224, 224))

    return resized


def display_image(image, title="Uploaded Chart"):
    plt.imshow(image, cmap="gray")
    plt.title(title)
    plt.axis("off")
    plt.show()



def main():
    image_path = input("Enter chart image path: ")

    image = load_image(image_path)

    processed_image = preprocess_image(image)

    print("Image loaded successfully!")
    print("Image shape:", image.shape)
    print("Supported formats: JPG, PNG")

    display_image(processed_image, "Preprocessed Chart")


if __name__ == "__main__":
    main()
# basic scriot
