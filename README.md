# Multi-Object Tracking and Counting Using YOLOv8

## Project Overview

This project detects, tracks, and counts people in video files using YOLOv8, ByteTrack, and OpenCV.

It also provides an interactive Streamlit web dashboard that allows users to upload videos, perform people tracking, view results, and download processed videos.

## Features

- Person detection using YOLOv8.
- Multi-object tracking using ByteTrack.
- Tracking ID assignment.
- Unique tracking ID counting.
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
Multi-Object-Tracking-and-Counting-Using-YOLOv8/
│
├── models/
├── reports/
├── screenshots/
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

The dashboard will open in your browser.

Upload a video and click the Start People Tracking button to process it.

### Run the Tracking Program

```bash
python counter.py
```

## How It Works

1. The user uploads a video.
2. YOLOv8 detects people in each video frame.
3. ByteTrack assigns tracking IDs to detected people.
4. The system stores unique tracking IDs.
5. OpenCV draws bounding boxes and tracking information.
6. The system calculates the number of unique tracking IDs observed.
7. The processed video is generated.
8. Users can view and download the processed video.

## Output

The system displays:

- Detected people.
- Tracking IDs.
- Total unique tracking IDs.
- Processed video with bounding boxes.
- Video download option.

##
