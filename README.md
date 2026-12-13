# EcoVision AI - Smart Waste Detection System

EcoVision AI is a Python-based waste detection system that uses Artificial Intelligence (AI) and Computer Vision to identify different types of waste through a camera.

It uses a custom-trained YOLO model and OpenCV to detect waste objects, classify them, and display results through a real-time dashboard.

## Features

- Real-time waste detection
- 42 waste classification classes
- Custom-trained YOLO model
- Object detection with confidence scores
- Waste category classification
- Automatic detection history
- Detection statistics dashboard
- Waste disposal recommendations
- Webcam and IP Webcam support

## Technologies Used

- Python
- YOLO (Ultralytics)
- OpenCV
- NumPy
- PyTorch

## Requirements

Before running EcoVision AI, make sure you have:

- Windows computer
- Python 3.10 or later
- Webcam or USB camera
- Internet connection for downloading dependencies and the trained model
- `best.pt` trained model file

## Installation

### 1. Download the Project

Download the repository from GitHub:

https://github.com/vhanlester/EcoVision-AI

Extract the ZIP file into your preferred folder.

### 2. Install Required Libraries

Open PowerShell or Command Prompt inside the project folder.

Run:

```bash
pip install -r requirements.txt
```

Alternatively, install the libraries manually:

```bash
pip install ultralytics opencv-python numpy
```

### 3. Download the Trained Model

Download the trained YOLO model here:

[Download EcoVision AI - best.pt](https://drive.google.com/file/d/1QVfUGacPCXThbS8w3n_mlLTWvMseSk1j/view?usp=drive_link)

After downloading, place `best.pt` inside the main EcoVision AI project folder.

**Important:** The application needs this model file to perform waste detection.

### 4. Configure the Camera

Open `detect_objects.py` and find:

```python
CAMERA_SOURCE = 0
```

For a built-in or USB webcam, keep the value at `0`.

For IP Webcam, replace it with your phone's camera stream URL:

```python
CAMERA_SOURCE = "http://YOUR-PHONE-IP:8080/video"
```

Make sure your phone and computer are connected to the same Wi-Fi network when using IP Webcam.

## Running the Application

Open PowerShell or Command Prompt inside the project folder.

Run:

```bash
python detect_objects.py
```

The EcoVision AI dashboard should open and display the live camera feed and detection statistics.

To close the application, press **Q**.

## Project Structure

```text
EcoVision_AI/
│
├── detect_objects.py
├── main.py
├── best.pt
├── requirements.txt
├── eco_classes.txt
├── README.md
├── README.roboflow.txt
├── README.dataset.txt
└── .gitignore
```

The `best.pt` file must be downloaded separately from Google Drive.

## Detection Categories

EcoVision AI organizes detected waste into these categories:

- RECYCLABLE
- BIODEGRADABLE
- NON-BIODEGRADABLE
- HAZARDOUS / E-WASTE
- HAZARDOUS / SPECIAL HANDLING
- NEEDS REVIEW

Disposal recommendations are provided based on the detected object.

These classifications are general guidance. Always follow local waste disposal rules.

## Dataset and Model Attribution

This project uses the YOLO Waste Detection dataset from Roboflow Universe.

Original dataset:

https://universe.roboflow.com/projectverba/yolo-waste-detection

Dataset license: CC BY 4.0.

Please follow the original dataset license and attribution requirements when redistributing the dataset or trained model.

## Limitations

- Detection accuracy may vary depending on lighting, camera quality, object appearance, and background.
- Some waste types may be incorrectly classified.
- Similar-looking objects may be confused by the model.
- Disposal recommendations may not apply to every local waste management system.
- Hazardous waste classifications must be verified before disposal.

## Project Purpose

EcoVision AI demonstrates how Artificial Intelligence and Computer Vision can help identify waste materials and encourage proper waste segregation.

---

**EcoVision AI - Smart Waste Detection System**
