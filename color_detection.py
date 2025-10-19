import cv2

# Open webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to HSV
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    height, width, _ = frame.shape

    # Center pixel
    cx, cy = width // 2, height // 2
    h, s, v = hsv_frame[cy, cx]
    b, g, r = frame[cy, cx]

    # Determine color name based on HSV
    if v < 40:
        color = "BLACK"
    elif s < 40 and v > 200:
        color = "WHITE"
    elif s < 40:
        color = "GRAY"
    else:
        if (h >= 0 and h < 5) or (h >= 170 and h <= 179):
            color = "RED"
        elif h >= 5 and h < 15:
            color = "DARK ORANGE"
        elif h >= 15 and h < 25:
            color = "ORANGE"
        elif h >= 25 and h < 35:
            color = "YELLOW"
        elif h >= 35 and h < 50:
            color = "LIME"
        elif h >= 50 and h < 70:
            color = "LIGHT GREEN"
        elif h >= 70 and h < 90:
            color = "GREEN"
        elif h >= 90 and h < 100:
            color = "TURQUOISE"
        elif h >= 100 and h < 115:
            color = "CYAN"
        elif h >= 115 and h < 130:
            color = "SKY BLUE"
        elif h >= 130 and h < 140:
            color = "BLUE"
        elif h >= 140 and h < 150:
            color = "VIOLET"
        elif h >= 150 and h < 160:
            color = "PURPLE"
        elif h >= 160 and h < 170:
            color = "PINK"
        else:
            color = "RED" 

    # Draw crosshair
    cv2.circle(frame, (cx, cy), 5, (25, 25, 25), 3)

    # Display text in detected color (with black outline)
    text_color = (int(b), int(g), int(r))
    cv2.putText(frame, color, (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 7)
    cv2.putText(frame, color, (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, text_color, 3)

    # Show HSV values for reference
    cv2.putText(frame, f"H:{h} S:{s} V:{v}", (10, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    # Display
    cv2.imshow("Frame", frame)

    # Exit on ESC
    if cv2.waitKey(1) == 27:
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
