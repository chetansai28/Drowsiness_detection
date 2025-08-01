# Drowsiness Detection Project - File Structure

## 📁 Project Overview
This folder contains all files related to the drowsiness detection system.

## 📂 File Organization

### 🚀 Main Application Files
- **`main.py`** - Main entry point for the drowsiness detection system
- **`force_visible_drowsiness.py`** - **BEST WORKING VERSION** - Complete drowsiness detection with visual alerts
- **`drowsiness_detection_working.py`** - Working version with alarm testing
- **`drowsiness_detection_final.py`** - Final version with improved features

### 🧪 Development & Testing Files
- **`drowsiness_detection_visible.py`** - Version focused on visible camera window
- **`simple_drowsiness_test.py`** - Simple test version for debugging
- **`camera_test.py`** - Camera functionality test utility
- **`drowsiness_detection_improved.py`** - Improved version with better error handling

### 📋 Configuration & Documentation
- **`requirements.txt`** - Python dependencies
- **`README.md`** - Project documentation and usage instructions
- **`PROJECT_STRUCTURE.md`** - This file - explains project organization

## 🎯 Recommended Usage

### For End Users:
```bash
# Run the main application (recommended)
python main.py

# Or run the best working version directly
python force_visible_drowsiness.py
```

### For Developers:
```bash
# Test camera functionality
python camera_test.py

# Run simple test version
python simple_drowsiness_test.py

# Install dependencies
pip install -r requirements.txt
```

## 🔧 Key Features by File

### `force_visible_drowsiness.py` (RECOMMENDED)
- ✅ Real-time face and eye detection
- ✅ "EYES CLOSED!" message when no eyes detected
- ✅ Audio alarm system
- ✅ Visual alerts with red/green backgrounds
- ✅ Frame counter and debugging info
- ✅ Manual alarm test ('t' key)
- ✅ Proper error handling

### `camera_test.py`
- ✅ Camera functionality verification
- ✅ Multiple camera index testing
- ✅ Frame capture testing

### `main.py`
- ✅ Centralized entry point
- ✅ Error handling and user feedback
- ✅ Clean project structure

## 🚨 Important Notes

1. **Use `force_visible_drowsiness.py`** for the best experience
2. **Press 'q'** to quit any running program
3. **Press 't'** to test alarm sound manually
4. **Camera window** should be visible and stay open
5. **"EYES CLOSED!"** appears when no eyes are detected or eyes are closed

## 📊 Detection Logic

1. **Face Detection**: Blue rectangle around detected face
2. **Eye Detection**: 
   - **0 eyes found** → "EYES CLOSED!" + Alarm
   - **1-2 eyes found** → Check EAR (Eye Aspect Ratio)
   - **EAR < 0.3** → "EYES CLOSED!" + Alarm
   - **EAR ≥ 0.3** → "EYES OPEN"

## 🛠️ Troubleshooting

- If camera doesn't open: Try `camera_test.py`
- If no window appears: Check if OpenCV is properly installed
- If alarm doesn't work: Press 't' to test manually
- If detection is poor: Ensure good lighting and face visibility 