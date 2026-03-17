import pygame
import moderngl
import cv2
import sys
import os

# Local imports
from camera import Camera
from hand_tracking import HandTracker
from gesture_control import GestureController
from renderer import Renderer

class JarvisTableApp:
    def __init__(self, width=1280, height=720):
        pygame.init()
        
        # Configure PyGame window for OpenGL
        pygame.display.set_mode((width, height), pygame.OPENGL | pygame.DOUBLEBUF)
        pygame.display.set_caption("Jarvis Table - Gesture Controlled 3D Interface")
        
        # Initialize ModernGL context
        self.ctx = moderngl.create_context()
        self.width = width
        self.height = height
        
        # Initialize Modules
        self.camera = Camera(width=width//2, height=height//2)
        self.tracker = HandTracker()
        self.gestures = GestureController()
        self.renderer = Renderer(self.ctx, width, height)
        
        # Load default model (if exists) or use fallback
        model_path = os.path.join(os.path.dirname(__file__), 'assets', 'model.obj')
        self.renderer.load_model(model_path)
        
        self.clock = pygame.time.Clock()
        self.running = True

    def run(self):
        while self.running:
            # 1. Handle Events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # 2. Get Camera Frame
            frame = self.camera.get_frame()
            if frame is None:
                continue

            # 3. Track Hands
            results = self.tracker.process_frame(frame)
            hand_coords = self.tracker.get_hand_coords(results, frame.shape)
            
            # 4. Process Gestures
            self.gestures.update(hand_coords)
            
            # 5. Render 3D Scene
            self.renderer.render(
                self.gestures.rotation,
                self.gestures.zoom,
                self.gestures.translation
            )

            # 6. Overlay UI (Camera Feedback)
            # We draw landmarks on the frame
            debug_frame = self.tracker.draw_landmarks(frame, results)
            
            # Show gesture status text
            status = f"Gesture: {self.gestures.current_gesture}"
            cv2.putText(debug_frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Display frame in OpenCV window
            cv2.imshow("Jarvis Table Feedback", debug_frame)
            
            # 7. Finalize Frame
            pygame.display.flip()
            self.clock.tick(60)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                self.running = False

        self.cleanup()

    def cleanup(self):
        self.camera.release()
        cv2.destroyAllWindows()
        pygame.quit()

if __name__ == "__main__":
    app = JarvisTableApp()
    app.run()
