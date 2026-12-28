# File name: rgb_module
# Function: 4 x 6812 RGB LEDs show red, green, blue in turn, 1s each
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

import machine
import neopixel
import time

DATA_PIN = 25
NUMPIXELS = 4
BRIGHTNESS = 80            # brightness baseline 80

np = neopixel.NeoPixel(machine.Pin(DATA_PIN), NUMPIXELS)
np.fill((0, 0, 0))
np.write()

COLORS = (
    ("RED", (BRIGHTNESS, 0, 0)),
    ("GREEN", (0, BRIGHTNESS, 0)),
    ("BLUE", (0, 0, BRIGHTNESS)),
)

print("6812 RGB module test start")
while True:
    for name, color in COLORS:
        np.fill(color)
        np.write()
        print(name)
        time.sleep(1)
