import cv2

class Renderer:
    def __init__(self):
        self.key_color = (200, 200, 200)
        self.key_hover_color = (150, 200, 150)
        self.key_pressed_color = (100, 200, 100)
        self.text_color = (0, 0, 0)
        self.board_color = (240, 240, 240)

    def draw_keyboard_overlay(self, frame, keyboard_y_start, keyboard_height):
        overlay = frame.copy()
        cv2.rectangle(
            overlay,
            (0, keyboard_y_start),
            (frame.shape[1], keyboard_y_start + keyboard_height),
            (50, 50, 50),
            -1
        )
        return cv2.addWeighted(overlay, 0.7, frame, 0.3, 0)

    def draw_keys(self, frame, key_rects, hovered_key=None, pressed_key=None):
        for r in key_rects:
            if pressed_key == r.key:
                color = self.key_pressed_color
            elif hovered_key == r.key:
                color = self.key_hover_color
            else:
                color = self.key_color

            cv2.rectangle(frame, (r.x1, r.y1), (r.x2, r.y2), color, -1)
            cv2.rectangle(frame, (r.x1, r.y1), (r.x2, r.y2), (0, 0, 0), 1)

            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.6
            thickness = 2
            text_size = cv2.getTextSize(r.key, font, font_scale, thickness)[0]
            text_x = r.x1 + (r.x2 - r.x1 - text_size[0]) // 2
            text_y = r.y1 + (r.y2 - r.y1 + text_size[1]) // 2
            cv2.putText(frame, r.key, (text_x, text_y), font, font_scale, self.text_color, thickness)

        return frame

    def draw_message_board(self, frame, message, y_start, height):
        rect = (10, y_start, frame.shape[1] - 20, height)
        cv2.rectangle(frame, (rect[0], rect[1]), (rect[0] + rect[2], rect[1] + rect[3]), self.board_color, -1)
        cv2.rectangle(frame, (rect[0], rect[1]), (rect[0] + rect[2], rect[1] + rect[3]), (0, 0, 0), 1)

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.7
        thickness = 2

        # simple wrap: max 2 lines
        max_chars = (rect[2] - 20) // 15
        lines = []
        line = ""
        for ch in message:
            if len(line) >= max_chars:
                lines.append(line)
                line = ch
            else:
                line += ch
        if line:
            lines.append(line)

        x = rect[0] + 10
        y = rect[1] + 40
        for i, ln in enumerate(lines[:2]):
            cv2.putText(frame, ln, (x, y + i * 30), font, font_scale, (0, 0, 0), thickness)

        return frame
