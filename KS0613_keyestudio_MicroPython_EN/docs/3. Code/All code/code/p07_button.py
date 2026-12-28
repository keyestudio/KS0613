# File name: button
# Function: Toggle the module LED on each press (press once ON, press again OFF)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

BUTTON_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
led = Pin(LED_PIN, Pin.OUT)

last_state = 1          # last button level: 1 = released, 0 = pressed
press_count = 0         # total presses
print("Button test start")
while True:
    state = button.value()
    if state == 0 and last_state == 1:       # pressed this round, released last round
        press_count += 1
        if press_count % 2 == 1:             # odd press -> ON, even press -> OFF
            led.value(1)
            print("LED ON")
        else:
            led.value(0)
            print("LED OFF")
        print("Press times:")
        print(press_count)
    last_state = state
    time.sleep_ms(20)
