from dataclasses import dataclass

@dataclass
class TypingState:
    message: str = ""
    shift_pressed: bool = False

    def press(self, key: str):
        if key == "SHIFT":
            self.shift_pressed = not self.shift_pressed
            return

        if key == "CLEAR":
            self.message = ""
            return

        if key == "ENTER":
            self.message += "\n"
            return

        if key == "SPACE":
            self.message += " "
            return

        # Normal character
        if self.shift_pressed:
            self.message += key.upper()
            self.shift_pressed = False
        else:
            self.message += key.lower()
