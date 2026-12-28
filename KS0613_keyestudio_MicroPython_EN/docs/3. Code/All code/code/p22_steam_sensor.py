# File name: steam_sensor
# Function: Read steam level; LED on when raw > 500
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Steam sensor ready!")
while True:
    raw = steam.read()
    if raw > 500:
        led.value(1)
        print("Steam: {} -> STEAM DETECTED".format(raw))
    else:
        led.value(0)
        print("Steam: {} -> dry".format(raw))
    time.sleep_ms(500)
