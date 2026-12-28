# File name: touch_sensor
# Function: Touch the pad to light the LED, release to turn it off
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

TOUCH_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

touch = Pin(TOUCH_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

last_state = 0
print("ready, touch the pad...")
while True:
    if touch.value() == 1:
        led.value(1)
        if last_state == 0:
            print("Touched - LED ON")
            last_state = 1
    else:
        led.value(0)
        if last_state == 1:
            print("Released - LED OFF")
            last_state = 0
    time.sleep_ms(20)
