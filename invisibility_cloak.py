import cv2
import numpy as np
import time

# Start Camera
cap = cv2.VideoCapture(0)

# Camera Warm-up
time.sleep(2)

print("Capturing Background... Please stay away from the camera.")

# Capture Background
for i in range(60):
    ret, background = cap.read()

background = np.flip(background, axis=1)

print("Background Captured!")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = np.flip(frame, axis=1)

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # -------- BLACK COLOR RANGE --------
    lower_black = np.array([0, 0, 0])
    upper_black = np.array([180, 255, 60])

    mask = cv2.inRange(hsv, lower_black, upper_black)

    # Remove Noise
    kernel = np.ones((3,3), np.uint8)

    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)

    mask_inv = cv2.bitwise_not(mask)

    # Background where black cloth exists
    background_part = cv2.bitwise_and(background, background, mask=mask)

    # Current frame without black cloth
    current_part = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Combine both
    final = cv2.add(background_part, current_part)

    cv2.putText(
        final,
        "AI Invisibility Cloak | Press Q to Exit",
        (10, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Invisibility Cloak", final)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()