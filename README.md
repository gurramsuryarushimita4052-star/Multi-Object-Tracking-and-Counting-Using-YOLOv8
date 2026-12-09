# Multi-Object Tracking and Counting Using YOLOv8

## Project Overview
This project detects, tracks, and counts unique people in video files using YOLOv8, ByteTrack, and OpenCV.

It also provides a Streamlit web dashboard where users can upload videos, process them, view tracking results, and download the processed video.

## Features
- Person detection using YOLOv8.
- Multi-object tracking using ByteTrack.
- Unique person ID assignment.
- Automatic unique person counting.
- Bounding box visualization.
- Processed video generation.
- Interactive Streamlit dashboard.
- Downloadable output video.

## Technologies Used
- Python
- YOLOv8
- ByteTrack
- OpenCV
- Streamlit
- NumPy

## Project Structure

```text
Multi_Object_Tracking_Counting/
│
├── videos/
│   └── people.mp4
│
├── app.py
├── counter.py
├── main.py
├── tracker.py
├── yolov8n.pt
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL](https://github.com/gurramsuryarushimita4052-star/Multi-Object-Tracking-and-Counting-Using-YOLOv8)
```# Multi-Object Tracking and Counting Using YOLOv8

## Project Overview

This project detects, tracks, and counts unique people in video files using YOLOv8, ByteTrack, and OpenCV.

It also provides an interactive Streamlit web dashboard that allows users to upload videos, perform people tracking, view the results, and download the processed video.

## Features

- Person detection using YOLOv8.
- Multi-object tracking using ByteTrack.
- Tracking ID assignment.
- Automatic unique tracking ID counting.
- Bounding box visualization.
- Processed video generation.
- Interactive Streamlit dashboard.
- Video upload functionality.
- Downloadable processed video.

## Technologies Used

- Python
- YOLOv8
- ByteTrack
- OpenCV
- Streamlit
- NumPy

## Project Structure

```text
Multi_Object_Tracking_Counting/
│
├── models/
├── outputs/
├── reports/
├── screenshots/
├── videos/
│
├── app.py
├── counter.py
├── main.py
├── tracker.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/gurramsuryarushimita4052-star/Multi-Object-Tracking-and-Counting-Using-YOLOv8.git
```

### Step 2: Open the Project Folder

```bash
cd Multi-Object-Tracking-and-Counting-Using-YOLOv8
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

## Run the Project

### Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

Upload a video and click the Start People Tracking button to process it.

### Run the Tracking Program Directly

```bash
python counter.py
```

## How It Works

1. The user uploads a video file.
2. YOLOv8 detects people in each video frame.
3

Move into the project folder:

```bash
cd Multi_Object_Tracking_Counting
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

To run the Streamlit dashboard:

```bash
streamlit run app.py
```

To run the video tracking program:

```bash
python counter.py
```

## How It Works

1. Upload a video.
2. YOLOv8 detects people in each frame.
3. ByteTrack assigns tracking IDs.
4. The system stores unique tracking IDs.
5. OpenCV displays bounding boxes and the total count.
6. The processed video is saved and can be downloaded.

## Output

The system displays:
- Detected people.
- Tracking IDs.
- Total unique people count.
- Processed video.

## Future Enhancements
- Real-time CCTV camera integration.
- People counting across multiple entry and exit zones.
- Improved tracking accuracy.
- Analytics dashboard.

## Author
GURRAM SURYA RUSHIMITA
