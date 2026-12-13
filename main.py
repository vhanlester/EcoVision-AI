
import cv2

# Initialize webcam
camera = cv2.VideoCapture(0)

# Check if webcam is working
if not camera.isOpened():
    print("Error: Cannot access webcam.")
    exit()

print("EcoVision AI Started!")
print("Press Q to close the camera.")

while True:

    # Capture frame from webcam
    ret, frame = camera.read()

    if not ret:
        print("Failed to capture image.")
        break

    # Display webcam feed
    cv2.imshow("EcoVision AI - Trash Detection", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release webcam
camera.release()
cv2.destroyAllWindows()

print("EcoVision AI Closed.")
