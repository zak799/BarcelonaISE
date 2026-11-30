from collections import deque
from threading import Lock

latest_sensor_data = {
    "motion": False,
    "event": "Waiting for Raspberry Pi...",
    "timestamp": None,
}

latest_frame = None
latest_camera_update = 0
fall_detected = False
fall_detection_time = 0
fall_events = deque(maxlen=50)

sensor_lock = Lock()
camera_lock = Lock()
frame_lock = Lock()
playback_lock = Lock()
vosk_lock = Lock()
llm_lock = Lock()
