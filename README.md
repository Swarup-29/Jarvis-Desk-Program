# Jarvis Table - Hand-Gesture Controlled 3D Interface

A Python application that uses a webcam to detect hand gestures and control a 3D object on the screen, inspired by Tony Stark's holographic interface.

## Installation Steps

### Ubuntu Linux
1.  **System Requirements:**
    Ensure you have Python 3 and basic OpenGL libraries installed.
    ```bash
    sudo apt update
    sudo apt install -y python3-pip python3-venv libgl1-mesa-glx libgl1-mesa-dri
    ```

2.  **Set up Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install --upgrade pip
    pip install opencv-python mediapipe moderngl numpy pygame PyGLM
    ```

### Windows
1.  **Set up Virtual Environment:**
    ```powershell
    python -m venv venv
    .\venv\Scripts\activate
    ```

2.  **Install Dependencies:**
    ```powershell
    pip install --upgrade pip
    pip install opencv-python mediapipe moderngl numpy pygame PyGLM
    ```

## Usage
1.  Place a `.obj` file in `jarvis_table/assets/` or use the default model.
2.  Run the application:
    ```bash
    python jarvis_table/main.py
    ```

## Hand Gestures
- **Open Hand:** Rotate the 3D model.
- **Pinch (Thumb + Index Tips):** Zoom in/out by moving hand.
- **Two Fingers (Index + Middle):** Move (Translate) the model.
