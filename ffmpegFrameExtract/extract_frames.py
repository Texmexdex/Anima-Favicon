import cv2
import os
import sys

# --- Configuration ---
# You can change these values
VIDEO_FILENAME = 'input_video.mp4'  # The video file to process
OUTPUT_FOLDER = 'output'     # Folder to save the extracted frames
FRAME_INTERVAL = 6                  # Extracts one frame every 5 frames
# ---------------------

def extract_frames(video_path=VIDEO_FILENAME, output_folder=OUTPUT_FOLDER, frame_interval=FRAME_INTERVAL):
    """
    Extracts frames from a video file at a specified interval and saves them
    as sequentially numbered PNG files.
    """
    # Verify the video file exists
    if not os.path.exists(video_path):
        print(f"Error: Video file not found at '{video_path}'")
        print("Please place your video file in the same directory as this script.")
        return # Changed from sys.exit(1) to allow GUI to continue

    # Create the output directory if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created directory: {output_folder}")

    # Open the video file for processing
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file '{video_path}'")
        return # Changed from sys.exit(1)

    frame_index = 0
    saved_frame_count = 1  # Start file naming from 1.png

    print(f"Starting frame extraction from '{video_path}'...")

    while True:
        # Read the next frame from the video
        ret, frame = cap.read()

        # If ret is False, it means we've reached the end of the video
        if not ret:
            break

        # Check if the current frame is one to be saved based on the interval
        if frame_index % frame_interval == 0:
            # Construct the output filename (e.g., output_frames/1.png)
            output_filename = os.path.join(output_folder, f"{saved_frame_count}.png")
            
            # Save the frame as a PNG file
            cv2.imwrite(output_filename, frame)
            # print(f"Saved {output_filename}") # Uncomment for verbose output
            
            saved_frame_count += 1
        
        frame_index += 1

    # Release the video capture object and clean up
    cap.release()
    
    print("\n--- Extraction Complete ---")
    print(f"Total frames processed: {frame_index}")
    print(f"Total frames saved: {saved_frame_count - 1} to '{output_folder}'")

if __name__ == "__main__":
    extract_frames()