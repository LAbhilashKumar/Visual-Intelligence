# Visual-Intelligence
<!-- An intelligent surveillance system with real-time human tracking, behavioral state estimation, anomaly detection and event-based memory. -->

### A Surveillance System with Visual Understanding and Memory

Visual Intelligence is an AI-powered intelligent surveillance system designed to perform real-time human detection, multi-object tracking, behavioral state estimation, anomaly detection, and event-based memory.

Unlike traditional surveillance systems that simply record video, this system extracts meaningful information from visual data, analyzes observed movement patterns, and stores events for later retrieval through natural-language queries.

## Key Features

- **Real-Time Human Detection:** Detects people in live video streams using YOLOv8.
- **Multi-Object Tracking:** Tracks individuals across video frames using DeepSORT.
- **Behavioral State Estimation:** Analyzes observable movement patterns and trajectory-based features.
- **Anomaly Detection:** Uses Isolation Forest to identify unusual movement patterns.
- **Behavior Prediction:** Uses Random Forest for supervised classification, where applicable.
- **Event-Based Memory:** Stores detected events and associated information in MySQL.
- **Natural-Language Interaction:** Uses Ollama to query and retrieve information from stored surveillance events.

## System Architecture

Video Input → YOLOv8 Detection → DeepSORT Tracking → Feature Engineering → Behavioral Analysis → Database Storage → Natural-Language Query Interface

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Object Detection | YOLOv8 |
| Object Tracking | DeepSORT |
| Machine Learning | Isolation Forest, Random Forest |
| Database | MySQL |
| Language Model | Ollama, Llama 3.1 |
| Data Processing | Pandas, NumPy |
| Computer Vision | OpenCV |

## How It Works

1. The system receives video input.
2. YOLOv8 detects humans in each frame.
3. DeepSORT assigns and maintains tracking IDs.
4. Feature engineering extracts movement-related information, including trajectory, speed, direction changes, and visible time.
5. Machine-learning models analyze movement patterns.
6. Relevant surveillance events are stored in MySQL.
7. Ollama enables users to retrieve stored event information using natural-language queries.

## Project Objective

To develop an intelligent surveillance framework that goes beyond basic object detection by combining computer vision, multi-object tracking, machine learning, and language-model-based event retrieval.

## Project Status

Developed as part of an M.Sc. academic project.



## System Architecture

The Visual Intelligence system follows a modular architecture integrating computer vision, multi-object tracking, machine learning, database management, and natural-language interaction.

```mermaid
flowchart TD
    A["Video Input<br/>Live Camera / Video Stream"]
    B["YOLOv8<br/>Human Detection"]
    C["DeepSORT<br/>Multi-Object Tracking"]
    D["Feature Engineering<br/>Trajectory, Speed, Direction,<br/>Visible Time"]
    
    E["Random Forest<br/>Behavioral State Prediction"]
    F["Isolation Forest<br/>Anomaly Detection"]
    
    G["Event Processing<br/>Prediction & Event Information"]
    H[("MySQL<br/>Surveillance Database")]
    I["Ollama - Llama 3.1<br/>Natural Language Processing"]
    J["User Query<br/>Event Retrieval"]
    K["Response<br/>Stored Event Information"]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    G --> H
    H <--> I
    J --> I
    I --> K
```




