from dataclasses import dataclass

@dataclass
class AppConfig:
    camera_index: int = 0
    frame_width: int = 1280
    frame_height: int = 720

    # UI
    keyboard_y_start: int = 20
    key_width: int = 50
    key_height: int = 50
    key_margin: int = 5

    message_board_height: int = 100

    # Interaction
    hover_duration: float = 0.5
    click_cooldown: float = 0.5

    # Click threshold in PIXELS (more reliable than normalized)
    pinch_threshold_px: int = 40
