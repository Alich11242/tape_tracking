import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower = np.array([0, 0, 200])
    upper = np.array([180, 40, 255])

    mask = cv2.inRange(hsv, lower, upper)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        c = max(contours, key=cv2.contourArea)

        x, y, w, h = cv2.boundingRect(c)

        cx = x + w // 2

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0,255,0), 2)
        cv2.circle(frame, (cx, y + h // 2), 5, (0,0,255), -1)

        if cx < 250:
            print("MOVE LEFT")
        elif cx > 390:
            print("MOVE RIGHT")
        else:
            print("MOVE FORWARD")

    cv2.imshow("Tape Tracking", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()