from ultralytics import YOLO
from .config import settings

# Load once at module import
# This will now load the ppe_yolov8.pt model you downloaded
_model = YOLO(settings.YOLO_MODEL)

# Use the exact class names for violations from the new PPE model
TARGET_CLASSES = {"NO-Hardhat", "NO-Safety Vest", "NO-Mask"}

def detect_frame(frame_bgr):
    """
    Return list of dicts: {label, confidence, box} for violations in a frame.
    This function now works with the custom PPE model.
    """
    results = _model.predict(frame_bgr, verbose=False)
    out = []
    for r in results:
        for b in r.boxes:
            cls_name = r.names[int(b.cls.item())]

            # Check if the detected object is one of the violations we are looking for
            if cls_name in TARGET_CLASSES:
                conf = float(b.conf.item())
                x1, y1, x2, y2 = map(int, b.xyxy[0].tolist())

                # Convert the model's output label into a consistent internal label
                # This ensures our GenAI agent gets a predictable input.
                clean_label = "unknown_violation"
                if cls_name == "NO-Hardhat":
                    clean_label = "no_helmet"
                elif cls_name == "NO-Safety Vest":
                    clean_label = "no_vest"
                elif cls_name == "NO-Mask":
                    clean_label = "no_mask"

                out.append({"label": clean_label, "confidence": conf, "box": (x1, y1, x2, y2)})
    return out