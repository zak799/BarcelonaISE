from pathlib import Path
from time import monotonic

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

import event_states

router = APIRouter()

DASHBOARD_HTML = Path(__file__).with_name("dashboard.html")


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    return HTMLResponse(DASHBOARD_HTML.read_text(encoding="utf-8"))


@router.get("/dashboard-data")
def dashboard_data():
    now = monotonic()
    camera_online = now - event_states.latest_camera_update < 10
    active_fall = (
        event_states.fall_detected and now - event_states.fall_detection_time < 10
    )

    events = [
        {"id": event["id"], "time": event["time"]}
        for event in event_states.fall_events
    ]

    last_fall = events[0]["time"] if events else None

    return {
        "camera_online": camera_online,
        "fall_active": active_fall,
        "last_fall": last_fall,
        "events": events,
    }
