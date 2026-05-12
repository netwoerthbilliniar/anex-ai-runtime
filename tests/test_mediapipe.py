import cv2
import mediapipe as mp
import time

# =========================
# MediaPipe Setup
# =========================

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# =========================
# Camera Setup
# =========================

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("[ERROR] Camera not accessible")
    exit()

print("[INFO] Camera opened successfully")

prev_time = time.time()

# =========================
# Main Loop
# =========================

while True:

    success, frame = cap.read()

    if not success:
        print("[ERROR] Failed to capture frame")
        break

    # Flip for mirror effect
    frame = cv2.flip(frame, 1)

    # Convert BGR → RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hands
    results = hands.process(rgb_frame)

    # Draw landmarks
    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Example: Index fingertip
            index_tip = hand_landmarks.landmark[8]

            h, w, c = frame.shape

            cx = int(index_tip.x * w)
            cy = int(index_tip.y * h)

            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

            cv2.putText(
                frame,
                f"Index: ({cx}, {cy})",
                (cx + 10, cy - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                2
            )

    # FPS Calculation
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Display
    cv2.imshow("MediaPipe Hand Tracking Test", frame)

    # Exit
    key = cv2.waitKey(1)

    if key == ord('q'):
        break

# =========================
# Cleanup
# =========================

cap.release()
cv2.destroyAllWindows()

print("[INFO] MediaPipe test completed")