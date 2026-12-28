# File name: soil_moisture
# Function: Read soil moisture; LED off when raw < 40
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

soil = ADC(Pin(34))
soil.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Soil moisture sensor ready!")
while True:
    raw = soil.read()
    if raw < 40:
        led.value(0)
        print("Soil: {} -> dry, water me".format(raw))
    else:
        led.value(1)
        print("Soil: {} -> moist, OK".format(raw))
    time.sleep(1)
