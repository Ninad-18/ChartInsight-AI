import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

SUPPORTED_FORMATS = (".jpg", ".jpeg", ".png")
IMAGE_SIZE = (224, 224)


def load_image(image_path):

    if not image_path or not image_path.strip():
        raise ValueError("Image path cannot be empty.")

    image_path = image_path.strip()

    if not os.path.exists(image_path):
        raise FileNotFoundError("File does not exist.")

    if not os.path.isfile(image_path):
        raise ValueError("The given path is not a file.")

    if not image_path.lower().endswith(SUPPORTED_FORMATS):
        raise ValueError("Only JPG, JPEG and PNG files are supported.")

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image. File may be corrupted.")

    if image.size == 0:
        raise ValueError("Uploaded image is empty.")

    return image


def preprocess_image(image):

    if image is None or not isinstance(image, np.ndarray):
        raise ValueError("Invalid image input.")

    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("Expected a valid 3-channel color image.")

    if image.shape[0] == 0 or image.shape[1] == 0:
        raise ValueError("Image dimensions cannot be zero.")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    resized = cv2.resize(gray, IMAGE_SIZE)

    return resized


def display_image(image, title="Uploaded Chart"):

    if image is None or image.size == 0:
        print("Nothing to display.")
        return

    try:
        plt.figure(figsize=(7, 5))
        plt.imshow(image, cmap="gray")
        plt.title(title)
        plt.axis("off")
        plt.tight_layout()
        plt.show()

    except Exception as e:
        print("Display error:", e)


def main():

    try:
        image_path = input("Enter chart image path: ")

        image = load_image(image_path)

        processed_image = preprocess_image(image)

        print("\nImage loaded successfully!")
        print("Original dimensions:", image.shape)
        print("Processed dimensions:", processed_image.shape)
        print("Image preprocessing completed.")

        display_image(processed_image, "Preprocessed Chart")

    except (ValueError, FileNotFoundError) as e:
        print("Input Error:", e)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")

    except Exception as e:
        print("Unexpected error:", e)


if __name__ == "__main__":
    main()
