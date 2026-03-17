import mediapipe as mp
import cv2

class HandTracker:
    """Wrapper for MediaPipe hands solution."""
    def __init__(self, static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=static_image_mode,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils

    def process_frame(self, frame):
        """Processes a BGR frame and returns the hand landmarks."""
        # Convert to RGB as MediaPipe requires it
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        return results

    def draw_landmarks(self, frame, results):
        """Helper to draw detected landmarks on the frame."""
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
                )
        return frame

    def get_hand_coords(self, results, frame_shape):
        """Extracts landmark coordinates (x, y, z) scaled to frame dimensions."""
        h, w, c = frame_shape
        hand_data = []
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                coords = []
                for lm in hand_landmarks.landmark:
                    coords.append((lm.x * w, lm.y * h, lm.z * w))
                hand_data.append(coords)
        return hand_data
