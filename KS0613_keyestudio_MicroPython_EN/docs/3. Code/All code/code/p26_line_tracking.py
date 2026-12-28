# File name: line_tracking
# Function: Read line sensor; LED on when reading * 0.1 > 50
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

line = ADC(Pin(35))
line.atten(ADC.ATTN_11DB)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Line tracking sensor ready!")
while True:
    raw = line.read()
    if raw * 0.1 > 50:
        led.value(1)
        print("Sensor = {} -> black line".format(raw))
    else:
        led.value(0)
        print("Sensor = {} -> white bottom".format(raw))
    time.sleep_ms(200)
