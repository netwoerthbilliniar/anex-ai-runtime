import cv2
import time

def main():
    print("===================================")
    print(" OpenCV Camera Verification Test")
    print("===================================")

    # Camera index 0 = default webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Cannot open camera")
        return

    print("[INFO] Camera opened successfully")

    prev_time = time.time()

    while True:
        ret, frame = cap.read()

        if not ret:
            print("[ERROR] Failed to capture frame")
            break

        # FPS Calculation
        current_time = time.time()
        fps = 1 / (current_time - prev_time)
        prev_time = current_time

        # Display FPS
        cv2.putText(
            frame,
            f"FPS: {int(fps)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("OpenCV Camera Test", frame)

        # Press Q to exit
        key = cv2.waitKey(1)

        if key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    print("[INFO] Test completed successfully")

if __name__ == "__main__":
    main()