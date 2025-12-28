from src.virtual_keyboard.app import VirtualKeyboardApp
from src.virtual_keyboard.config import AppConfig


def main():
    cfg = AppConfig()
    app = VirtualKeyboardApp(cfg)
    app.run()


if __name__ == "__main__":
    main()
