# EcoVision AI - Smart Waste Detection System

EcoVision AI is a Python-based waste detection system that uses Artificial Intelligence and Computer Vision to identify different types of waste through a camera.

The system uses a custom-trained YOLO model and OpenCV to detect objects and display detection results through a dashboard.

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

## Project Requirements

- Windows computer
- Python installed
- Webcam or IP Webcam connection
- Trained model file (`best.pt`)

## Installation

1. Download or clone this repository.
2. Open the project folder in PowerShell or Terminal.
3. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

4. Make sure the trained model file `best.pt` is in the project folder.

## Running EcoVision AI

Run the following command:

```bash
python detect_objects.py
```

Make sure your camera is connected and the camera source is correctly configured in the Python file.

## Project Structure

```text
EcoVision_AI/
│
├── best.pt
├── detect_objects.py
├── main.py
├── requirements.txt
├── data.yaml
├── eco_classes.txt
├── README.md
└── .gitignore
```

## Dataset and Model

The project uses a custom-trained YOLO model based on the YOLO Waste Detection dataset from Roboflow Universe.

The original dataset is available here:

https://universe.roboflow.com/projectverba/yolo-waste-detection

Dataset attribution and licensing information should be retained when redistributing the dataset or derived materials.

## Limitations

- Detection accuracy may vary depending on lighting, object appearance, camera quality, and background.
- Some waste types may be incorrectly classified.
- The system's predictions should be manually checked, especially for hazardous waste.

## Project Purpose

EcoVision AI aims to demonstrate how Artificial Intelligence and Computer Vision can support waste identification and encourage proper waste segregation.

---

**EcoVision AI - Smart Waste Detection System**