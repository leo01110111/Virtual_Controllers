==xbox.py==
Dependencies:
- pynput
- vgamepad

Features

    Left stick: W A S D

    Right stick: I J K L

    Triggers: Q = L2, E = R2

    Buttons: U = A, O = B, H = X, Y = Y

    Bumpers: Z = L1, X = R1

    D-Pad: Arrow keys

    Start / Back / Guide: Enter = START, Backspace = BACK, G = GUIDE

Works with any program reading /dev/input/js0
- Any futher keyboard input after execution will be sent through the channel as xbox control commands

Run with:
sudo python3 xbox.py

- if you're using conda, then you need to make sure input is accessible by user

