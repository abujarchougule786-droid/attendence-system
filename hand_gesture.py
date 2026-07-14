import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)

while True:
    success, img = cap.read()

    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)

        gesture = "Unknown"

        # Fist
        if fingers == [0, 0, 0, 0, 0]:
            gesture = "FIST"

        # One finger
        elif fingers == [0, 1, 0, 0, 0]:
            gesture = "POINTING"

        # Victory sign ✌
        elif fingers == [0, 1, 1, 0, 0]:
            gesture = "VICTORY"

        # Three fingers
        elif fingers == [0, 1, 1, 1, 0]:
            gesture = "THREE"

        # Four fingers
        elif fingers == [0, 1, 1, 1, 1]:
            gesture = "FOUR"

        # Open Palm
        elif fingers == [1, 1, 1, 1, 1]:
            gesture = "STOP"

        # Thumbs Up 👍
        elif fingers == [1, 0, 0, 0, 0]:
            gesture = "LIKE"

        # Rock Sign 🤘
        elif fingers == [1, 1, 0, 0, 1]:
            gesture = "ROCK"

        cv2.putText(img, gesture,
                    (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    2,
                    (0, 255, 0),
                    4)

        # Example actions
        if gesture == "LIKE":
            cv2.putText(img, "Action: Save File",
                        (50, 180),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0), 2)

        elif gesture == "STOP":
            cv2.putText(img, "Action: Pause",
                        (50, 180),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0), 2)

        elif gesture == "VICTORY":
            cv2.putText(img, "Action: Screenshot",
                        (50, 180),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0), 2)

    cv2.imshow("Gesture Actions", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()