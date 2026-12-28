# File name: reed_switch
# Function: Reed switch: LED on when magnet close (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

reed = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Reed switch ready. Bring a magnet close!")
while True:
    if reed.value() == 0:
        led.value(1)
        print("Magnet detected -> LED ON")
    else:
        led.value(0)
        print("No magnet -> LED OFF")
    time.sleep_ms(200)
