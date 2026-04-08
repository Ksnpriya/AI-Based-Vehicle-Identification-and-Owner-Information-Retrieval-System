import cv2
from ultralytics import YOLO

# 🔥 LOAD MODEL
model = YOLO("scripts/models/best.pt")

def detect_plate(image_path):
    results = model(image_path)

    boxes = results[0].boxes.xyxy.tolist()

    if len(boxes) == 0:
        return None, None

    x1, y1, x2, y2 = map(int, boxes[0])

    image = cv2.imread(image_path)

    # draw bounding box
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

    return image, (x1, y1, x2, y2)