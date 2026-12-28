# File name: sound_sensor
# Function: Read sound value; LED on when value > 70
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

sound = ADC(Pin(35))
sound.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Sound sensor ready!")
while True:
    raw = sound.read()
    value = raw * 1023 // 4095
    if value > 70:
        led.value(1)
        print("Sound value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Sound value: {} -> LED OFF".format(value))
    time.sleep_ms(100)
