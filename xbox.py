import time
import threading
import vgamepad as vg
from pynput import keyboard

# Create virtual Xbox controller
gamepad = vg.VX360Gamepad()
print("Left stick: W A S D\nRight stick: I J K L\nTriggers: Q = L2, E = R2" \
    "\nButtons: U = A, O = B, H = X, Y = Y\nBumpers: Z = L1, X = R1\nD-Pad: Arrow keys\n" \
        "Enter = START, Backspace = BACK, G = GUIDE")
print("Virtual Xbox controller ready! Type away!    ")

# Controller state
controller_state = {
    "LX": 0, "LY": 0,   # left stick
    "RX": 0, "RY": 0,   # right stick
    "LT": 0, "RT": 0,   # triggers
    "A": False, "B": False, "X": False, "Y": False,
    "LB": False, "RB": False,
    "DPAD": 0,  # 0 = neutral, 1=up,2=right,3=down,4=left
    "START": False, "BACK": False, "GUIDE": False
}

# Keyboard mapping
key_map = {
    # Left stick
    "w": ("LY", -32767),
    "s": ("LY", 32767),
    "a": ("LX", -32767),
    "d": ("LX", 32767),
    # Right stick
    "i": ("RY", -32767),
    "k": ("RY", 32767),
    "j": ("RX", -32767),
    "l": ("RX", 32767),
    # Triggers
    "q": ("LT", 255),
    "e": ("RT", 255),
    # Buttons
    "u": ("A", True),
    "o": ("B", True),
    "h": ("X", True),
    "y": ("Y", True),
    "z": ("LB", True),
    "x": ("RB", True),
    # D-Pad
    "up": ("DPAD", 1),
    "right": ("DPAD", 2),
    "down": ("DPAD", 3),
    "left": ("DPAD", 4),
    # Start/Back/Guide
    "enter": ("START", True),
    "backspace": ("BACK", True),
    "g": ("GUIDE", True)
}

# Release keys mapping for toggles
release_map = {
    "w": ("LY", 0), "s": ("LY", 0),
    "a": ("LX", 0), "d": ("LX", 0),
    "i": ("RY", 0), "k": ("RY", 0),
    "j": ("RX", 0), "l": ("RX", 0),
    "q": ("LT", 0), "e": ("RT", 0),
    "u": ("A", False), "o": ("B", False),
    "h": ("X", False), "y": ("Y", False),
    "z": ("LB", False), "x": ("RB", False),
    "up": ("DPAD", 0), "right": ("DPAD", 0),
    "down": ("DPAD", 0), "left": ("DPAD", 0),
    "enter": ("START", False), "backspace": ("BACK", False),
    "g": ("GUIDE", False)
}

# Function to update controller
def update_controller():
    while True:
        # Left stick
        gamepad.left_joystick(x_value=controller_state["LX"],
                              y_value=controller_state["LY"])
        # Right stick
        gamepad.right_joystick(x_value=controller_state["RX"],
                               y_value=controller_state["RY"])
        # Triggers
        gamepad.left_trigger(value=controller_state["LT"])
        gamepad.right_trigger(value=controller_state["RT"])
        # Buttons
        for btn, button_const in [("A", vg.XUSB_BUTTON.XUSB_GAMEPAD_A),
                                  ("B", vg.XUSB_BUTTON.XUSB_GAMEPAD_B),
                                  ("X", vg.XUSB_BUTTON.XUSB_GAMEPAD_X),
                                  ("Y", vg.XUSB_BUTTON.XUSB_GAMEPAD_Y),
                                  ("LB", vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER),
                                  ("RB", vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER),
                                  ("START", vg.XUSB_BUTTON.XUSB_GAMEPAD_START),
                                  ("BACK", vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK),
                                  ("GUIDE", vg.XUSB_BUTTON.XUSB_GAMEPAD_GUIDE)]:
            if controller_state[btn]:
                gamepad.press_button(button_const)
            else:
                gamepad.release_button(button_const)
        # D-Pad
        dpad_map = {
            0: None,  # neutral
            1: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
            2: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
            3: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
            4: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT
        }
        dpad_value = dpad_map[controller_state["DPAD"]]
        if dpad_value:
            gamepad.press_button(dpad_value)
        else:
            gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
            gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
            gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
            gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        # Apply update
        gamepad.update()
        time.sleep(0.01)

# Thread to run controller update
threading.Thread(target=update_controller, daemon=True).start()

# Keyboard event handlers
def on_press(key):
    try:
        k = key.char.lower()
    except AttributeError:
        k = key.name
    if k in key_map:
        controller_state[key_map[k][0]] = key_map[k][1]

def on_release(key):
    try:
        k = key.char.lower()
    except AttributeError:
        k = key.name
    if k in release_map:
        controller_state[release_map[k][0]] = release_map[k][1]

# Start keyboard listener
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
