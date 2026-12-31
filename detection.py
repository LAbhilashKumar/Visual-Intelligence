from image_captures import capture_suspicious_image
from event_store import (
    create_tables,
    save_event
)

import cv2
import time

from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

from feature_engine import (
    update_visible_time,
    update_trajectory,
    update_direction,
    update_speed
)
from ml_model import predict_behavior

# from ml_model import predict_behavior


# =====================================================
# YOLO
# =====================================================

model = YOLO("yolov8s.pt")

tracker = DeepSort(
    max_age=5,
    n_init=2,
    nms_max_overlap=0.7,
    max_cosine_distance=0.3,
    nn_budget=500,
    max_iou_distance=0.7
)

video = cv2.VideoCapture(1)
create_tables()
person_data = {}
active_ids = set()

# =====================================================
# MAIN LOOP
# =====================================================

while True:

    ret, frame = video.read()

    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    results = model(
        frame,
        classes=0,
        conf=0.5,
        imgsz=416,
        verbose=False
    )

    detections = []

    for r in results:

        for box in r.boxes:
            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            conf = float(box.conf[0])

            detections.append([
                [x1, y1, x2 - x1, y2 - y1],
                conf,
                0
            ])

    tracks = tracker.update_tracks(
        detections,
        frame=frame
    )

    current_time = time.time()
    current_ids = set()

    # =====================================================
    # TRACK EACH PERSON
    # =====================================================

    for track in tracks:

        if not track.is_confirmed():
            continue

        track_id = track.track_id
        current_ids.add(track_id)

        # -----------------------------------------
        # NEW PERSON
        # -----------------------------------------

        if track_id not in person_data:
            person_data[track_id] = {
                "track_id":track_id,
                "start_time": current_time,

                "visible_time": 0,

                "entry_time": time.strftime(
                    "%I:%M %p",
                    time.localtime()
                ),

                "trajectory": [],

                "last_direction": None,

                "direction_history": [],

                "direc_count": 0,

                "total_distance": 0.0,

                "avg_speed": 0.0,

                "stopped_time": 0.0,

                "is_stopped": False,

                "last_frame_time": current_time,

                "area_covered": 0,
                "was_suspicious": False,
                "speed_history": [],
                "last_prediction_time": current_time,

                "last_bbox": None,
                "last_frame": None,
                "image_path": None,
                "prediction": None,
                "behavior": "Analysing...",
                "score": None,
                "confidence": None,
                "features": {},
            }

        # -----------------------------------------
        # Bounding Box
        # result = predict_behavior(
        #     track_id,
        #     person_data[track_id]
        # -----------------------------------------

        l, t, r, b = map(
            int,
            track.to_ltrb()
        )
        person_data[track_id]["last_bbox"] = (l, t, r, b)
        person_data[track_id]["last_frame"] = frame.copy()

        cx = (l + r) // 2
        cy = (t + b) // 2

        # -----------------------------------------
        # Feature Updates
        # -----------------------------------------

        update_visible_time(
            person_data[track_id],
            current_time
        )

        update_trajectory(
            person_data[track_id],
            cx,
            cy
        )

        update_direction(
            person_data[track_id]
        )

        update_speed(
            person_data[track_id],
            current_time
        )

        elapsed_time = person_data[track_id]["visible_time"]

        # -----------------------------------------
        # Prediction every 2 sec
        # -----------------------------------------

        if (
                current_time - person_data[track_id]["last_prediction_time"] >= 2
                and person_data[track_id]["visible_time"] >= 3
        ):
            result = predict_behavior(
                track_id,
                person_data[track_id]
            )

            person_data[track_id]["prediction"] = result["prediction"]

            person_data[track_id]["behavior"] = result["behavior"]

            person_data[track_id]["score"] = result["score"]

            person_data[track_id]["confidence"] = result["confidence"]

            person_data[track_id]["features"] = result["features"]

            person_data[track_id]["last_prediction_time"] = current_time

            if result["prediction"] == -1:
                person_data[track_id]["was_suspicious"] = True

        # -----------------------------------------
        # Draw Box
        # -----------------------------------------

        cv2.rectangle(
            frame,
            (l, t),
            (r, b),
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            f"ID {track_id}",
            (l, t - 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            f"{elapsed_time} sec",
            (l, t - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

    # =====================================================
    # PERSON LEFT
    # =====================================================

    disappeared_ids = active_ids - current_ids

    for missing_id in disappeared_ids:

        person = person_data[missing_id]

        # -----------------------------------------
        # Save image if person was ever suspicious
        # -----------------------------------------

        if (
                person["was_suspicious"]
                and person["last_frame"] is not None
                and person["last_bbox"] is not None
        ):
            l, t, r, b = person["last_bbox"]

            image_path = capture_suspicious_image(
                person["last_frame"],
                l,
                t,
                r,
                b,
                missing_id
            )

            person["image_path"] = image_path

        # -----------------------------------------
        # Save event only if prediction exists
        # -----------------------------------------

        if person["prediction"] is not None:
            save_event(person)

        # -----------------------------------------
        # Print Summary
        # -----------------------------------------

        print("\n===================================")
        print(f"Track ID : {missing_id}")

        print(f"Behaviour : {person['behavior']}")

        print(f"Visible Time : {person['visible_time']} sec")

        print(f"Stopped Time : {person['stopped_time']:.2f} sec")

        print(f"Average Speed : {person['avg_speed']:.2f}")

        print(f"Total Distance : {person['total_distance']:.2f}")

        print(f"Direction Changes : {person['direc_count']}")

        print(f"Area Covered : {person['area_covered']}")

        print(f"Entry Time : {person['entry_time']}")

        if person["image_path"]:
            print(f"Captured Image : {person['image_path']}")

        print("===================================\n")

        del person_data[missing_id]

    active_ids = current_ids

    # =====================================================
    # SHOW
    # =====================================================

    cv2.imshow(
        "Live Surveillance",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("a"):
        break

video.release()
cv2.destroyAllWindows()
