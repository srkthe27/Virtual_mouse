# 🖱️ Hand Gesture Controlled Virtual Mouse

A Python-based **gesture-controlled virtual mouse** built using **OpenCV, MediaPipe, NumPy, and Autopy**.  
This project allows you to **control your computer cursor with your hand** using a webcam.  
You can **move the cursor with your index finger** and **perform clicks by pinching with your index and middle fingers**.

---

## ✨ Features
- 🎥 Real-time hand tracking using **MediaPipe**.  
- 🖐️ Detects which fingers are up.  
- 🖱️ Cursor movement controlled by your **index finger**.  
- 👆 Pinch gesture (index + middle finger) for **mouse click**.  
- 📏 Calculates distance between landmarks for gesture recognition.  
- ⚡ FPS counter to monitor performance.  
- ✅ Works on Windows, Linux, and macOS.  

---

## 📂 Project Structure
```
📁 HandGestureMouse
 ┣ 📜 hand_tracking_module.py   # Hand detection & gesture logic
 ┣ 📜 virtual_mouse.py          # Main script (controls cursor)
 ┣ 📜 README.md                 # Project documentation
```

---

## 🛠️ Installation

### 1. Clone this repository
```bash
git clone https://github.com/your-username/HandGestureMouse.git
cd HandGestureMouse
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, install manually:
```bash
pip install opencv-python mediapipe numpy autopy
```

---

## ▶️ Usage
Run the **virtual mouse** script:
```bash
python virtual_mouse.py
```

### Controls:
- ✋ **Index finger up, middle finger down** → Move cursor.  
- 🤞 **Index finger + middle finger up (pinch close)** → Mouse click.  
- ⏹ Press **`d`** to exit.  

---

## 📸 Demo
(Mention a GIF/screenshot here if you record one)

---

## ⚠️ Notes
- Works best in **good lighting conditions**.  
- Keep your hand inside the bounding box for smooth performance.  
- If `autopy` causes issues on Windows, you can replace it with [`pyautogui`](https://pypi.org/project/pyautogui/).  

---

## 🚀 Future Improvements
- ✨ Support for right-click and double-click gestures.  
- ✨ Scroll functionality using two fingers.  
- ✨ Add support for controlling volume/brightness.  
- ✨ Better smoothing with adaptive filters.  

---

## 🤝 Contributing
Contributions are welcome!  
- Fork the repo  
- Create a new branch (`feature-xyz`)  
- Commit your changes  
- Submit a pull request 🚀  

---

## 📜 License
This project is licensed under the **MIT License** – feel free to use and modify it.  

---

👨‍💻 Built with ❤️ using Python, OpenCV & MediaPipe
