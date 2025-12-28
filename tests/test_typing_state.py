from src.virtual_keyboard.typing_state import TypingState


def test_shift_letter():
    t = TypingState()
    t.press("SHIFT")
    t.press("a")
    assert t.message == "A"


def test_space_and_clear():
    t = TypingState()
    t.press("a")
    t.press("SPACE")
    t.press("b")
    assert t.message == "a b"
    t.press("CLEAR")
    assert t.message == ""
