import cv2

class Camera:
    """Wrapper for OpenCV webcam capture."""
    def __init__(self, device_index=0, width=640, height=480):
        self.cap = cv2.VideoCapture(device_index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam.")

    def get_frame(self):
        """Read a frame from the webcam and return it (BGR format)."""
        ret, frame = self.cap.read()
        if not ret:
            return None
        # Flip frame for mirror effect
        return cv2.flip(frame, 1)

    def release(self):
        """Release the webcam resources."""
        self.cap.release()

if __name__ == "__main__":
    # Test camera
    cam = Camera()
    while True:
        frame = cam.get_frame()
        if frame is not None:
            cv2.imshow("Test Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cam.release()
    cv2.destroyAllWindows()
