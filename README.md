# ✋ Virtual Keyboard with Hand Tracking ⌨️

**Real-Time Gesture-Based Typing using Computer Vision**

---

## 🌟 Overview

**Virtual Keyboard with Hand Tracking** is a real-time computer vision application that allows users to type on a **virtual on-screen keyboard** using **hand gestures** captured from a webcam.

Instead of a physical keyboard, users interact using:

* their **index finger** as a cursor
* a **pinch gesture (index finger + thumb)** to press keys

The project is designed to demonstrate **computer vision skills**, **gesture recognition**, **clean Python architecture**, and **basic software testing practices**.

---

## 🎥 Demo (Live Application)

> The GIF below shows the application running in real time using a webcam.

![Virtual Keyboard Demo](assets/demo.gif)

📌 *If the animation does not load, open `assets/demo.gif` manually.*

---

## ✨ Key Features

* 📷 Live webcam video processing
* ✋ Accurate hand landmark detection using **MediaPipe**
* 👆 Index finger acts as a mouse-like cursor
* 🤏 Pinch gesture used for key selection
* ⌨️ Fully rendered virtual QWERTY keyboard
* 🔠 Support for special keys:

  * **SHIFT** (uppercase letters)
  * **SPACE**
  * **ENTER**
  * **CLEAR**
* 🎯 Visual hover & key-press feedback
* 🧱 Modular, maintainable Python codebase
* 🧪 Unit testing with **pytest**

---

## 🧠 How the System Works

1. The webcam captures video frames continuously.
2. **MediaPipe Hands** detects 21 hand landmarks in each frame.
3. The **index finger tip** position is tracked and mapped to screen coordinates.
4. When the finger hovers over a key, the key highlights.
5. A **pinch gesture** (distance between index finger & thumb below threshold) confirms a key press.
6. Characters are appended to a message board displayed on screen.

---

## 🛠 Technology Stack

* **Python 3.8+**
* **OpenCV** – Video capture & rendering
* **MediaPipe** – Hand tracking & landmark detection
* **NumPy** – Numerical calculations
* **pytest** – Unit testing framework

---

## 📁 Project Structure

```
floating_keyboard/
├── assets/
│   └── demo.gif                 # Demo animation
├── scripts/
│   └── run_webcam.py            # Application entry point
├── src/
│   └── virtual_keyboard/
│       ├── __init__.py
│       ├── app.py               # Main application loop
│       ├── config.py            # Centralized configuration
│       ├── keyboard_layout.py   # Keyboard geometry & layout logic
│       ├── typing_state.py      # Text & key state management
│       ├── click_detector.py    # Pinch / click detection logic
│       ├── hand_tracker.py      # MediaPipe wrapper
│       └── renderer.py          # UI & graphics rendering
├── tests/
│   └── test_typing_state.py     # Unit tests
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/floating_keyboard.git
cd floating_keyboard
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Recommended Method

```bash
python scripts/run_webcam.py
```

### Alternative (Module Execution)

```bash
python -m scripts.run_webcam
```

---

## ⌨️ Controls & Gestures

| Action      | Gesture / Key          |
| ----------- | ---------------------- |
| Move cursor | Index finger           |
| Press key   | Pinch index + thumb    |
| Uppercase   | SHIFT                  |
| Space       | SPACE                  |
| New line    | ENTER                  |
| Clear text  | CLEAR                  |
| Exit app    | Press **Q** or **ESC** |

⚠️ *Ensure the OpenCV window is focused for key presses to register.*

---

## 🧪 Running Tests

This project uses **pytest** for unit testing.

### Run all tests

```bash
pytest
```

### Run a specific test

```bash
pytest tests/test_typing_state.py::test_space_and_clear
```

---

## 🧩 What Is Tested

* Typing state logic
* Special key behavior (SHIFT, SPACE, CLEAR)

📌 *Real-time webcam, OpenCV rendering, and MediaPipe tracking are not unit-tested because they depend on live hardware input.*

---

## 🚧 Known Limitations

* Requires adequate lighting conditions
* Supports only **one hand**
* Typing speed is lower than a physical keyboard
* Webcam latency can affect responsiveness

---

## 🔮 Possible Future Enhancements

* Adaptive pinch threshold based on hand size
* Multi-hand typing support
* Word prediction / auto-complete
* FPS & latency monitor
* Dwell-based clicking for accessibility

---

## 📚 Learning Outcomes

Through this project, I gained hands-on experience with:

* Real-time computer vision systems
* MediaPipe hand landmark processing
* Gesture-based UI interaction
* Modular Python project design
* Writing and running unit tests with pytest
* Debugging IDE and interpreter configuration issues

---

## 📄 License

This project is licensed under the **MIT License**.


