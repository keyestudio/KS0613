# File name: white_led
# Function: White LED blinks 1s on / 1s off
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

LED_PIN = 25

led = Pin(LED_PIN, Pin.OUT)
print("White LED module ready")

while True:
    led.value(1)
    print("LED ON")
    time.sleep_ms(1000)
    led.value(0)
    print("LED OFF")
    time.sleep_ms(1000)
