import mysql.connector
from datetime import datetime

# ==========================================
# MySQL Configuration
# ==========================================

HOST = "localhost"
USER = "root"
PASSWORD = "abhilash"
DATABASE = "surveillance_db"


# ==========================================
# Database Connection
# ==========================================

def get_connection():

    return mysql.connector.connect(

        host=HOST,

        user=USER,

        password=PASSWORD,

        database=DATABASE

    )


# ==========================================
# Check Connection
# ==========================================

def create_tables():

    try:

        conn = get_connection()

        conn.close()

        print("MySQL Connected Successfully.")

    except Exception as e:

        print("Database Connection Failed")

        print(e)


# ==========================================
# Save Event
# ==========================================

def save_event(event):
    print("SAVE_EVENT CALLED")
    print(event)
    conn = get_connection()

    cursor = conn.cursor()

    features = event.get("features", {})

    query = """
    INSERT INTO behavior_events(

        track_id,

        timestamp,

        behavior,

        prediction,

        score,

        confidence,

        visible_time,

        total_distance,

        avg_speed,

        stopped_time,

        direction_changes,

        area_covered,

        max_speed,

        mean_speed,

        speed_variance,

        path_efficiency,

        image_path,

        summary,

        processed

    )

    VALUES(

        %s,%s,%s,%s,%s,%s,

        %s,%s,%s,%s,%s,%s,

        %s,%s,%s,%s,

        %s,%s,%s

    )
    """

    values = (

        event["track_id"],

        datetime.now(),

        event["behavior"],

        event["prediction"],

        event["score"],

        event["confidence"],

        features.get("Visible_Time", 0),

        features.get("Total_Distance", 0),

        features.get("Average_Speed", 0),

        features.get("Stopped_Time", 0),

        features.get("Direction_Changes", 0),

        features.get("Area_Covered", 0),

        features.get("Max_Speed", 0),

        features.get("Mean_Speed", 0),

        features.get("Speed_Variance", 0),

        features.get("Path_Efficiency", 0),

        event.get("image_path", None),

        None,

        False

    )

    cursor.execute(
        query,
        values
    )

    conn.commit()

    cursor.close()

    conn.close()

    print(
        f"Event Saved -> Track ID {event['track_id']}"
    )


# ==========================================
# Fetch Unsummarized Events
# ==========================================

def get_pending_events():

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""

        SELECT *

        FROM behavior_events

        WHERE processed = FALSE

        ORDER BY timestamp ASC

    """)

    rows = cursor.fetchall()

    cursor.close()

    conn.close()

    return rows


# ==========================================
# Save LLM Summary
# ==========================================

def update_summary(event_id, summary):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

        UPDATE behavior_events

        SET

            summary=%s,

            processed=TRUE

        WHERE id=%s

    """, (

        summary,

        event_id

    ))

    conn.commit()

    cursor.close()

    conn.close()

    print(f"Summary Updated -> Event {event_id}")