from dataclasses import dataclass
from typing import List, Tuple, Optional

@dataclass
class KeyRect:
    key: str
    x1: int
    y1: int
    x2: int
    y2: int

    def contains(self, x: int, y: int) -> bool:
        return self.x1 <= x <= self.x2 and self.y1 <= y <= self.y2


def default_layout() -> List[List[str]]:
    return [
        ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '='],
        ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', '[', ']'],
        ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';', "'", '\\'],
        ['Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '/', 'SHIFT'],
        ['SPACE', 'CLEAR', 'ENTER']
    ]


def key_width_for(key: str, base_width: int) -> int:
    if key == "SPACE":
        return 300
    if key in ("CLEAR", "ENTER", "SHIFT"):
        return 100
    return base_width


def build_key_rects(
    frame_width: int,
    layout: List[List[str]],
    key_width: int,
    key_height: int,
    key_margin: int,
    keyboard_y_start: int
) -> List[KeyRect]:
    rects: List[KeyRect] = []

    for row_idx, row in enumerate(layout):
        # compute exact row width using actual widths
        total_width = 0
        for k in row:
            total_width += key_width_for(k, key_width) + key_margin
        total_width -= key_margin  # remove last margin

        start_x = (frame_width - total_width) // 2
        y1 = keyboard_y_start + row_idx * (key_height + key_margin)

        x = start_x
        for k in row:
            w = key_width_for(k, key_width)
            rects.append(KeyRect(k, x, y1, x + w, y1 + key_height))
            x += w + key_margin

    return rects


def key_at_position(rects: List[KeyRect], x: int, y: int) -> Optional[str]:
    for r in rects:
        if r.contains(x, y):
            return r.key
    return None
