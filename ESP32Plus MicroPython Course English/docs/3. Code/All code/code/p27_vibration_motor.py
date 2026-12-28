# File name: vibration_motor
# Function: Vibrates 0.5s, rests 1s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

motor = Pin(25, Pin.OUT)

print("Vibration motor ready!")
while True:
    motor.value(1)
    print("Vibration ON")
    time.sleep_ms(500)
    motor.value(0)
    print("Vibration OFF")
    time.sleep_ms(1000)
