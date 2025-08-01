# Drowsiness Detection System

A real-time drowsiness detection system using computer vision and OpenCV.

## Features

- Real-time face and eye detection
- Drowsiness detection using eye aspect ratio
- Audio alarm when drowsiness is detected
- Screenshot capability
- User-friendly interface

## Requirements

- Python 3.7+
- OpenCV
- NumPy
- Windows (for winsound module)

## Installation

1. Install the required packages:
```bash
pip install opencv-python numpy
```

## Usage

### Running the Program

1. **Main Program**: Run the drowsiness detection system
```bash
python drowsiness_detection_final.py
```

2. **Camera Test**: Test if your camera is working
```bash
python camera_test.py
```

### Controls

- **'q'**: Quit the program
- **'s'**: Save a screenshot

### How it Works

1. The system captures video from your webcam
2. It detects faces using Haar Cascade Classifiers
3. Within each detected face, it finds eyes
4. It calculates the eye aspect ratio (EAR) for drowsiness detection
5. When drowsiness is detected for several consecutive frames, it triggers an alarm

### Detection Parameters

- **Eye Aspect Ratio Threshold**: 0.3 (adjustable)
- **Alarm Threshold**: 5 consecutive drowsy frames
- **Alarm Sound**: 2500 Hz for 1 second

## Troubleshooting

### Camera Issues
- If the main program doesn't work, run `camera_test.py` first
- Try different camera indices (0, 1, 2) if needed

### Performance Issues
- Ensure good lighting for better face/eye detection
- Position yourself directly in front of the camera
- Remove glasses if they interfere with eye detection

### False Positives/Negatives
- Adjust the `threshold` value in the code (line ~80)
- Lower threshold = more sensitive to drowsiness
- Higher threshold = less sensitive

## Files

- `drowsiness_detection_final.py`: Main program
- `camera_test.py`: Camera testing utility
- `requirements.txt`: Required packages
- `README.md`: This file

## Technical Details

The system uses:
- **Haar Cascade Classifiers** for face and eye detection
- **Eye Aspect Ratio (EAR)** calculation for drowsiness detection
- **OpenCV** for computer vision operations
- **NumPy** for mathematical calculations

## Limitations

- Requires good lighting conditions
- May not work well with glasses or sunglasses
- Performance depends on camera quality
- Designed for single face detection

## Future Improvements

- Add support for multiple faces
- Implement more sophisticated drowsiness detection algorithms
- Add calibration features
- Support for different lighting conditions
- Integration with other sensors (e.g., head position) 