import cv2
from pathlib import Path


def print_image_information(image):
    height, width, channels = image.shape

    print(f"height: {height}")
    print(f"width: {width}")
    print(f"channels: {channels}")
    print(f"size: {image.size}")
    print(f"data type: {image.dtype}")


def main():
    image_file = Path(__file__).parent / "iris-1.jpg"
    image = cv2.imread(str(image_file))
    print_image_information(image)


if __name__ == "__main__":
    main()
