import csv
import os

CSV_FILE = "cafeteria_dataset.csv"


def save_to_csv(track_id, person):

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "Track_ID",
                "Entry_Time",
                "Visible_Time",
                "Total_Distance",
                "Average_Speed",
                "Stopped_Time",
                "Direction_Changes",
                "Direction_History",
                "Last_Direction",
                "Area_Covered"
            ])

        writer.writerow([

            track_id,

            person["entry_time"],

            round(person["visible_time"], 2),

            round(person["total_distance"], 2),

            round(person["avg_speed"], 2),

            round(person["stopped_time"], 2),

            person["direc_count"],

            " -> ".join(person["direction_history"]),

            person["last_direction"],

            person["area_covered"]

        ])