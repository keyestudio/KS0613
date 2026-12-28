# File name: rotary_encoder
# Function: Turn clockwise to count up, counterclockwise to count down
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

CLK_PIN, DT_PIN = 25, 13   # CLK (A) -> GPIO25, DT (B) -> GPIO13

clk = Pin(CLK_PIN, Pin.IN, Pin.PULL_UP)
dt = Pin(DT_PIN, Pin.IN, Pin.PULL_UP)

count = 0
last_clk = clk.value()

print("Rotary encoder ready! Turn the knob.")
while True:
    c = clk.value()
    if c == 0 and last_clk == 1:                 # one falling edge
        count += 1 if dt.value() == 1 else -1
        print("Count =", count)
    last_clk = c
    time.sleep_ms(10)
