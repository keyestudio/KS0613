# File name: traffic_light
# Function: Red 2s, yellow 1s, green 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

red = Pin(26, Pin.OUT)
yellow = Pin(25, Pin.OUT)
green = Pin(17, Pin.OUT)

while True:
    red.value(1)
    print("RED 2s")
    time.sleep_ms(2000)
    red.value(0)

    yellow.value(1)
    print("YELLOW 1s")
    time.sleep_ms(1000)
    yellow.value(0)

    green.value(1)
    print("GREEN 2s")
    time.sleep_ms(2000)
    green.value(0)
