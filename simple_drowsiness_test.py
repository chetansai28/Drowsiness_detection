import cv2 as cv
import numpy as np
import winsound
import time

def main():
    """
    Simple drowsiness detection test that will definitely show the camera
    """
    print("Starting Simple Drowsiness Detection Test...")
    print("This should open a camera window and stay open!")
    
    # Load cascade classifiers
    face_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_eye.xml')
    
    # Initialize camera
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera!")
        return
    
    print("Camera opened successfully!")
    print("You should see a camera window now.")
    print("Press 'q' to quit, 't' to test alarm")
    
    frame_count = 0
    
    try:
        while True:
            # Capture frame
            ret, frame = cap.read()
            frame_count += 1
            
            if not ret:
                print("Can't receive frame!")
                break
            
            # Flip frame
            frame = cv.flip(frame, 1)
            
            # Convert to grayscale for detection
            gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            # Process each face
            for (x, y, w, h) in faces:
                # Draw blue rectangle around face
                cv.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                
                # Region of interest for face
                roi_gray = gray[y:y+h, x:x+w]
                roi_color = frame[y:y+h, x:x+w]
                
                # Detect eyes
                eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
                
                # Process eyes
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
                            cv.putText(frame, "EYES CLOSED!", (10, 30), 
                                     cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                            print(f"Frame {frame_count}: Eyes closed! EAR = {ear:.2f}")
                        else:
                            cv.putText(frame, "EYES OPEN", (10, 30), 
                                     cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Add frame counter
            cv.putText(frame, f"Frame: {frame_count}", (10, frame.shape[0] - 20), 
                      cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Add instructions
            cv.putText(frame, "Press 'q' to quit, 't' for alarm test", 
                      (10, frame.shape[0] - 5), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            # Show the frame
            cv.imshow('Drowsiness Test - Press q to quit', frame)
            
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
    
    finally:
        cap.release()
        cv.destroyAllWindows()
        print("Program ended.")

if __name__ == "__main__":
    main() 