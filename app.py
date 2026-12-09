import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import os

# Page configuration
st.set_page_config(
    page_title="People Tracking Dashboard",
    page_icon="👥",
    layout="wide"
)

# Title
st.title("👥 Multi-Object Tracking and Counting")
st.write("Upload a video to detect, track, and count unique people.")

# Upload video
uploaded_file = st.file_uploader(
    "Upload your video",
    type=["mp4", "avi", "mov"]
)

if uploaded_file is not None:

    # Save uploaded video temporarily
    temp_input = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp4"
    )

    temp_input.write(uploaded_file.read())
    temp_input.close()

    st.success("Video uploaded successfully!")

    if st.button("Start People Tracking"):

        with st.spinner("Processing video..."):

            # Load YOLO model
            model = YOLO("yolov8n.pt")

            # Open uploaded video
            cap = cv2.VideoCapture(temp_input.name)

            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS)

            # Create output video
            temp_output = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp4"
            )
            temp_output.close()

            fourcc = cv2.VideoWriter_fourcc(*"mp4v")

            out = cv2.VideoWriter(
                temp_output.name,
                fourcc,
                fps,
                (width, height)
            )

            counted_ids = set()

            while cap.isOpened():

                ret, frame = cap.read()

                if not ret:
                    break

                results = model.track(
                    frame,
                    persist=True,
                    classes=[0],
                    conf=0.5,
                    tracker="bytetrack.yaml"
                )

                for result in results:

                    if result.boxes.id is not None:

                        ids = result.boxes.id.int().cpu().tolist()

                        for track_id in ids:
                            counted_ids.add(track_id)

                annotated_frame = results[0].plot()

                cv2.putText(
                    annotated_frame,
                    f"Unique People: {len(counted_ids)}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

                out.write(annotated_frame)

            cap.release()
            out.release()

        st.success("Video processing completed!")

        st.metric(
            "Total Unique People Detected",
            len(counted_ids)
        )

        # Display processed video
        st.subheader("Processed Video")

        with open(temp_output.name, "rb") as video_file:
            video_bytes = video_file.read()

        st.video(video_bytes)

        # Download output video
        st.download_button(
            label="Download Processed Video",
            data=video_bytes,
            file_name="output.mp4",
            mime="video/mp4"
        )

        # Cleanup
        os.remove(temp_input.name)
        os.remove(temp_output.name)