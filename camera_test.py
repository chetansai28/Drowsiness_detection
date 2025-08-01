import cv2 as cv
import time

def test_camera():
    """
    Simple camera test to verify camera functionality
    """
    print("Testing camera...")
    
    # Try different camera indices
    for camera_index in [0, 1, 2]:
        print(f"Trying camera index {camera_index}...")
        cap = cv.VideoCapture(camera_index)
        
        if cap.isOpened():
            print(f"Camera {camera_index} opened successfully!")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret:
                print(f"Successfully captured frame from camera {camera_index}")
                print(f"Frame shape: {frame.shape}")
                
                # Display frame for 3 seconds
                start_time = time.time()
                while time.time() - start_time < 3:
                    ret, frame = cap.read()
                    if ret:
                        cv.imshow(f'Camera Test - Index {camera_index}', frame)
                        if cv.waitKey(1) & 0xFF == ord('q'):
                            break
                
                cap.release()
                cv.destroyAllWindows()
                return camera_index
            else:
                print(f"Could not read frame from camera {camera_index}")
                cap.release()
        else:
            print(f"Could not open camera {camera_index}")
    
    print("No working camera found!")
    return None

if __name__ == "__main__":
    working_camera = test_camera()
    if working_camera is not None:
        print(f"Use camera index {working_camera} for the drowsiness detection program")
    else:
        print("No camera available. Please check your camera connection.") 