# File name: knock_sensor
# Function: Falling edge triggers LED flash 0.2s and one print
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

knock = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Knock sensor ready!")
last_state = knock.value()
while True:
    state = knock.value()
    if last_state == 1 and state == 0:      # falling edge = knocked
        led.value(1)
        print("Knock detected!")
        time.sleep_ms(200)
        led.value(0)
    last_state = state
    time.sleep_ms(20)
