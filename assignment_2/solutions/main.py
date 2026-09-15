import cv2
import numpy as np


def padding(image, border_width):
    return cv2.copyMakeBorder(
        image,
        border_width,
        border_width,
        border_width,
        border_width,
        cv2.BORDER_REFLECT,
    )


def crop(image, x_0, x_1, y_0, y_1):
    return image[y_0:y_1, x_0:x_1]


def resize(image, width, height):
    return cv2.resize(image, (width, height))


def copy(image, emptyPictureArray):
    height, width, channels = image.shape

    for y in range(height):
        for x in range(width):
            emptyPictureArray[y, x] = image[y, x]

    return emptyPictureArray


def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def hsv(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


def hue_shifted(image, emptyPictureArray, hue):
    height, width, channels = image.shape

    for y in range(height):
        for x in range(width):
            for c in range(channels):
                value = int(image[y, x, c]) + hue
                emptyPictureArray[y, x, c] = max(0, min(255, value))

    return emptyPictureArray


def smoothing(image):
    return cv2.GaussianBlur(image, (15, 15), 0, borderType=cv2.BORDER_DEFAULT)


def rotation(image, rotation_angle):
    if rotation_angle == 90:
        return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

    if rotation_angle == 180:
        return cv2.rotate(image, cv2.ROTATE_180)

    return image


def main():
    image = cv2.imread("iris.png")
    height, width, channels = image.shape

    cv2.imwrite("padding.png", padding(image, 100))
    cv2.imwrite("crop.png", crop(image, 200, width - 130, 200, height - 130))
    cv2.imwrite("resize.png", resize(image, 200, 200))

    empty = np.zeros((height, width, 3), dtype=np.uint8)
    cv2.imwrite("copy.png", copy(image, empty))

    cv2.imwrite("grayscale.png", grayscale(image))
    cv2.imwrite("hsv.png", hsv(image))

    empty = np.zeros((height, width, 3), dtype=np.uint8)
    cv2.imwrite("hue_shifted.png", hue_shifted(image, empty, 50))

    cv2.imwrite("smoothing.png", smoothing(image))
    cv2.imwrite("rotation_90.png", rotation(image, 90))
    cv2.imwrite("rotation_180.png", rotation(image, 180))


if __name__ == "__main__":
    main()
