# File name: water_level
# Function: Read water level; LED off when raw < 300
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

water = ADC(Pin(35))
water.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Water level sensor ready!")
while True:
    raw = water.read()
    if raw < 300:
        led.value(0)
        print("Water level: {} -> Low water! Please add water.".format(raw))
    else:
        led.value(1)
        print("Water level: {} -> water OK".format(raw))
    time.sleep_ms(500)
