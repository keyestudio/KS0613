# File name: rgb_led
# Function: RGB module lights red, green, blue in turn, 1s each
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

RED_PIN, GREEN_PIN, BLUE_PIN = 17, 25, 26

red = PWM(Pin(RED_PIN), freq=1000)
green = PWM(Pin(GREEN_PIN), freq=1000)
blue = PWM(Pin(BLUE_PIN), freq=1000)


def set_color(r, g, b):          # 0~255 -> 0~1023 duty
    red.duty(r * 1023 // 255)
    green.duty(g * 1023 // 255)
    blue.duty(b * 1023 // 255)


set_color(0, 0, 0)
while True:
    set_color(255, 0, 0)
    print("RED R=255 G=0 B=0")
    time.sleep_ms(1000)

    set_color(0, 255, 0)
    print("GREEN R=0 G=255 B=0")
    time.sleep_ms(1000)

    set_color(0, 0, 255)
    print("BLUE R=0 G=0 B=255")
    time.sleep_ms(1000)
