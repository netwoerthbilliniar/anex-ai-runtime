import cv2
from ultralytics import YOLO
import time

print("===================================")
print("   VISION AGENT v1 (YOLO CORE)")
print("===================================")

# =========================
# LOAD MODEL
# =========================
print("[INFO] Loading YOLO model...")
model = YOLO("yolov8n.pt")  # lightweight fast model
print("[INFO] Model loaded")

# =========================
# CAMERA
# =========================
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("[ERROR] Camera not opened")
    exit()

print("[INFO] Camera started")

# =========================
# AGENT LOOP
# =========================
while True:
    ret, frame = cap.read()

    if not ret:
        print("[ERROR] Frame failed")
        break

    # =========================
    # INFERENCE
    # =========================
    results = model(frame, verbose=False)

    detected_objects = []

    # =========================
    # PARSE RESULTS
    # =========================
    for r in results:
        boxes = r.boxes

        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            label = model.names[cls]

            detected_objects.append({
                "object": label,
                "confidence": round(conf, 2),
                "bbox": [int(x1), int(y1), int(x2), int(y2)]
            })

            # draw box
            cv2.rectangle(frame,
                          (int(x1), int(y1)),
                          (int(x2), int(y2)),
                          (0, 255, 0), 2)

            cv2.putText(frame,
                        label,
                        (int(x1), int(y1) - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2)

    # =========================
    # AGENT OUTPUT
    # =========================
    print("\n[VISION FRAME]")
    print(detected_objects)

    # =========================
    # SHOW WINDOW
    # =========================
    cv2.imshow("Vision Agent v1", frame)

    # press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    time.sleep(0.05)

# =========================
# CLEANUP
# =========================
cap.release()
cv2.destroyAllWindows()

print("[INFO] Vision Agent stopped")
def make_agent_frame(frame_id, detections):
    objects = []

    for obj in detections:
        x1, y1, x2, y2 = obj["bbox"]
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        area = (x2 - x1) * (y2 - y1)

        objects.append({
            "name": obj["object"],
            "confidence": round(obj["confidence"], 2),
            "bbox": obj["bbox"],
            "center": [cx, cy],
            "area": round(area, 2)
        })

    names = [o["object"] for o in detections]

    summary = {
        "person_count": names.count("person"),
        "objects_detected": list(set(names)),
        "dominant_object": max(set(names), key=names.count) if names else None
    }

    actions = []

    if "person" in names:
        actions.append("TRACK_PERSON")
    if "chair" in names:
        actions.append("IGNORE_CHAIR")

    return {
        "frame_id": frame_id,
        "objects": objects,
        "scene_summary": summary,
        "agent_actions": actions
    }