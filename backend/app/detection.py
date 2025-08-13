from ultralytics import YOLO

from .config import settings

# Load once at module import
_model = YOLO(settings.YOLO_MODEL)

# NOTE:
# For best results, use a custom PPE model that outputs classes such as
# "no_helmet", "no_vest", "no_gloves". With generic coco weights, these
# classes won't exist—so swap YOLO_MODEL to your PPE weights.

TARGET_CLASSES = {"no_helmet", "no_vest", "no_gloves"}

def detect_frame(frame_bgr):
    """
    Return list of dicts: {label, confidence, box} for violations in a frame.
    Requires a model trained to output 'no_helmet'/'no_vest'/'no_gloves'.
    """
    results = _model.predict(frame_bgr, verbose=False)
    out = []
    for r in results:
        for b in r.boxes:
            cls_name = r.names[int(b.cls.item())]
            if cls_name in TARGET_CLASSES:
                conf = float(b.conf.item())
                x1, y1, x2, y2 = map(int, b.xyxy[0].tolist())
                out.append({"label": cls_name, "confidence": conf, "box": (x1, y1, x2, y2)})
    return out
