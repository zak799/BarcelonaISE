from collections import deque
from datetime import datetime
from time import monotonic

import event_states
from event_states import fall_events


import numpy as np

from config import (
    MAX_TRACK_AGE,
    MAX_TRACK_DISTANCE,
    FALL_CONFIRMATION_FRAMES,
    FALL_COOLDOWN,
)

tracks = {}
next_track_id = 0
last_fall_detection = 0


def update_tracks(detections):
    global next_track_id
    global last_fall_detection

    now = monotonic()

    for track_id in list(tracks):
        if now - tracks[track_id]["last_seen"] > MAX_TRACK_AGE:
            del tracks[track_id]

    candidates = []

    for track_id, track in tracks.items():
        for detection_index, detection in enumerate(detections):
            distance = np.hypot(
                detection["x"] - track["x"], detection["y"] - track["y"]
            )

            if distance <= MAX_TRACK_DISTANCE:
                candidates.append((distance, track_id, detection_index))

    candidates.sort()
    assigned_tracks = set()
    assigned_detections = set()

    for distance, track_id, detection_index in candidates:
        if track_id in assigned_tracks or detection_index in assigned_detections:
            continue

        detection = detections[detection_index]
        track = tracks[track_id]

        track["history"].append(
            {
                "time": now,
                "x": detection["x"],
                "y": detection["y"],
                "orientation": detection["orientation"],
            }
        )

        track["last_seen"] = now
        track["x"] = detection["x"]
        track["y"] = detection["y"]
        track["box"] = detection["box"]

        if detection["orientation"] == "upright":
            track["upright_seen"] = True
            track["horizontal_frames"] = 0
        elif track["upright_seen"]:
            track["horizontal_frames"] += 1

        assigned_tracks.add(track_id)
        assigned_detections.add(detection_index)

    for detection_index, detection in enumerate(detections):
        if detection_index in assigned_detections:
            continue

        track_id = next_track_id
        next_track_id += 1

        tracks[track_id] = {
            "history": deque(
                [
                    {
                        "time": now,
                        "x": detection["x"],
                        "y": detection["y"],
                        "orientation": detection["orientation"],
                    }
                ],
                maxlen=20,
            ),
            "last_seen": now,
            "x": detection["x"],
            "y": detection["y"],
            "box": detection["box"],
            "upright_seen": detection["orientation"] == "upright",
            "horizontal_frames": 0,
            "reported": False,
        }

    for track_id, track in tracks.items():
        if track["reported"] or not track["upright_seen"]:
            continue

        if track["horizontal_frames"] < FALL_CONFIRMATION_FRAMES:
            continue

        history = list(track["history"])

        upright_positions = [
            item for item in history if item["orientation"] == "upright"
        ]

        horizontal_positions = [
            item for item in history if item["orientation"] == "horizontal"
        ]

        if not upright_positions or not horizontal_positions:
            continue

        upright_position = upright_positions[-1]
        horizontal_position = horizontal_positions[-1]
        vertical_change = horizontal_position["y"] - upright_position["y"]

        if vertical_change < -40:
            continue

        if now - last_fall_detection < FALL_COOLDOWN:
            continue

        event_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        print(
            f"\nFALL DETECTED | Minifigure {track_id} | "
            f"Vertical movement: {vertical_change:.0f}px\n",
            flush=True,
        )

        fall_events.appendleft({"id": track_id, "time": event_time, "timestamp": now})

        last_fall_detection = now
        track["reported"] = True

        event_states.fall_detected = True
        event_states.fall_detection_time = now


# not my code. pieced together from multiple sources.
