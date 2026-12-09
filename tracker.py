from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Track people in the video
results = model.track(
    source="videos/people.mp4",
    show=True,
    save=True,
    classes=[0],
    conf=0.5,
    tracker="bytetrack.yaml"
)

print("Object tracking completed successfully!")