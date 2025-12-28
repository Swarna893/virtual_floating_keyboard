import time
import math

class ClickDetector:
    def __init__(self, pinch_threshold_px: int, cooldown: float):
        self.pinch_threshold_px = pinch_threshold_px
        self.cooldown = cooldown
        self.last_click_time = 0.0

    def is_click(self, thumb_xy, index_xy) -> bool:
        tx, ty = thumb_xy
        ix, iy = index_xy

        dist = math.sqrt((tx - ix) ** 2 + (ty - iy) ** 2)

        if dist < self.pinch_threshold_px:
            now = time.time()
            if now - self.last_click_time > self.cooldown:
                self.last_click_time = now
                return True
        return False
