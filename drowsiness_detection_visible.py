import cv2 as cv
import numpy as np
import winsound
import time

def load_cascade_classifiers():
    """
    Load the pre-trained cascade classifiers for face and eye detection
    """
    try:
        # Load face cascade classifier
        face_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')
        if face_cascade.empty():
            print("Error: Could not load face cascade classifier")
            return None, None
        
        # Load eye cascade classifier
        eye_cascade = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_eye.xml')
        if eye_cascade.empty():
            print("Error: Could not load eye cascade classifier")
            return face_cascade, None
        
        print("✓ Successfully loaded cascade classifiers")
        return face_cascade, eye_cascade
        
    except Exception as e:
        print(f"Error loading cascade classifiers: {e}")
        return None, None

def detect_drowsiness(frame, face_cascade, eye_cascade):
    """
    Detect drowsiness using eye aspect ratio
    """
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    drowsy_detected = False
    face_detected = False
    eyes_detected = 0
    ear_values = []
    
    for (x, y, w, h) in faces:
        face_detected = True
        # Draw rectangle around face
        cv.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        
        # Region of interest for face
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        
        # Detect eyes
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
        eyes_detected = len(eyes)
        
        if len(eyes) >= 2:
            # Sort eyes by x-coordinate (left to right)
            eyes = sorted(eyes, key=lambda x: x[0])
            
            # Process first two eyes (left and right)
            for i, (ex, ey, ew, eh) in enumerate(eyes[:2]):
                # Draw rectangle around eye
                cv.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
                
                # Calculate eye aspect ratio for this eye
                if ew > 0 and eh > 0:
                    ear = eh / ew
                    ear_values.append(ear)
                    
                    # Display EAR value on each eye
                    cv.putText(roi_color, f"EAR: {ear:.2f}", 
                              (ex, ey-10), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
                    
                    # Threshold for drowsiness (adjust as needed)
                    threshold = 0.3
                    
                    if ear < threshold:
                        drowsy_detected = True
                        cv.putText(frame, "DROWSY!", (10, 30), 
                                 cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    return drowsy_detected, face_detected, eyes_detected, ear_values

def test_alarm():
    """
    Test the alarm sound to make sure it works
    """
    print("Testing alarm sound...")
    try:
        winsound.Beep(2500, 1000)  # 2500 Hz for 1 second
        print("✓ Alarm sound test successful!")
        return True
    except Exception as e:
        print(f"✗ Alarm sound test failed: {e}")
        return False

def main():
    """
    Main function to run the drowsiness detection system
    """
    print("=" * 50)
    print("DROWSINESS DETECTION SYSTEM")
    print("=" * 50)
    print("Instructions:")
    print("- Press 'q' to quit")
    print("- Press 's' to save a screenshot")
    print("- Press 't' to test alarm sound")
    print("- The system will beep when drowsiness is detected")
    print("=" * 50)
    
    # Test alarm sound first
    if not test_alarm():
        print("Warning: Alarm sound may not work properly")
    
    # Load cascade classifiers
    face_cascade, eye_cascade = load_cascade_classifiers()
    if face_cascade is None or eye_cascade is None:
        print("Failed to load required classifiers. Exiting...")
        return
    
    # Initialize video capture
    print("Initializing camera...")
    cap = cv.VideoCapture(0)
    
    if not cap.isOpened():
        print("Cannot open camera. Trying alternative camera index...")
        cap = cv.VideoCapture(1)
        if not cap.isOpened():
            print("Cannot open any camera. Exiting...")
            return
    
    print("✓ Camera initialized successfully!")
    
    # Set frame size
    cap.set(cv.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv.CAP_PROP_FRAME_HEIGHT, 480)
    
    drowsy_counter = 0
    alarm_threshold = 3  # Reduced threshold for easier testing
    frame_count = 0
    screenshot_count = 0
    last_alarm_time = 0
    
    print("Starting detection... Press 'q' to quit, 't' to test alarm")
    print("Close your eyes for 3 seconds to trigger the alarm!")
    print("The camera window should now open - look for the blue face rectangle and green eye rectangles!")
    
    try:
        while True:
            # Capture frame
            ret, frame = cap.read()
            frame_count += 1
            
            if not ret:
                print("Can't receive frame. Exiting...")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv.flip(frame, 1)
            
            # Detect drowsiness
            drowsy, face_detected, eyes_detected, ear_values = detect_drowsiness(frame, face_cascade, eye_cascade)
            
            # Display status
            if face_detected:
                if drowsy:
                    drowsy_counter += 1
                    cv.putText(frame, f"Drowsy Counter: {drowsy_counter}", 
                              (10, 70), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    
                    # Trigger alarm if drowsy for too many consecutive frames
                    if drowsy_counter >= alarm_threshold:
                        current_time = time.time()
                        # Only trigger alarm every 3 seconds to avoid spam
                        if current_time - last_alarm_time > 3:
                            print("🚨 ALARM: Person is drowsy!")
                            # Play alarm sound
                            try:
                                winsound.Beep(2500, 1000)  # 2500 Hz for 1 second
                            except Exception as e:
                                print(f"Failed to play alarm: {e}")
                            last_alarm_time = current_time
                        drowsy_counter = 0  # Reset counter
                else:
                    drowsy_counter = 0
                    cv.putText(frame, "AWAKE", (10, 30), 
                              cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Display eye count and EAR values
                cv.putText(frame, f"Eyes detected: {eyes_detected}", 
                          (10, 110), cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
                if ear_values:
                    avg_ear = sum(ear_values) / len(ear_values)
                    cv.putText(frame, f"Avg EAR: {avg_ear:.2f}", 
                              (10, 130), cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            else:
                cv.putText(frame, "No Face Detected", (10, 30), 
                          cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            
            # Display frame info
            cv.putText(frame, f"Frame: {frame_count}", (10, frame.shape[0] - 40), 
                      cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Display instructions
            cv.putText(frame, "Press 'q' to quit, 's' for screenshot, 't' for alarm test", 
                      (10, frame.shape[0] - 20), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            # Display frame
            cv.imshow('Drowsiness Detection System', frame)
            
            # Handle key presses
            key = cv.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                screenshot_count += 1
                filename = f"screenshot_{screenshot_count}.png"
                cv.imwrite(filename, frame)
                print(f"📸 Screenshot saved as {filename}")
            elif key == ord('t'):
                print("Testing alarm sound...")
                try:
                    winsound.Beep(2500, 1000)
                    print("✓ Alarm test successful!")
                except Exception as e:
                    print(f"✗ Alarm test failed: {e}")
                
    except KeyboardInterrupt:
        print("\nStopping the program...")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Release resources
        cap.release()
        cv.destroyAllWindows()
        print("Program ended.")

if __name__ == "__main__":
    main() 