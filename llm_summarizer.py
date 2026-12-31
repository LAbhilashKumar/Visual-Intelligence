# import mysql.connector
# import ollama
# import json
# from datetime import datetime, timedelta
#
# # =====================================================
# # Configuration
# # =====================================================
#
# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",
#     "password": "abhilash",
#     "database": "surveillance_db"
# }
#
# OLLAMA_MODEL = "surveillance-assistant"
#
# # =====================================================
# # Database Connection
# # =====================================================
#
# def get_connection():
#
#     return mysql.connector.connect(
#         host=DB_CONFIG["host"],
#         user=DB_CONFIG["user"],
#         password=DB_CONFIG["password"],
#         database=DB_CONFIG["database"]
#     )
#
# # =====================================================
# # Fetch Events
# # =====================================================
#
# def fetch_events(sql, values=None):
#
#     conn = get_connection()
#
#     cursor = conn.cursor(dictionary=True)
#
#     if values is None:
#         cursor.execute(sql)
#
#     else:
#         cursor.execute(sql, values)
#
#     rows = cursor.fetchall()
#
#     cursor.close()
#
#     conn.close()
#
#     return rows
#
# # =====================================================
# # Build Human Observations
# # =====================================================
#
# def build_observations(event):
#
#     return {
#
#         "Track_ID": event.get("track_id"),
#
#         "Behaviour": event.get("behavior"),
#
#         "Prediction": event.get("prediction"),
#
#         "Visible_Time": event.get("visible_time", 0),
#
#         "Stopped_Time": event.get("stopped_time", 0),
#
#         "Total_Distance": event.get("total_distance", 0),
#
#         "Average_Speed": event.get("avg_speed", 0),
#
#         "Direction_Changes": event.get("direction_changes", 0),
#
#         "Area_Covered": event.get("area_covered", 0),
#
#         "Max_Speed": event.get("max_speed", 0),
#
#         "Mean_Speed": event.get("mean_speed", 0),
#
#         "Speed_Variance": event.get("speed_variance", 0),
#
#         "Path_Efficiency": event.get("path_efficiency", 0),
#
#         "Image_Path": event.get("image_path")
#
#     }
#
# # =====================================================
# # Build Prompt
# # =====================================================
#
# def build_prompt(user_query, events):
#
#     prompt = f"""
# You are a surveillance explanation assistant.
#
# The user asked:
#
# "{user_query}"
#
# You are given structured surveillance event data.
#
# Your task is to explain WHY the behaviour was classified this way.
#
# Rules:
#
# - Never invent facts.
# - Never guess intent.
# - Never mention AI, Machine Learning, anomaly score or confidence.
# - Do not change numbers.
#
# For each person provide:
#
# 1. Track ID
#
# 2. Behaviour Classification
#
# 3. Explanation:
# Explain why the classification was given based on movement evidence.
#
# 4. Evidence:
# Mention:
# - visible time
# - stopping duration
# - direction changes
# - speed information
# - distance travelled
# - path efficiency if available
#
# Do NOT just describe movement.
#
# Bad:
# "The person travelled 67 meters."
#
# Good:
# "The person was classified as normal because they moved continuously with no direction changes and showed consistent movement."
#
# If Behaviour is "Anomalous Behaviour", describe it as suspicious behaviour.
#
# If Behaviour is "Normal Behaviour", explain why the movement appears normal.
#
# If Image_Path exists:
# "A cropped image of this person is available."
#
# Events:
#
# """
#
#
#     if len(events) == 0:
#
#         prompt += "No matching events."
#
#         return prompt
#
#
#     for i, event in enumerate(events, start=1):
#
#         observations = build_observations(event)
#
#         prompt += f"\nEvent {i}\n"
#
#         prompt += json.dumps(
#             observations,
#             indent=4
#         )
#
#         prompt += "\n"
#
#
#     return prompt
#
# # =====================================================
# # Generate Summary
# # =====================================================
#
# def generate_summary(prompt):
#
#     response = ollama.chat(
#
#         model=OLLAMA_MODEL,
#
#         messages=[
#
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#
#         ]
#
#     )
#
#     return response["message"]["content"]
#
#
# def clean_json(text):
#
#     text = text.strip()
#
#     # Remove markdown formatting
#     if text.startswith("```"):
#
#         text = text.replace("```json", "")
#
#         text = text.replace("```", "")
#
#     return text.strip()
#
# # =====================================================
# # Understand User Query
# # =====================================================
#
# def understand_query(user_query):
#
#     prompt = f"""
#
# You convert surveillance questions into JSON.
#
# Return ONLY valid JSON.
#
# Available intents:
#
# recent_suspicious
# recent_normal
# recent_events
# latest_event
#
#
# Available time windows:
#
# last_10_minutes
# last_30_minutes
# last_1_hour
# today
# all
#
#
# Output format:
#
# {{
#     "intent":"",
#     "time_window":"",
#     "limit":10
# }}
#
#
# Examples:
#
#
# User:
# Show suspicious activity.
#
# Output:
#
# {{
#     "intent":"recent_suspicious",
#     "time_window":"all",
#     "limit":10
# }}
#
#
# User:
# What happened recently?
#
# Output:
#
# {{
#     "intent":"recent_events",
#     "time_window":"last_30_minutes",
#     "limit":20
# }}
#
#
# User:
# Was there any activity?
#
# Output:
#
# {{
#     "intent":"recent_events",
#     "time_window":"all",
#     "limit":10
# }}
#
#
# User:
# Show latest activity.
#
# Output:
#
# {{
#     "intent":"latest_event",
#     "time_window":"all",
#     "limit":1
# }}
#
#
# User Question:
#
# {user_query}
#
# """
#
#
#     response = ollama.chat(
#
#         model=OLLAMA_MODEL,
#
#         format="json",
#
#         messages=[
#
#             {
#                 "role":"user",
#                 "content":prompt
#             }
#
#         ]
#
#     )
#
#
#     text = response["message"]["content"]
#
#
#     print("\nOLLAMA RESPONSE:")
#     print(text)
#
#
#     text = clean_json(text)
#
#
#     return json.loads(text)
#
# # =====================================================
# # Build SQL
# # =====================================================
#
# def build_sql(intent):
#
#     sql = "SELECT * FROM behavior_events"
#
#     conditions = []
#
#     values = []
#
#     if intent["intent"] == "recent_suspicious":
#
#         conditions.append("prediction = -1")
#
#     elif intent["intent"] == "recent_normal":
#
#         conditions.append("prediction = 1")
#
#     now = datetime.now()
#
#     if intent["time_window"] == "last_10_minutes":
#
#         start = now - timedelta(minutes=10)
#
#         conditions.append("timestamp >= %s")
#
#         values.append(start)
#
#     elif intent["time_window"] == "last_30_minutes":
#
#         start = now - timedelta(minutes=30)
#
#         conditions.append("timestamp >= %s")
#
#         values.append(start)
#
#     elif intent["time_window"] == "last_1_hour":
#
#         start = now - timedelta(hours=1)
#
#         conditions.append("timestamp >= %s")
#
#         values.append(start)
#
#     elif intent["time_window"] == "today":
#
#         start = datetime.combine(
#             now.date(),
#             datetime.min.time()
#         )
#
#         conditions.append("timestamp >= %s")
#
#         values.append(start)
#
#     if len(conditions):
#
#         sql += " WHERE " + " AND ".join(conditions)
#
#     sql += " ORDER BY timestamp DESC"
#
#     sql += f" LIMIT {intent['limit']}"
#
#     return sql, values
#
# # =====================================================
# # Interactive Assistant
# # =====================================================
#
# def run_assistant():
#
#     print()
#
#     print("="*60)
#
#     print(" Visual Intelligence Scene Understanding ")
#
#     print("="*60)
#
#     print()
#
#     print("Ask anything about the surveillance scene.")
#
#     print()
#
#     print("Type 'exit' to quit.")
#
#     print()
#
#     while True:
#
#         question = input("You : ")
#
#         if question.lower() == "exit":
#
#             break
#
#         try:
#
#             intent = understand_query(question)
#
#             sql, values = build_sql(intent)
#
#             events = fetch_events(sql, values)
#
#             prompt = build_prompt(question, events)
#
#             summary = generate_summary(prompt)
#
#             print()
#
#             print("Assistant:")
#
#             print()
#
#             print(summary)
#
#             print()
#
#         except Exception as e:
#
#             print()
#
#             print("Error")
#
#             print(e)
#
#             print()
#
# # =====================================================
# # Run
# # =====================================================
#
# if __name__ == "__main__":
#
#     run_assistant()
















import mysql.connector
import ollama
import json
from datetime import datetime, timedelta


# =====================================================
# Configuration
# =====================================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "abhilash",
    "database": "surveillance_db"
}

OLLAMA_MODEL = "surveillance-assistant"


# =====================================================
# Database Connection
# =====================================================

def get_connection():

    return mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )


# =====================================================
# Fetch Events
# =====================================================

def fetch_events(sql, values=None):

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    if values:
        cursor.execute(sql, values)
    else:
        cursor.execute(sql)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows


# =====================================================
# Build Human Observations
# =====================================================

def build_observations(event):


    prediction = event.get("prediction")


    # Convert ML prediction into human label

    if prediction == -1:

        behaviour = "Suspicious Behaviour"

    elif prediction == 1:

        behaviour = "Normal Behaviour"

    else:

        behaviour = event.get("behavior", "Unknown Behaviour")



    return {


        "Track_ID":
            event.get("track_id"),


        "Behaviour":
            behaviour,


        "Visible_Time_seconds":
            event.get("visible_time", 0),


        "Stopped_Time_seconds":
            event.get("stopped_time", 0),


        "Total_Distance_meters":
            event.get("total_distance", 0),


        "Average_Speed_kmh":
            event.get("avg_speed", 0),


        "Maximum_Speed_kmh":
            event.get("max_speed", 0),


        "Mean_Speed_kmh":
            event.get("mean_speed", 0),


        "Direction_Changes":
            event.get("direction_changes", 0),


        "Area_Covered":
            event.get("area_covered", 0),


        "Path_Efficiency":
            event.get("path_efficiency", 0),


        "Image_Path":
            event.get("image_path")

    }



# =====================================================
# Build Prompt
# =====================================================

def build_prompt(user_query, events):


    prompt = f"""

You are an Explainable Surveillance Assistant.

User Question:

"{user_query}"


Your task:

Convert the supplied surveillance data into a human understandable explanation.

You are NOT writing a simple activity report.

You must explain WHY the person received the behaviour classification.


Rules:

- Use ONLY the provided information.
- Never invent events.
- Never assume intention.
- Never mention AI, Machine Learning, model, anomaly score or confidence.
- Do not modify numerical values.


For every person provide:


1. Track ID


2. Behaviour Classification


3. Explanation:

Explain why this classification was given using movement evidence.

Example:

Wrong:
"The person walked 100 meters."

Correct:
"The person was classified as normal because the person moved continuously and showed no repeated direction changes."


4. Evidence:

Include relevant observations:

- visible duration
- stopping duration
- direction changes
- speed pattern
- distance travelled
- path efficiency if available


For suspicious behaviour:

Explain unusual movement patterns.

For normal behaviour:

Explain why the movement does not show unusual patterns.


If Image_Path exists:

End with:
"A cropped image of this person is available."


Surveillance Events:

"""


    if len(events) == 0:

        prompt += "\nNo matching events."

        return prompt



    for i, event in enumerate(events, start=1):

        observations = build_observations(event)


        prompt += f"\n\nEvent {i}\n"


        prompt += json.dumps(
            observations,
            indent=4
        )


    return prompt



# =====================================================
# Generate Summary
# =====================================================

def generate_summary(prompt):


    response = ollama.chat(

        model=OLLAMA_MODEL,

        messages=[

            {
                "role": "user",
                "content": prompt
            }

        ]

    )


    return response["message"]["content"]



# =====================================================
# Clean JSON
# =====================================================

def clean_json(text):

    text = text.strip()


    if text.startswith("```"):

        text = text.replace("```json", "")
        text = text.replace("```", "")


    return text.strip()



# =====================================================
# Understand User Query
# =====================================================

def understand_query(user_query):


    prompt = f"""

Convert surveillance questions into JSON.

Return ONLY valid JSON.


Available intents:

recent_suspicious
recent_normal
recent_events
latest_event


Available time:

last_10_minutes
last_30_minutes
last_1_hour
today
all


Format:

{{
"intent":"",
"time_window":"",
"limit":10
}}



Examples:


User:
Show suspicious activity.


Output:

{{
"intent":"recent_suspicious",
"time_window":"all",
"limit":10
}}



User:
Show latest activity.


Output:

{{
"intent":"latest_event",
"time_window":"all",
"limit":1
}}



Question:

{user_query}

"""


    response = ollama.chat(

        model=OLLAMA_MODEL,

        format="json",

        messages=[

            {
                "role":"user",
                "content":prompt
            }

        ]

    )


    text = response["message"]["content"]


    text = clean_json(text)


    return json.loads(text)



# =====================================================
# Build SQL
# =====================================================

def build_sql(intent):


    sql = "SELECT * FROM behavior_events"


    conditions = []

    values = []


    if intent["intent"] == "recent_suspicious":

        conditions.append(
            "prediction = -1"
        )


    elif intent["intent"] == "recent_normal":

        conditions.append(
            "prediction = 1"
        )



    now = datetime.now()



    if intent["time_window"] == "last_10_minutes":

        start = now - timedelta(minutes=10)

        conditions.append(
            "timestamp >= %s"
        )

        values.append(start)



    elif intent["time_window"] == "last_30_minutes":

        start = now - timedelta(minutes=30)

        conditions.append(
            "timestamp >= %s"
        )

        values.append(start)



    elif intent["time_window"] == "last_1_hour":

        start = now - timedelta(hours=1)

        conditions.append(
            "timestamp >= %s"
        )

        values.append(start)



    elif intent["time_window"] == "today":

        start = datetime.combine(
            now.date(),
            datetime.min.time()
        )

        conditions.append(
            "timestamp >= %s"
        )

        values.append(start)



    if conditions:

        sql += " WHERE " + " AND ".join(conditions)



    sql += " ORDER BY timestamp DESC"


    sql += f" LIMIT {intent['limit']}"


    return sql, values



# =====================================================
# Interactive Assistant
# =====================================================

def run_assistant():


    print()

    print("="*60)

    print(" Visual Intelligence Scene Understanding ")

    print("="*60)

    print()

    print("Ask anything about the surveillance scene.")

    print("Type 'exit' to quit.")

    print()



    while True:


        question = input("You : ")



        if question.lower() == "exit":

            break



        try:


            intent = understand_query(question)


            sql, values = build_sql(intent)


            events = fetch_events(
                sql,
                values
            )


            prompt = build_prompt(
                question,
                events
            )


            summary = generate_summary(
                prompt
            )


            print()

            print("Assistant:")

            print()

            print(summary)

            print()



        except Exception as e:


            print()

            print("Error:")

            print(e)

            print()



# =====================================================
# Run
# =====================================================

if __name__ == "__main__":

    run_assistant()