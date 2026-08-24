import cv2


def print_image_information(image):
    height, width, channels = image.shape

    print(f"height: {height}")
    print(f"width: {width}")
    print(f"channels: {channels}")
    print(f"size: {image.size}")
    print(f"data type: {image.dtype}")


def main():
    image = cv2.imread("iris-1.jpg")
    print_image_information(image)


if __name__ == "__main__":
    main()
