from PIL import Image
import os, uuid
import numpy as np

def save_image(bgr_frame: np.ndarray, out_dir="snapshots"):
    os.makedirs(out_dir, exist_ok=True)
    # Convert BGR (OpenCV) to RGB
    img = Image.fromarray(bgr_frame[:, :, ::-1])
    name = f"{uuid.uuid4().hex}.jpg"
    path = os.path.join(out_dir, name)
    img.save(path, quality=90)
    return path
