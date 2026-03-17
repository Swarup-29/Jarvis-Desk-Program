import numpy as np

class GestureController:
    """Logic to map hand landmarks to 3D transformations."""
    def __init__(self):
        self.prev_hand_center = None
        self.prev_pinch_dist = None
        
        # Current transformation state
        self.rotation = [0.0, 0.0]  # pitch, yaw
        self.zoom = -5.0
        self.translation = [0.0, 0.0, 0.0]
        
        # Gesture flags
        self.current_gesture = "None"

    def get_distance(self, p1, p2):
        """Calculate Euclidean distance between two 3D points."""
        return np.linalg.norm(np.array(p1) - np.array(p2))

    def update(self, hand_coords):
        """Update transformations based on hand coordinates."""
        if not hand_coords:
            self.prev_hand_center = None
            self.prev_pinch_dist = None
            self.current_gesture = "None"
            return

        # Assuming one hand
        landmarks = hand_coords[0]
        
        # Key Landmarks:
        # 0: Wrist
        # 4: Thumb Tip, 8: Index Tip, 12: Middle Tip, 16: Ring Tip, 20: Pinky Tip
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        ring_tip = landmarks[16]
        pinky_tip = landmarks[20]
        wrist = landmarks[0]
        
        # Determine Gesture
        gesture = self._recognize_gesture(landmarks)
        self.current_gesture = gesture

        # Center of the hand (avg of key points)
        current_center = np.mean(landmarks, axis=0)

        if gesture == "Open Hand (Rotate)":
            if self.prev_hand_center is not None:
                # Use hand movement for rotation
                dx = (current_center[0] - self.prev_hand_center[0]) * 0.5
                dy = (current_center[1] - self.prev_hand_center[1]) * 0.5
                self.rotation[1] += dx  # yaw
                self.rotation[0] += dy  # pitch
            
        elif gesture == "Pinch (Zoom)":
            current_pinch_dist = self.get_distance(thumb_tip, index_tip)
            if self.prev_pinch_dist is not None:
                # Use hand Z movement for zoom (distance from camera)
                # or pinch distance change? Let's use hand Z (average Z)
                dz = (current_center[2] - self.prev_hand_center[2]) * 0.05
                self.zoom += dz
            self.prev_pinch_dist = current_pinch_dist

        elif gesture == "Two Fingers (Move)":
            if self.prev_hand_center is not None:
                # Use hand movement for translation
                dx = (current_center[0] - self.prev_hand_center[0]) * 0.01
                dy = (current_center[1] - self.prev_hand_center[1]) * -0.01
                self.translation[0] += dx
                self.translation[1] += dy

        self.prev_hand_center = current_center

    def _recognize_gesture(self, landmarks):
        """Internal logic to identify gestures."""
        # 4, 8, 12, 16, 20 are tips
        # 3, 7, 11, 15, 19 are mcp/pip
        
        # Simple finger up check (tip is higher/closer than joint)
        # Note: Mediapipe y decreases as you go up
        index_up = landmarks[8][1] < landmarks[6][1]
        middle_up = landmarks[12][1] < landmarks[10][1]
        ring_up = landmarks[16][1] < landmarks[14][1]
        pinky_up = landmarks[20][1] < landmarks[18][1]
        
        # Pinch check: Thumb and Index tips close together
        pinch_dist = self.get_distance(landmarks[4], landmarks[8])
        is_pinching = pinch_dist < 40  # threshold in pixels
        
        if is_pinching:
            return "Pinch (Zoom)"
        
        if index_up and middle_up and not ring_up and not pinky_up:
            return "Two Fingers (Move)"
            
        if index_up and middle_up and ring_up and pinky_up:
            return "Open Hand (Rotate)"
            
        return "None"
