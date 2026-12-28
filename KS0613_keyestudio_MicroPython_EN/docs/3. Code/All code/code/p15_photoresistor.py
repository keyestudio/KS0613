# File name: photoresistor
# Function: Read light value; LED on when value < 99, off when >= 99
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

light = ADC(Pin(35))
light.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Light sensor ready!")
while True:
    value = light.read() * 512 // 8190
    if value < 99:
        led.value(1)
        print("Light value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Light value: {} -> LED OFF".format(value))
    time.sleep_ms(200)
