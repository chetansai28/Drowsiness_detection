#!/usr/bin/env python3
"""
Drowsiness Detection System - Main Entry Point
==============================================

This is the main entry point for the drowsiness detection project.
It runs the most stable and feature-complete version of the system.

Features:
- Real-time face and eye detection
- Drowsiness detection using eye aspect ratio
- Audio alarm when drowsiness is detected
- Visual alerts with prominent "EYES CLOSED!" message
- Screenshot capability
- User-friendly interface

Author: AI Assistant
Date: 2024
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    """
    Main function that runs the drowsiness detection system
    """
    print("=" * 60)
    print("DROWSINESS DETECTION SYSTEM")
    print("=" * 60)
    print("Starting the most stable version...")
    print()
    
    try:
        # Import and run the best working version
        from force_visible_drowsiness import main as run_detection
        run_detection()
    except ImportError as e:
        print(f"Error importing detection module: {e}")
        print("Please ensure all required files are in the project directory.")
        return 1
    except Exception as e:
        print(f"Error running detection system: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code) 