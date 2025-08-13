import cv2
from ..config import settings

def get_capture():
    src = settings.VIDEO_SOURCE
    cap = cv2.VideoCapture(0 if src == "0" else src)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video source: {src}")
    return cap
