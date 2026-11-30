import cv2
import numpy as np

from config import (
    MIN_CONTOUR_AREA,
    MIN_BOX_AREA,
    MAX_BOX_AREA,
    MIN_BOX_WIDTH,
    MAX_BOX_WIDTH,
    MIN_BOX_HEIGHT,
    MAX_BOX_HEIGHT,
    MIN_SOLIDITY,
    MIN_EXTENT,
)

background = cv2.createBackgroundSubtractorMOG2(
    history=300, varThreshold=32, detectShadows=False
)

camera_frame_count = 0


def detect_objects(frame):
    global camera_frame_count

    camera_frame_count += 1
    mask = background.apply(frame)

    if camera_frame_count < 30:
        return []

    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    detections = []

    for contour in contours:
        contour_area = cv2.contourArea(contour)

        if contour_area < MIN_CONTOUR_AREA:
            continue

        x, y, width, height = cv2.boundingRect(contour)
        box_area = width * height

        if not MIN_BOX_WIDTH <= width <= MAX_BOX_WIDTH:
            continue

        if not MIN_BOX_HEIGHT <= height <= MAX_BOX_HEIGHT:
            continue

        if not MIN_BOX_AREA <= box_area <= MAX_BOX_AREA:
            continue

        aspect_ratio = height / max(width, 1)

        if aspect_ratio >= 1.2:
            orientation = "upright"
        elif aspect_ratio <= 0.83:
            orientation = "horizontal"
        else:
            continue

        hull = cv2.convexHull(contour)
        hull_area = cv2.contourArea(hull)

        if hull_area <= 0:
            continue

        solidity = contour_area / hull_area
        extent = contour_area / box_area

        if solidity < MIN_SOLIDITY or extent < MIN_EXTENT:
            continue

        detections.append(
            {
                "x": x + width // 2,
                "y": y + height // 2,
                "box": (x, y, width, height),
                "orientation": orientation,
                "aspect_ratio": aspect_ratio,
            }
        )

    return detections


# not my code. pieced together from multiple sources.
