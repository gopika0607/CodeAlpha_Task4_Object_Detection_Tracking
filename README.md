# Object Detection and Tracking using YOLO

## Project Overview
This project implements real-time object detection and tracking using YOLO and OpenCV. It detects multiple objects in video footage and assigns tracking IDs to follow their movement across frames.

## Features
- Object detection using YOLO11n
- Object tracking using ByteTrack
- Video-based object detection
- Bounding boxes and tracking IDs
- Processed video saved in MP4 format
- H.264 video encoding for compatibility

## Technologies Used
- Python
- OpenCV
- Ultralytics YOLO11
- ByteTrack
- FFmpeg

## Project Structure
```text
CodeAlpha_Task4_Object_Detection_Tracking/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── yolo11n.pt
├── videos/
├── output/
└── utils/
    ├── __init__.py
    ├── detector.py
    └── tracker.py
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/gopika0607/CodeAlpha_Task4_Object_Detection_Tracking.git
```

2. Navigate to the project folder:
```bash
cd CodeAlpha_Task4_Object_Detection_Tracking
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Run

1. Place your input video inside the `videos` folder.
2. Update the video path in `config.py`.
3. Run the project:
```bash
python main.py
```

4. The processed video will be saved in the `output` folder as `tracked_output.mp4`.

## Project Result
- Successfully processed 741 video frames.
- Detected and tracked objects using YOLO11n and ByteTrack.
- Generated the final output video in H.264 MP4 format.

## Author
CodeAlpha Internship – Task 4

**Object Detection and Tracking**
