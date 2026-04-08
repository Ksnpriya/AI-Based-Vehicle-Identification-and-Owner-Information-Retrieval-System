from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="data/dataset/data.yaml",
    epochs=5,
    imgsz=640
)