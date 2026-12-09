from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Detect people and save the output video
results = model.predict(
    source="videos/people.mp4",
    save=True,
    conf=0.5,
    classes=[0]
)

print("Detection completed!")
print("Output video saved successfully!")