# File name: hall_sensor
# Function: Hall sensor: LED on when magnet detected (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

hall = Pin(33, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Hall sensor ready")
while True:
    if hall.value() == 0:
        led.value(1)
        print("Magnet detected")
    else:
        led.value(0)
        print("No magnet")
    time.sleep_ms(200)
