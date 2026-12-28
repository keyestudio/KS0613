# File name: ceramic_vibration
# Function: Read vibration level; LED on when reading > 50
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

sensor = ADC(Pin(35))
sensor.atten(ADC.ATTN_11DB)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Ceramic vibration sensor ready!")
while True:
    raw = sensor.read()
    if raw > 50:
        led.value(1)
        print("Vibration: {} -> VIBRATION!".format(raw))
    else:
        led.value(0)
        print("Vibration: {} -> quiet".format(raw))
    time.sleep_ms(100)
