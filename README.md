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


## Installation and Execution

### Prerequisites

Make sure the following software and tools are installed:

- Python 3.9+
- MySQL Server
- Ollama
- Git (only if cloning through Git)
- Webcam or video input source

### 1. Clone the Repository

```bash
git clone https://github.com/LAbhilashKumar/Visual-Intelligence.git
cd Visual-Intelligence
```

Alternatively, download the repository as a ZIP file from GitHub.

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Configure the Database

- Start your MySQL server.
- Create the surveillance database.
- Configure the database connection details in the application.
- Execute the database schema or initialization scripts.

### 4. Configure Ollama

Install Ollama and download the required language model:

```bash
ollama pull llama3.1:8b
```

Ensure Ollama is running before using the natural-language query functionality.

### 5. Run the Application

Start the application using its main Python entry point:

```bash
python detection.py
```

Replace the filename with the actual entry point in the repository.

**Note:** Database configuration, model weights, and input video sources must be configured before execution.

## Results

The Visual Intelligence system demonstrates the integration of computer vision, object tracking, machine learning, and natural-language processing in an intelligent surveillance framework.

### Key Outcomes

- **Human Detection:** Identifies people in video frames using YOLOv8.
- **Multi-Object Tracking:** Maintains tracking identities across consecutive frames using DeepSORT.
- **Movement Analysis:** Extracts trajectory-based features, including speed, direction changes, visible time, and movement distance.
- **Behavioral State Estimation:** Analyzes observable movement patterns using machine-learning techniques.
- **Anomaly Detection:** Applies Isolation Forest to identify movement patterns that deviate from learned or established patterns.
- **Event Storage:** Maintains surveillance-related event information in a MySQL database.
- **Natural-Language Retrieval:** Enables users to query stored surveillance events through an Ollama-powered language interface.

### System Capabilities

The system follows a structured processing pipeline:

**See → Detect → Track → Analyze → Store → Retrieve**

It aims to transform conventional video surveillance into an event-oriented system that can analyze observable movement patterns and retrieve previously stored surveillance information.

## Limitations

Despite its capabilities, the current implementation has certain limitations:

1. **Detection Accuracy:** Human detection performance depends on lighting conditions, camera quality, occlusion, and environmental factors.

2. **Tracking Consistency:** Tracking IDs may become inconsistent when individuals are temporarily occluded or leave and re-enter the camera view.

3. **Behavioral Estimation:** The system analyzes observable movement patterns and does not determine human intentions, emotions, or psychological states.

4. **Anomaly Detection:** Isolation Forest performance depends on the quality and representativeness of the data used to establish normal movement patterns.

5. **Dataset Dependency:** Model performance and generalization are influenced by the availability and diversity of training and testing data.

6. **Computational Requirements:** Real-time processing performance depends on hardware capabilities, video resolution, and model complexity.

7. **Natural-Language Retrieval:** Responses depend on the accuracy and completeness of stored event information and the language model's interpretation of user queries.

8. **Deployment Scope:** The current implementation is designed around its evaluated video sources and requires further testing before deployment across different surveillance environments.

### Future Improvements

- Improve tracking consistency in crowded and partially occluded environments.
- Expand and diversify the evaluation datasets.
- Optimize detection and tracking for improved real-time performance.
- Improve anomaly detection through additional behavioral features.
- Enhance natural-language querying and event retrieval.
- Evaluate the system across different camera environments.
