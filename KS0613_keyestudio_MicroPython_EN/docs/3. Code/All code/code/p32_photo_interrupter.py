# File name: photo_interrupter
# Function: Photo-interrupter sensor: LED on when beam blocked
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Photo-interrupter ready!")
while True:
    if sensor.value() == 0:
        print("Clear - HIGH  -> LED OFF")
        led.value(0)
    else:
        print("Blocked - LOW  -> LED ON")
        led.value(1)
    time.sleep_ms(200)
