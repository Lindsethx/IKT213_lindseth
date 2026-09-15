import cv2
import numpy as np


def sobel_edge_detection(image):
    img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    img_blur = cv2.GaussianBlur(img_gray, (3, 3), sigmaX=0)

    sobel = cv2.Sobel(src=img_blur, ddepth=cv2.CV_32F, dx=1, dy=1, ksize=1)

    return cv2.convertScaleAbs(sobel)


def canny_edge_detection(image, threshold_1, threshold_2):
    img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # 1. Samme blur som over
    img_blur = cv2.GaussianBlur(img_gray, (3, 3), sigmaX=0)
    # 2. cv2.Canny(...)
    canny = cv2.Canny(image=img_blur, threshold1=threshold_1, threshold2=threshold_2) 
    return canny


def template_match(image, template):
    img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    w, h = template_gray.shape[::-1]

    res = cv2.matchTemplate(img_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    threshold = 0.9
    loc = np.where(res >= threshold)

    for pt in zip(*loc[::-1]):
        cv2.rectangle(image, pt, (pt[0] + w, pt[1] + h), (0, 0, 255), 2)

    return image


def resize(image, scale_factor: int, up_or_down: str):
    result = image

    for _ in range(scale_factor):
        if up_or_down == "up":
            result = cv2.pyrUp(result)
        elif up_or_down == "down":
            result = cv2.pyrDown(result)

    return result


def main():
    lambo = cv2.imread("lambo.png")
    shapes = cv2.imread("shapes.png")
    template = cv2.imread("shapes_template.jpg")

    cv2.imwrite("sobel.png", sobel_edge_detection(lambo))
    cv2.imwrite("canny.png", canny_edge_detection(lambo, 50, 50))
    cv2.imwrite("template_match.png", template_match(shapes, template))
    cv2.imwrite("resize_up.png", resize(lambo, 2, "up"))
    cv2.imwrite("resize_down.png", resize(lambo, 2, "down"))


if __name__ == "__main__":
    main()
