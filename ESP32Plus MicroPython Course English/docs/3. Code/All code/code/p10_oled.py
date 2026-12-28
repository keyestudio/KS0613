# File name: oled
# Function: OLED shows an increasing counter (COUNT + number)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, I2C
import ssd1306, framebuf, time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

def big(text, x, y, s=2):                 # enlarge the 8x8 font s times
    w = 8 * len(text)
    fb = framebuf.FrameBuffer(bytearray(w), w, 8, framebuf.MONO_VLSB)
    fb.text(text, 0, 0, 1)
    for cx in range(w):
        for cy in range(8):
            if fb.pixel(cx, cy):
                oled.fill_rect(x + cx*s, y + cy*s, s, s, 1)

count = 0
while True:
    oled.fill(0)
    big("COUNT", 0, 0)                    # yellow band (rows 0-15)
    big(str(count), 0, 20)                # blue area (from row 20)
    oled.show()
    count += 1
    time.sleep_ms(500)
