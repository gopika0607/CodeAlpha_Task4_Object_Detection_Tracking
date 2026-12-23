# CodeAlpha Task 4 - Object Detection and Tracking

## Project Overview
An object detection and tracking system using YOLO, OpenCV, and ByteTrack. It detects and tracks objects in video files with unique tracking IDs.

## Features
- Object detection using YOLO
- Bounding box visualization
- Object tracking using ByteTrack
- Unique tracking IDs
- Confidence score display
- Video file processing
- Real-time webcam support

## Technologies Used
- Python
- OpenCV
- YOLO11n
- Ultralytics
- ByteTrack

## How to Run
1. Install the required libraries:
   `pip install -r requirements.txt`
2. Place the input video inside the `videos` folder.
3. Update the video path in `config.py` if required.
4. Run the application:
   `python main.py`
5. Press Q to exit.

## Output
The processed video is saved in the `output` folder as `tracked_output.mp4`.