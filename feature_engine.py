import math


def update_visible_time(person, current_time):

    elapsed = int(
        current_time -
        person["start_time"]
    )

    person["visible_time"] = elapsed


def update_trajectory(person, cx, cy):

    person["trajectory"].append((cx, cy))


def update_direction(person):

    points = person["trajectory"]

    if len(points) < 5:
        return

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]

    width = max(xs) - min(xs)
    height = max(ys) - min(ys)

    person["area_covered"] = width * height

    prev_x, _ = points[-5]
    curr_x, _ = points[-1]

    dx = curr_x - prev_x

    threshold = 10

    direction = None

    if dx > threshold:
        direction = "Right"

    elif dx < -threshold:
        direction = "Left"

    if direction is not None:

        if direction != person["last_direction"]:

            person["direction_history"].append(direction)

            person["last_direction"] = direction

    person["direc_count"] = max(
        0,
        len(person["direction_history"]) - 1
    )


def update_speed(person, current_time):

    points = person["trajectory"]

    if len(points) < 2:
        return

    frame_time = (
        current_time -
        person["last_frame_time"]
    )

    person["last_frame_time"] = current_time

    x1, y1 = points[-2]
    x2, y2 = points[-1]

    distance = math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )

    filtered = distance if distance > 8 else 0

    person["speed_history"].append(filtered)

    person["total_distance"] += filtered

    if person["visible_time"] > 0:

        person["avg_speed"] = (
            person["total_distance"] /
            person["visible_time"]
        )

    if filtered == 0:

        person["is_stopped"] = True

        person["stopped_time"] += frame_time

    else:

        person["is_stopped"] = False

def get_feature_summary(person):

    return {

        "Visible_Time": person["visible_time"],

        "Total_Distance": round(
            person["total_distance"], 2
        ),

        "Average_Speed": round(
            person["avg_speed"], 2
        ),

        "Stopped_Time": round(
            person["stopped_time"], 2
        ),

        "Direction_Changes":
            person["direc_count"],

        "Area_Covered":
            person["area_covered"],

        "Entry_Time":
            person["entry_time"],

        "Last_Direction":
            person["last_direction"],

        "Direction_History":
            person["direction_history"]
    }