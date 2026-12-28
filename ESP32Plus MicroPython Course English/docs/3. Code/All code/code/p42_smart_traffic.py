# File name: smart_traffic
# Function: Traffic light state machine with countdown display and next-state button
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
from tm1650 import TM1650
import time

RED_PIN, YELLOW_PIN, GREEN_PIN = 26, 25, 17
KEY_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

red = Pin(RED_PIN, Pin.OUT)
yellow = Pin(YELLOW_PIN, Pin.OUT)
green = Pin(GREEN_PIN, Pin.OUT)
key = Pin(KEY_PIN, Pin.IN, Pin.PULL_UP)
display = TM1650(CLK_PIN, DIO_PIN)

# state: 0 = red, 1 = green, 2 = yellow
state = 0
remaining = 5
last_tick = time.ticks_ms()


def next_state():
    global state, remaining, last_tick
    state = (state + 1) % 3
    remaining = 5
    if state == 2:
        remaining = 2
    last_tick = time.ticks_ms()


print("Smart traffic light ready")
while True:
    if time.ticks_diff(time.ticks_ms(), last_tick) >= 1000:
        last_tick = time.ticks_ms()
        remaining -= 1
        if remaining < 1:
            state = (state + 1) % 3
            remaining = 5
            if state == 2:
                remaining = 2
        print(remaining)

    if key.value() == 0:
        next_state()
        print("Button -> next state")
        time.sleep_ms(300)

    red.value(0)
    yellow.value(0)
    green.value(0)
    if state == 0:
        red.value(1)
    elif state == 1:
        green.value(1)
    else:
        yellow.value(1)
    display.show(remaining)
    time.sleep_ms(20)
