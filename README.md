# 🖱️ Virtual Mouse Using Hand Gestures

A touchless mouse control system that lets you operate your computer entirely through hand gestures — no external hardware required. Built with Python, MediaPipe, and OpenCV, the system tracks your hand in real time via webcam and maps gestures to cursor movement, clicks, and screenshots.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10+-00C853?logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?logo=opencv&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Latest-FF6F00)

---

## 📖 Overview

The **Virtual Mouse Control System** is a real-time, vision-based human-computer interaction application where:

- **Your index finger** controls the mouse cursor position on screen
- **Hand gesture patterns** trigger left click, right click, and screenshot actions
- **No custom model training** — powered entirely by MediaPipe's pre-trained hand landmark pipeline
- **No hardware needed** — works with any standard webcam

---

## ✨ Features

- 🖐 Real-time 21-point hand landmark detection via MediaPipe
- 🖱️ Smooth cursor movement mapped from webcam to full screen resolution
- 👆 Left click, right click, and screenshot via distinct gestures
- ⚡ Action debounce with 1-second cooldown to prevent accidental triggers
- 📸 Screenshots saved locally with timestamped filenames
- 🎯 Configurable virtual control zone and smoothening factor
- 🪟 Live annotated camera feed with landmark overlay

---

## 🖐 Gesture Reference

| Gesture | Finger State (Thumb → Pinky) | Action |
|---|---|---|
| Index Finger Only | `[0, 1, 0, 0, 0]` | 🖱️ Move cursor |
| Thumb Only | `[1, 0, 0, 0, 0]` | 👆 Left click |
| Index + Middle | `[0, 1, 1, 0, 0]` | 👆 Right click |
| Open Palm | `[1, 1, 1, 1, 1]` | 📸 Take screenshot |

> Thumb uses horizontal (X-axis) comparison; all other fingers use vertical (Y-axis) comparison.

---

## 🛠 Tech Stack

| Component | Library | Purpose |
|---|---|---|
| Language | Python 3.x | Core application |
| Hand Tracking | MediaPipe Hands | 21-landmark real-time detection |
| Computer Vision | OpenCV (cv2) | Webcam capture, frame processing, display |
| Screen Automation | PyAutoGUI | Cursor movement, clicks, screenshots |
| Array Operations | NumPy | Coordinate clipping and interpolation |
| Timing | Python `time` | Action delay and cooldown enforcement |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Webcam
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/EswariSankar/Virtual-Mouse-Using-Hand-Gestures.git
cd Virtual-Mouse-Using-Hand-Gestures
```

### 2. Install Dependencies

```bash
pip install opencv-python mediapipe pyautogui numpy
```

### 3. Run the Application

```bash
python project.py
```

A window titled **"Virtual Mouse - Eswari"** will open showing your webcam feed with hand landmark overlay. Press **ESC** to exit.

---

## ⚙️ Configuration

The following constants at the top of `project.py` can be adjusted:

| Parameter | Default | Description |
|---|---|---|
| `smoothening` | `6` | Higher = smoother but slower cursor |
| `frame_margin` | `50` | Pixels from edge defining the active control zone |
| `action_delay` | `1` | Seconds between repeated gesture triggers |
| `min_detection_confidence` | `0.8` | MediaPipe detection threshold |
| `min_tracking_confidence` | `0.8` | MediaPipe tracking threshold |

---

## 🏗 How It Works

### Cursor Movement Pipeline

```
Webcam Frame → Landmark Detection → Fingertip (x, y)
    → Clip to Control Zone
    → Interpolate to Screen Resolution
    → Smoothening Filter
    → PyAutoGUI moveTo()
```

### Gesture Detection

Each frame, the system evaluates which fingers are extended by comparing tip landmark positions against proximal joint positions, producing a 5-element binary array `[thumb, index, middle, ring, pinky]`. This array is matched against the gesture table above to trigger the corresponding action.

---

## 📁 Project Structure

```
Virtual-Mouse-Using-Hand-Gestures/
├── project.py        # Main application
└── README.md
```

---

## ⚠️ Notes

- Ensure adequate lighting for accurate hand detection.
- Keep your hand within the purple rectangle shown on the camera feed.
- On some systems, PyAutoGUI may require accessibility permissions to control the mouse.
- Screenshots are saved in the same directory as `project.py`.

---

## 👩‍💻 Author

**Eswari S** — B.E. Information Technology, Annamalai University

[![GitHub](https://img.shields.io/badge/GitHub-EswariSankar-181717?logo=github)](https://github.com/EswariSankar)
[![Portfolio](https://img.shields.io/badge/Portfolio-eswarisankar.github.io-5B4FCF?logo=internetexplorer)](https://eswarisankar.github.io)
