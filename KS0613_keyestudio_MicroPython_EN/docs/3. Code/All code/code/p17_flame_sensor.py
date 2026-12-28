# File name: flame_sensor
# Function: Read flame value; LED on (active high) when value < 400
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Flame sensor ready!")
while True:
    raw = flame.read()
    value = raw * 1023 // 4095
    if value < 400:
        led.value(1)                 # active high: HIGH lights the LED
        print("Flame: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Flame: {} -> LED OFF".format(value))
    time.sleep_ms(100)
