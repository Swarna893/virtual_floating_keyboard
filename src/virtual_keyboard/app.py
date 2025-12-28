import cv2
import time

from .config import AppConfig
from .keyboard_layout import default_layout, build_key_rects, key_at_position
from .typing_state import TypingState
from .hand_tracker import HandTracker
from .click_detector import ClickDetector
from .renderer import Renderer


class VirtualKeyboardApp:
    def __init__(self, config: AppConfig):
        self.cfg = config

        self.cap = cv2.VideoCapture(self.cfg.camera_index)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open camera")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.cfg.frame_width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.cfg.frame_height)

        self.layout = default_layout()
        self.typing = TypingState()
        self.tracker = HandTracker()
        self.clicker = ClickDetector(self.cfg.pinch_threshold_px, self.cfg.click_cooldown)
        self.renderer = Renderer()

        self.hover_start_time = 0.0
        self.current_hover_key = None
        self.last_pressed_key = None
        self.last_pressed_time = 0.0
        self.press_show_duration = 0.25

    def run(self):
        window_name = "Virtual Keyboard"
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

        try:
            while True:
                ok, frame = self.cap.read()
                if not ok:
                    break

                # Mirror
                frame = cv2.flip(frame, 1)

                h, w, _ = frame.shape

                # Build key rectangles using actual frame width
                key_rects = build_key_rects(
                    frame_width=w,
                    layout=self.layout,
                    key_width=self.cfg.key_width,
                    key_height=self.cfg.key_height,
                    key_margin=self.cfg.key_margin,
                    keyboard_y_start=self.cfg.keyboard_y_start
                )

                keyboard_height = (len(self.layout) * (self.cfg.key_height + self.cfg.key_margin)) + 20
                msg_y = self.cfg.keyboard_y_start + keyboard_height + 20

                # Background overlay
                frame = self.renderer.draw_keyboard_overlay(frame, self.cfg.keyboard_y_start, keyboard_height)

                # Mediapipe process
                results = self.tracker.process(frame)

                if results.multi_hand_landmarks:
                    hand = results.multi_hand_landmarks[0]
                    self.tracker.draw_landmarks(frame, hand)

                    # Landmark pixel positions
                    idx = hand.landmark[self.tracker.mp_hands.HandLandmark.INDEX_FINGER_TIP]
                    th = hand.landmark[self.tracker.mp_hands.HandLandmark.THUMB_TIP]

                    ix, iy = int(idx.x * w), int(idx.y * h)
                    tx, ty = int(th.x * w), int(th.y * h)

                    cv2.circle(frame, (ix, iy), 10, (0, 0, 255), -1)

                    hovered_key = key_at_position(key_rects, ix, iy)

                    # hover timer
                    if hovered_key != self.current_hover_key:
                        self.current_hover_key = hovered_key
                        self.hover_start_time = time.time()

                    # if hover long enough -> check click
                    if hovered_key and (time.time() - self.hover_start_time) >= self.cfg.hover_duration:
                        if self.clicker.is_click((tx, ty), (ix, iy)):
                            self.typing.press(hovered_key)
                            self.last_pressed_key = hovered_key
                            self.last_pressed_time = time.time()
                            self.current_hover_key = None
                else:
                    self.current_hover_key = None

                # pressed key highlight (short)
                pressed_key = None
                if self.last_pressed_key and (time.time() - self.last_pressed_time) < self.press_show_duration:
                    pressed_key = self.last_pressed_key

                # Draw keys + message
                frame = self.renderer.draw_keys(
                    frame, key_rects,
                    hovered_key=self.current_hover_key,
                    pressed_key=pressed_key
                )
                frame = self.renderer.draw_message_board(frame, self.typing.message, msg_y, self.cfg.message_board_height)

                # Show exit hint (important for usability + interviews)
                cv2.putText(
                    frame,
                    "Press Q or ESC to exit (click this window first)",
                    (10, 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    2
                )

                cv2.imshow(window_name, frame)

                # IMPORTANT: window must be focused for keypress to register
                k = cv2.waitKey(1) & 0xFF
                if k == 27 or k == ord('q') or k == ord('Q'):
                    break

        finally:
            # Always release camera + close windows (even if crash happens)
            self.cap.release()
            cv2.destroyAllWindows()
