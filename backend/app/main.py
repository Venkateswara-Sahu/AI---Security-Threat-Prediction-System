import threading, time, cv2
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .routes import health, incidents
from . import models
from .utils.video_stream import get_capture
from .utils.images import save_image
from .detection import detect_frame
# from .nlp_summary import summarize_incident
from .agent_service import generate_compliance_report
from .alerts import send_email, send_slack
from .config import settings

app = FastAPI(title="SafeSight AI", version="1.0.0")

# minimal CORS for the Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(incidents.router)

# Create tables if not exist (use Alembic for real migrations later)
Base.metadata.create_all(bind=engine)

_running = True

def detection_loop():
    try:
        cap = get_capture()
    except Exception as e:
        print(f"[SafeSight] Video source error: {e}")
        return

    last_alert_ts = 0.0
    try:
        while _running:
            ok, frame = cap.read()
            if not ok:
                time.sleep(0.2)
                continue

            violations = detect_frame(frame)
            for v in violations:
                path = save_image(frame)
                # summary, action = summarize_incident(v["label"], v["confidence"], source="camera-1")
                summary, action = generate_compliance_report(v["label"], v["confidence"], source="camera-1")
                # Persist incident
                db_gen = get_db()
                db: Session = next(db_gen)
                try:
                    inc = models.Incident(
                        label=v["label"], confidence=v["confidence"],
                        source="camera-1", image_path=path,
                        summary=summary, action=action
                    )
                    db.add(inc)
                    db.commit()
                finally:
                    try:
                        next(db_gen)
                    except StopIteration:
                        pass

                # Simple rate-limited alerts
                now = time.time()
                if now - last_alert_ts > 5:
                    msg = f"[SafeSight] {v['label']} ({v['confidence']:.2f}) at camera-1\n{summary}\nAction: {action}"
                    send_email("SafeSight Alert", msg)
                    send_slack(msg)
                    last_alert_ts = now

            time.sleep(0.03)
    finally:
        try:
            cap.release()
        except Exception:
            pass

@app.on_event("startup")
def start_detector():
    thread = threading.Thread(target=detection_loop, daemon=True)
    thread.start()

@app.get("/")
def root():
    return {"app": "SafeSight AI", "env": settings.APP_ENV}
