# 🚀 Quick Start Guide - Drowsiness Detection System

## ⚡ Fast Start (Recommended)

### Option 1: Double-click to run
```
run.bat
```

### Option 2: Command line
```bash
python main.py
```

### Option 3: Direct execution
```bash
python force_visible_drowsiness.py
```

## 🎮 Controls

- **'q'** - Quit the program
- **'t'** - Test alarm sound manually

## 📊 What You'll See

### When Eyes Are Open:
- ✅ **Green background** at top
- ✅ **"EYES OPEN"** in large black text
- ✅ **Blue rectangle** around your face
- ✅ **Green rectangles** around your eyes
- ✅ **EAR values** displayed above each eye

### When Eyes Are Closed:
- 🚨 **Red background** at top
- 🚨 **"EYES CLOSED!"** in large white text
- 🚨 **Alarm sound** (beep)
- 🚨 **Counter** showing "Closed for X frames"

## 🔧 Troubleshooting

### If camera doesn't open:
```bash
python camera_test.py
```

### If no window appears:
1. Check if OpenCV is installed: `pip install opencv-python`
2. Ensure camera is not being used by another application
3. Try running as administrator

### If alarm doesn't work:
- Press 't' to test alarm manually
- Check system volume
- Ensure speakers/headphones are connected

## 📁 Project Files Overview

| File | Purpose | Status |
|------|---------|--------|
| `main.py` | Main entry point | ✅ Recommended |
| `force_visible_drowsiness.py` | Best working version | ✅ Primary |
| `camera_test.py` | Camera testing utility | ✅ Testing |
| `run.bat` | Windows batch file | ✅ Easy start |
| `README.md` | Full documentation | ✅ Reference |
| `PROJECT_STRUCTURE.md` | File organization | ✅ Development |

## 🎯 Detection Logic

1. **Face Detection**: Blue rectangle around face
2. **Eye Detection**: 
   - **0 eyes found** → "EYES CLOSED!" + Alarm
   - **1-2 eyes found** → Check EAR (Eye Aspect Ratio)
   - **EAR < 0.3** → "EYES CLOSED!" + Alarm
   - **EAR ≥ 0.3** → "EYES OPEN"

## 🚨 Important Notes

- **Good lighting** improves detection accuracy
- **Face should be clearly visible** to camera
- **Close your eyes** to test the "EYES CLOSED!" feature
- **Program will show "EYES CLOSED!"** when no eyes are detected
- **Alarm will sound** when drowsiness is detected

## 📈 Performance Tips

- Ensure adequate lighting
- Position face clearly in camera view
- Keep eyes open for best detection
- Close eyes to test alarm functionality
- Use 't' key to test alarm manually

---

**🎉 Ready to use! Just run `python main.py` or double-click `run.bat`** 