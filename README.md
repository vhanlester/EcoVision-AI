# EcoVision AI - Smart Waste Detection System

EcoVision AI is a Python-based waste detection system that uses Artificial Intelligence and Computer Vision to identify different types of waste through a camera.

It uses a custom-trained YOLO model and OpenCV to detect objects and display results through a dashboard.

## Features

- Real-time waste detection
- 42 waste classification classes
- Object detection with confidence scores
- Waste category classification
- Detection history
- Dashboard displaying detection statistics

## Technologies Used

- Python
- YOLO (Ultralytics)
- OpenCV
- NumPy

## Requirements

- Windows computer
- Python installed
- Webcam or IP Webcam connection
- Trained model file (`best.pt`)

## Installation

1. Download or clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Download the trained model:

[Download EcoVision AI best.pt](https://drive.google.com/file/d/1QVfUGacPCXThbS8w3n_mlLTWvMseSk1j/view?usp=drive_link)

4. Place `best.pt` inside the main EcoVision AI project folder.

## Running the Application

Open PowerShell or Terminal inside the project folder and run:

```bash
python detect_objects.py
```

Make sure your camera is connected and the camera source is correctly configured.

## Project Structure

```text
EcoVision_AI/
├── best.pt
├── detect_objects.py
├── main.py
├── requirements.txt
├── eco_classes.txt
├── README.md
└── .gitignore
```

## Dataset and Model Attribution

The project uses the YOLO Waste Detection dataset from Roboflow Universe.

Dataset source:
https://universe.roboflow.com/projectverba/yolo-waste-detection

Please refer to the original dataset license and attribution information when redistributing this project or its trained model.

## Limitations

- Detection accuracy may vary depending on lighting, object appearance, camera quality, and background.
- Some waste types may be incorrectly classified.
- Predictions involving hazardous waste should always be manually checked.

## Project Purpose

EcoVision AI demonstrates how Artificial Intelligence and Computer Vision can support waste identification and encourage proper waste segregation.

---

**EcoVision AI - Smart Waste Detection System**
