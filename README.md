# Hand Gesture Control System

A Python-based desktop application that allows users to control system functions using real-time hand gestures detected through a webcam. The project uses Computer Vision and Machine Learning techniques to recognize gestures and perform actions such as volume control, mute/unmute, taking screenshots, opening the browser, and launching the calculator.
## Features

- 🎛️ Control system volume using hand pinch gestures.
- 🔇 Mute and unmute the system using a closed fist gesture.
- 📸 Capture screenshots using a thumbs-up gesture.
- 🌐 Open the default web browser using a three-finger gesture.
- 🧮 Launch the Windows Calculator using a peace gesture.
- 🖼️ Display gesture-specific icons on the user interface.
- 🔔 Show on-screen notifications for user actions.
- 📷 Real-time hand tracking using the webcam.
- 📈 Display FPS (Frames Per Second) for performance monitoring.
- 🖥️ User-friendly graphical interface built with OpenCV.

## Technologies Used

### Programming Language
- Python 3.12

### Libraries
- OpenCV
- MediaPipe
- NumPy
- Pycaw
- Comtypes

### Development Tools
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
Hand-Gesture-Control-System/
│
├── assets/
│   └── icons/                 # Gesture icons used in the UI
│
├── screenshots/               # Captured screenshots
│
├── utils/
│   ├── drawing.py             # Drawing helper functions
│   └── helper.py              # Common utility functions
│
├── app.py                     # Main application entry point
├── config.py                  # Project configuration and constants
├── fps.py                     # FPS calculation
├── gesture.py                 # Gesture recognition logic
├── hand_tracker.py            # Hand tracking using MediaPipe
├── notification.py            # Popup notification system
├── ui.py                      # User Interface
├── volume_controller.py       # Windows volume control
│
├── README.md
├── requirements.txt
└── .gitignore
```
## Installation

### Clone the repository

```bash
git clone https://github.com/siddojigaripravalika/Hand-Gesture-Control-System.git
```

### Navigate to the project folder

```bash
cd Hand-Gesture-Control-System
```

### Install the required libraries

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```
## How to Use

| Gesture | Action |
|---------|--------|
| ✋ Open Hand | Normal hand detection |
| 🤏 Thumb + Index (Pinch) | Control system volume |
| ✊ Closed Fist | Mute / Unmute system volume |
| 👍 Thumbs Up | Capture a screenshot |
| ✌️ Peace | Open Windows Calculator |
| ☝️ Three Fingers | Open the default web browser |

## Future Enhancements

- Add support for multiple hand tracking.
- Introduce custom gesture mapping.
- Add voice feedback for gesture recognition.
- Support cross-platform volume control (Linux and macOS).
- Improve gesture recognition accuracy using AI models.
- Create an executable (.exe) installer for easier distribution.

## Author

**Pravalika Siddojigari**