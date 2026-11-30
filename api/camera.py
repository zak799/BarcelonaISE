from time import monotonic, sleep
from datetime import datetime

import cv2
import numpy as np
from fastapi import APIRouter, Header, HTTPException, Request
from fastapi.responses import StreamingResponse

from api.auth import authenticate
from camera.detection import detect_objects
from camera.tracking import tracks, update_tracks
from config import MAX_TRACK_AGE
from event_states import (
    camera_lock,
    frame_lock,
    latest_frame,
    latest_camera_update,
    fall_detected,
    fall_detection_time,
)
import event_states

router = APIRouter()


def generate_video():
    while True:
        with frame_lock:
            frame = (
                event_states.latest_frame.copy()
                if event_states.latest_frame is not None
                else None
            )

        if frame is None:
            sleep(0.1)
            continue

        success, encoded = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])

        if not success:
            sleep(0.05)
            continue

        yield (
            b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + encoded.tobytes() + b"\r\n"
        )

        sleep(0.05)


@router.get("/video_feed")
def video_feed():
    return StreamingResponse(
        generate_video(), media_type="multipart/x-mixed-replace; boundary=frame"
    )


@router.post("/camera")
async def receive_camera(request: Request, x_api_key: str = Header(...)):
    authenticate(x_api_key)
    image_data = await request.body()

    if not image_data or len(image_data) > 2_000_000:
        raise HTTPException(status_code=400, detail="Invalid image data")

    encoded = np.frombuffer(image_data, dtype=np.uint8)
    frame = cv2.imdecode(encoded, cv2.IMREAD_COLOR)

    if frame is None:
        raise HTTPException(status_code=400, detail="Could not decode camera frame")

    frame = cv2.resize(frame, (640, 480), interpolation=cv2.INTER_AREA)

    with camera_lock:
        detections = detect_objects(frame)
        update_tracks(detections)
        display_frame = frame.copy()

        for track_id, track in tracks.items():
            if monotonic() - track["last_seen"] > MAX_TRACK_AGE:
                continue

            x, y, width, height = track["box"]
            colour = (0, 0, 255) if track["reported"] else (0, 255, 0)

            cv2.rectangle(display_frame, (x, y), (x + width, y + height), colour, 2)

            cv2.putText(
                display_frame,
                f"Minifigure {track_id}",
                (x, max(y - 8, 15)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                colour,
                1,
            )

        if (
            event_states.fall_detected
            and monotonic() - event_states.fall_detection_time < 10
        ):
            cv2.putText(
                display_frame,
                "FALL DETECTED",
                (15, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3,
            )
        else:
            event_states.fall_detected = False

        cv2.putText(
            display_frame,
            f"Candidates: {len(detections)}",
            (15, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
        )

        cv2.putText(
            display_frame,
            datetime.now().strftime("%H:%M:%S"),
            (15, 460),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1,
        )

        with frame_lock:
            event_states.latest_frame = display_frame
            event_states.latest_camera_update = monotonic()

    return {"status": "processed", "candidates": len(detections)}
