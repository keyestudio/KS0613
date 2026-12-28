# File name: obstacle_avoid
# Function: Obstacle detected lights the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Obstacle avoidance sensor ready!")
while True:
    state = sensor.value()
    if state == 0:                 # LOW = obstacle detected
        led.value(1)
        print("S = {} -> Obstacle detected".format(state))
    else:
        led.value(0)
        print("S = {} -> clear".format(state))
    time.sleep_ms(200)
