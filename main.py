import cv2
import os
import subprocess
import imageio_ffmpeg
from ultralytics import YOLO
from config import MODEL_NAME, VIDEO_SOURCE, OUTPUT_FOLDER, TRACKER_TYPE

def main():

    print("Loading YOLO model...")
    model = YOLO(MODEL_NAME)

    cap = cv2.VideoCapture(VIDEO_SOURCE, cv2.CAP_FFMPEG)

    if not cap.isOpened():
        print("Error: Cannot open input video!")
        return

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30.0

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    temp_path = os.path.join(OUTPUT_FOLDER, "tracked_temp.mp4")
    output_path = os.path.join(OUTPUT_FOLDER, "tracked_output.mp4")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(temp_path, fourcc, fps, (width, height))

    if not writer.isOpened():
        print("Error: Cannot create temporary video!")
        cap.release()
        return

    print("Object Detection and Tracking Started!")
    print("Total frames:", total_frames)

    frame_count = 0

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                break

            results = model.track(
                frame,
                persist=True,
                tracker=TRACKER_TYPE,
                conf=0.5,
                verbose=False
            )

            output_frame = results[0].plot()
            writer.write(output_frame)

            frame_count += 1

            if frame_count % 50 == 0:
                print(f"Processed {frame_count}/{total_frames} frames")

    finally:
        cap.release()
        writer.release()
        cv2.destroyAllWindows()

    print("Processing completed!")
    print("Frames processed:", frame_count)

    # Convert output to H.264 MP4
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    command = [
        ffmpeg,
        "-y",
        "-i", temp_path,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        output_path
    ]

    print("Converting output to H.264 MP4...")

    result = subprocess.run(command)

    if result.returncode == 0:
        os.remove(temp_path)
        print("H.264 conversion successful!")
        print("Final output saved at:", output_path)
    else:
        print("Conversion failed. Temporary output saved at:", temp_path)


if __name__ == "__main__":
    main()
