from ultralytics import YOLO
import cv2

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Open input video
cap = cv2.VideoCapture("videos/people.mp4")

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Create output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(
    "output.mp4",
    fourcc,
    fps,
    (width, height)
)

# Store unique person IDs
counted_ids = set()

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # Detect and track people
    results = model.track(
        frame,
        persist=True,
        classes=[0],
        conf=0.5,
        tracker="bytetrack.yaml"
    )

    # Process tracking results
    for result in results:

        if result.boxes.id is not None:

            ids = result.boxes.id.int().cpu().tolist()

            for track_id in ids:
                counted_ids.add(track_id)

    # Draw detection results
    annotated_frame = results[0].plot()

    # Display unique people count
    cv2.putText(
        annotated_frame,
        f"Unique People: {len(counted_ids)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Save processed frame
    out.write(annotated_frame)

    # Display video
    cv2.imshow("People Tracking and Counting", annotated_frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print("Unique people detected:", len(counted_ids))
print("Output video saved as output.mp4")