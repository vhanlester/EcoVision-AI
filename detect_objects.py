
import cv2
import numpy as np
import csv
import os
import time

from datetime import datetime
from collections import deque
from ultralytics import YOLO

# =====================================
# ECOVISION AI - SMART WASTE SYSTEM
# DIAGNOSTIC VERSION WITHOUT TRACKING
# =====================================

print("Loading EcoVision AI...")

model = YOLO("best.pt")

print("Model loaded successfully!")
print("Number of classes:", len(model.names))

# =====================================
# CAMERA SETTINGS
# =====================================

CAMERA_SOURCE = "http://192.168.1.36:8080/video"

# For a USB webcam, use:
# CAMERA_SOURCE = 0

camera = cv2.VideoCapture(CAMERA_SOURCE)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not camera.isOpened():
    print("ERROR: Cannot access camera.")
    raise SystemExit

CAM_WIDTH = 800
CAM_HEIGHT = 600
PANEL_WIDTH = 400

CONFIDENCE = 0.20

# =====================================
# DETECTION HISTORY
# =====================================

HISTORY_FILE = "detection_history.csv"

recent_history = deque(maxlen=4)

last_logged = {}

LOG_COOLDOWN = 5

total_detections = 0

# =====================================
# WASTE CATEGORIES
# =====================================

waste_categories = {

    "Aluminum can": (
        "RECYCLABLE",
        "Recycle if clean and empty.",
        (0, 200, 0)
    ),

    "Aluminum caps": (
        "RECYCLABLE",
        "Recycle if accepted locally.",
        (0, 200, 0)
    ),

    "Cardboard": (
        "RECYCLABLE",
        "Keep clean and dry.",
        (0, 200, 0)
    ),

    "Glass bottle": (
        "RECYCLABLE",
        "Clean and separate from other waste.",
        (0, 200, 0)
    ),

    "Paper": (
        "RECYCLABLE",
        "Recycle if clean and dry.",
        (0, 200, 0)
    ),

    "Paper bag": (
        "RECYCLABLE",
        "Recycle if clean and dry.",
        (0, 200, 0)
    ),

    "Plastic bottle": (
        "RECYCLABLE",
        "Clean and check local recycling rules.",
        (0, 200, 0)
    ),

    "Plastic caps": (
        "RECYCLABLE",
        "Check local recycling rules.",
        (0, 200, 0)
    ),

    "Tin": (
        "RECYCLABLE",
        "Clean and check local recycling rules.",
        (0, 200, 0)
    ),

    "Scrap metal": (
        "RECYCLABLE",
        "Send to an appropriate recycling facility.",
        (0, 200, 0)
    ),

    "Organic": (
        "BIODEGRADABLE",
        "Suitable organic waste may be composted.",
        (0, 200, 0)
    ),

    "Wood": (
        "BIODEGRADABLE",
        "Untreated wood may be composted or reused.",
        (0, 200, 0)
    ),

    "Cellulose": (
        "BIODEGRADABLE",
        "Check material condition before composting.",
        (0, 200, 0)
    ),

    "Plastic bag": (
        "NON-BIODEGRADABLE",
        "Use an appropriate plastic waste collection point.",
        (0, 165, 255)
    ),

    "Plastic cup": (
        "NON-BIODEGRADABLE",
        "Check local plastic disposal rules.",
        (0, 165, 255)
    ),

    "Plastic toys": (
        "NON-BIODEGRADABLE",
        "Reuse or check recycling options.",
        (0, 165, 255)
    ),

    "Plastic canister": (
        "NON-BIODEGRADABLE",
        "Check local recycling rules.",
        (0, 165, 255)
    ),

    "Combined plastic": (
        "NON-BIODEGRADABLE",
        "Mixed materials may need special processing.",
        (0, 165, 255)
    ),

    "Stretch film": (
        "NON-BIODEGRADABLE",
        "Check available plastic collection programs.",
        (0, 165, 255)
    ),

    "Zip plastic bag": (
        "NON-BIODEGRADABLE",
        "Check local plastic disposal rules.",
        (0, 165, 255)
    ),

    "Aerosols": (
        "HAZARDOUS / SPECIAL HANDLING",
        "Do not puncture. Follow local disposal guidance.",
        (0, 0, 255)
    ),

    "Electronics": (
        "HAZARDOUS / E-WASTE",
        "Reuse functional devices or take discarded electronics to an authorized e-waste collection point.",
        (0, 0, 255)
    ),

    "Container for household chemicals": (
        "HAZARDOUS / SPECIAL HANDLING",
        "Follow the product label and local disposal guidance.",
        (0, 0, 255)
    ),
}

category_names = [
    "RECYCLABLE",
    "BIODEGRADABLE",
    "NON-BIODEGRADABLE",
    "HAZARDOUS / E-WASTE",
    "HAZARDOUS / SPECIAL HANDLING",
    "NEEDS REVIEW"
]

category_counts = {
    name: 0 for name in category_names
}

# =====================================
# LOAD HISTORY
# =====================================

def load_history():

    global total_detections

    if not os.path.exists(HISTORY_FILE):
        return

    try:

        with open(
            HISTORY_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                category = row.get("category", "")

                total_detections += 1

                if category in category_counts:
                    category_counts[category] += 1

                recent_history.append({
                    "timestamp": row.get("timestamp", ""),
                    "object": row.get("object", ""),
                    "category": category,
                    "confidence": float(
                        row.get("confidence", 0)
                    )
                })

        print("Previous detection history loaded!")

    except (OSError, ValueError, csv.Error) as error:

        print("History loading error:", error)


load_history()

# =====================================
# SAVE DETECTION
# =====================================

def save_detection(
    object_name,
    category,
    confidence,
    recommendation
):

    global total_detections

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    record = {
        "timestamp": timestamp,
        "object": object_name,
        "category": category,
        "confidence": round(confidence, 4),
        "recommendation": recommendation
    }

    file_exists = os.path.exists(HISTORY_FILE)

    try:

        with open(
            HISTORY_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "timestamp",
                    "object",
                    "category",
                    "confidence",
                    "recommendation"
                ]
            )

            if not file_exists or os.path.getsize(HISTORY_FILE) == 0:
                writer.writeheader()

            writer.writerow(record)

        total_detections += 1

        if category in category_counts:
            category_counts[category] += 1

        recent_history.append(record)

        print(
            f"NEW RECORD: {object_name} | "
            f"{category} | {confidence * 100:.1f}%"
        )

        print("Recommendation:", recommendation)

    except OSError as error:

        print("Could not save detection:", error)


# =====================================
# PREVENT REPEATED RECORDS
# =====================================

def process_detection(
    object_name,
    category,
    confidence,
    recommendation
):

    current_time = time.time()

    last_time = last_logged.get(object_name, 0)

    if current_time - last_time >= LOG_COOLDOWN:

        last_logged[object_name] = current_time

        save_detection(
            object_name,
            category,
            confidence,
            recommendation
        )


# =====================================
# DRAW TEXT
# =====================================

def draw_text(
    image,
    text,
    position,
    size=0.6,
    color=(255, 255, 255),
    thickness=1
):

    cv2.putText(
        image,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        size,
        color,
        thickness,
        cv2.LINE_AA
    )


# =====================================
# DASHBOARD
# =====================================

def create_dashboard(frame, detections):

    dashboard = np.zeros(
        (
            CAM_HEIGHT,
            CAM_WIDTH + PANEL_WIDTH,
            3
        ),
        dtype=np.uint8
    )

    dashboard[:] = (25, 30, 25)

    dashboard[0:CAM_HEIGHT, 0:CAM_WIDTH] = frame

    panel_x = CAM_WIDTH

    cv2.rectangle(
        dashboard,
        (panel_x, 0),
        (CAM_WIDTH + PANEL_WIDTH, CAM_HEIGHT),
        (30, 38, 30),
        -1
    )

    # HEADER

    draw_text(
        dashboard,
        "ECOVISION AI",
        (panel_x + 25, 40),
        0.9,
        (80, 220, 120),
        2
    )

    draw_text(
        dashboard,
        "SMART WASTE SEGREGATION",
        (panel_x + 25, 70),
        0.4,
        (200, 200, 200)
    )

    cv2.line(
        dashboard,
        (panel_x + 20, 90),
        (panel_x + 380, 90),
        (80, 120, 80),
        1
    )

    # LIVE DETECTION

    draw_text(
        dashboard,
        "LIVE DETECTION",
        (panel_x + 25, 125),
        0.55,
        (80, 220, 120),
        1
    )

    draw_text(
        dashboard,
        f"Objects in current frame: {len(detections)}",
        (panel_x + 25, 155),
        0.45
    )

    draw_text(
        dashboard,
        f"TOTAL RECORDED: {total_detections}",
        (panel_x + 25, 185),
        0.55,
        (80, 220, 120),
        2
    )

    # CATEGORY STATISTICS

    draw_text(
        dashboard,
        "WASTE CATEGORY STATISTICS",
        (panel_x + 25, 230),
        0.5,
        (80, 220, 120),
        1
    )

    y = 260

    for category in category_names:

        draw_text(
            dashboard,
            category,
            (panel_x + 25, y),
            0.34
        )

        draw_text(
            dashboard,
            str(category_counts[category]),
            (panel_x + 345, y),
            0.45,
            (80, 220, 120),
            2
        )

        y += 27

    cv2.line(
        dashboard,
        (panel_x + 20, 430),
        (panel_x + 380, 430),
        (80, 120, 80),
        1
    )

    # RECENT HISTORY

    draw_text(
        dashboard,
        "RECENT DETECTION HISTORY",
        (panel_x + 25, 465),
        0.45,
        (80, 220, 120),
        1
    )

    if recent_history:

        y = 495

        for item in reversed(recent_history):

            history_text = (
                f"{item['object'][:16]} | "
                f"{item['category'][:12]} "
                f"{item['confidence'] * 100:.0f}%"
            )

            draw_text(
                dashboard,
                history_text,
                (panel_x + 25, y),
                0.32,
                (230, 230, 230)
            )

            y += 23

    else:

        draw_text(
            dashboard,
            "No records yet.",
            (panel_x + 25, 500),
            0.4,
            (180, 180, 180)
        )

    return dashboard


# =====================================
# MAIN DETECTION SYSTEM
# =====================================

print("--------------------------------")
print("CUSTOM YOLO MODEL LOADED")
print("DETECTION MODE: YOLO PREDICT")
print("TRACKING: DISABLED FOR TESTING")
print("PRESS Q TO EXIT")
print("--------------------------------")

try:

    while True:

        ret, frame = camera.read()

        if not ret:

            print("Camera error. Check your IP Webcam connection.")
            break

        frame = cv2.resize(
            frame,
            (CAM_WIDTH, CAM_HEIGHT)
        )

        # YOLO DETECTION WITHOUT TRACKING

        results = model.predict(
            frame,
            conf=CONFIDENCE,
            verbose=False
        )

        detections = []

        for result in results:

            boxes = result.boxes

            if boxes is None:
                continue

            for box in boxes:

                class_id = int(box.cls[0])

                confidence = float(box.conf[0])

                object_name = model.names[class_id]

                information = waste_categories.get(
                    object_name,
                    (
                        "NEEDS REVIEW",
                        "Disposal category requires verification.",
                        (0, 165, 255)
                    )
                )

                category = information[0]
                recommendation = information[1]
                color = information[2]

                print(
                    f"Detected: {object_name} | "
                    f"Confidence: {confidence:.2f}"
                )

                process_detection(
                    object_name,
                    category,
                    confidence,
                    recommendation
                )

                detections.append({
                    "object": object_name,
                    "category": category,
                    "confidence": confidence,
                    "recommendation": recommendation
                })

                # BOUNDING BOX

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    color,
                    2
                )

                label = (
                    f"{object_name} "
                    f"{confidence * 100:.1f}%"
                )

                draw_text(
                    frame,
                    label,
                    (x1, max(y1 - 10, 20)),
                    0.55,
                    color,
                    2
                )

        # DASHBOARD

        dashboard = create_dashboard(
            frame,
            detections
        )

        cv2.imshow(
            "EcoVision AI - Smart Waste System",
            dashboard
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    camera.release()
    cv2.destroyAllWindows()

    print("--------------------------------")
    print("ECOVISION AI STOPPED")
    print("Total recorded detections:", total_detections)
    print("Detection history:", HISTORY_FILE)
    print("--------------------------------")
