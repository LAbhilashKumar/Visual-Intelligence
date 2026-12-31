import os
import cv2
from datetime import datetime

# ==========================================
# Folder
# ==========================================

SAVE_FOLDER = "captures/suspicious"

os.makedirs(
    SAVE_FOLDER,
    exist_ok=True
)


# ==========================================
# Capture Suspicious Person
# ==========================================

def capture_suspicious_image(
        frame,
        left,
        top,
        right,
        bottom,
        track_id
):

    # Crop person
    person_crop = frame[
        top:bottom,
        left:right
    ]

    # Safety check
    if person_crop.size == 0:
        return None

    # Unique filename
    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"track_{track_id}_{timestamp}.jpg"
    )

    filepath = os.path.join(
        SAVE_FOLDER,
        filename
    )

    # Save image
    cv2.imwrite(
        filepath,
        person_crop
    )

    print(
        f"Image Saved -> {filepath}"
    )

    return filepath