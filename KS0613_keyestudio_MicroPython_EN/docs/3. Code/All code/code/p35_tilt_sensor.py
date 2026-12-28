# File name: tilt_sensor
# Function: Tilt sensor: LED on when tilted (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

tilt = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Tilt sensor ready")
while True:
    if tilt.value() == 0:
        led.value(1)
        print("TILT! Tilted")
    else:
        led.value(0)
        print("Level - flat")
    time.sleep_ms(200)
