import cv2 as cv
import numpy as np
import winsound
import time
import os

def main():
    """
    Force visible drowsiness detection with debugging
    """
    print("Starting Force Visible Drowsiness Detection...")
    print("This will force the camera window to be visible!")
    
    # Set environment variable to force OpenCV to use a specific backend
    os.environ['OPENCV_VIDEOIO_PRIORITY_MSMF'] = '0'
    
    # Load cascade classifiers
    face_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_eye.xml')
    
    # Initialize camera
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera!")
        return
    
    print("Camera opened successfully!")
    print("Setting camera properties...")
    
    # Set camera properties
    cap.set(cv.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv.CAP_PROP_FPS, 30)
    
    # Test alarm first
    print("Testing alarm sound...")
    winsound.Beep(2500, 1000)
    print("Alarm test complete!")
    
    print("Starting video capture loop...")
    print("You should see a camera window now!")
    print("Press 'q' to quit, 't' to test alarm")
    
    frame_count = 0
    closed_eyes_counter = 0
    
    try:
        while True:
            # Capture frame
            ret, frame = cap.read()
            frame_count += 1
            
            if not ret:
                print(f"Can't receive frame at count {frame_count}!")
                break
            
            print(f"Processing frame {frame_count}...")
            
            # Flip frame
            frame = cv.flip(frame, 1)
            
            # Convert to grayscale for detection
            gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) > 0:
                print(f"Frame {frame_count}: Found {len(faces)} face(s)")
            
            # Process each face
            for (x, y, w, h) in faces:
                # Draw blue rectangle around face
                cv.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                
                # Region of interest for face
                roi_gray = gray[y:y+h, x:x+w]
                roi_color = frame[y:y+h, x:x+w]
                
                # Detect eyes
                eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
                
                if len(eyes) > 0:
                    print(f"Frame {frame_count}: Found {len(eyes)} eye(s)")
                else:
                    print(f"Frame {frame_count}: No eyes detected!")
                
                # Process eyes
                closed_eyes_detected = False
                
                # If no eyes are detected, treat as closed eyes
                if len(eyes) == 0:
                    closed_eyes_detected = True
                    closed_eyes_counter += 1
                    print(f"Frame {frame_count}: No eyes detected - treating as CLOSED EYES!")
                    # Trigger alarm
                    winsound.Beep(2500, 500)
                else:
                    # Process detected eyes
                    for (ex, ey, ew, eh) in eyes:
                        # Draw green rectangle around eye
                        cv.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
                        
                        # Calculate eye aspect ratio
                        if ew > 0 and eh > 0:
                            ear = eh / ew
                            cv.putText(roi_color, f"EAR: {ear:.2f}", 
                                      (ex, ey-10), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
                            
                            # Check if eyes are closed (EAR < 0.3)
                            if ear < 0.3:
                                closed_eyes_detected = True
                                closed_eyes_counter += 1
                                print(f"Frame {frame_count}: Eyes closed! EAR = {ear:.2f}")
                                # Trigger alarm
                                winsound.Beep(2500, 500)
                            else:
                                closed_eyes_counter = 0
                
                # Display prominent message if eyes are closed
                if closed_eyes_detected:
                    # Large red background rectangle
                    cv.rectangle(frame, (0, 0), (frame.shape[1], 100), (0, 0, 255), -1)
                    
                    # Large white text
                    cv.putText(frame, "EYES CLOSED!", (50, 60), 
                              cv.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
                    
                    # Counter
                    cv.putText(frame, f"Closed for {closed_eyes_counter} frames", (50, 90), 
                              cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                else:
                    # Green background for open eyes
                    cv.rectangle(frame, (0, 0), (frame.shape[1], 100), (0, 255, 0), -1)
                    cv.putText(frame, "EYES OPEN", (50, 60), 
                              cv.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
            
            # Add frame counter
            cv.putText(frame, f"Frame: {frame_count}", (10, frame.shape[0] - 20), 
                      cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Add instructions
            cv.putText(frame, "Press 'q' to quit, 't' for alarm test", 
                      (10, frame.shape[0] - 5), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            # Show the frame
            cv.imshow('Drowsiness Detection - Press q to quit', frame)
            
            # Force window to be visible
            cv.setWindowProperty('Drowsiness Detection - Press q to quit', cv.WND_PROP_TOPMOST, 1)
            
            # Handle key presses
            key = cv.waitKey(1) & 0xFF
            if key == ord('q'):
                print("Quitting...")
                break
            elif key == ord('t'):
                print("Testing alarm...")
                winsound.Beep(2500, 1000)
                print("Alarm test complete!")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        cap.release()
        cv.destroyAllWindows()
        print("Program ended.")

if __name__ == "__main__":
    main() 