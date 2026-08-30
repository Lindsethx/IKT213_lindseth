import cv2
from pathlib import Path


def save_camera_information():
    camera = cv2.VideoCapture(0)

    fps = int(camera.get(cv2.CAP_PROP_FPS))
    height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))

    camera.release()

    output_file = Path(__file__).parent / "solutions" / "camera_outputs.txt"

    with open(output_file, "w") as file:
        file.write(f"fps: {fps}\n")
        file.write(f"height: {height}\n")
        file.write(f"width: {width}\n")


def main():
    save_camera_information()


if __name__ == "__main__":
    main()
