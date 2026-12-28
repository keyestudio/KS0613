# File name: potentiometer
# Function: Read the knob (ADC/percent), light LED when value above 512
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

pot = ADC(Pin(35))
pot.atten(ADC.ATTN_11DB)       # range extended to about 0~3.3V

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Potentiometer Ready!")
while True:
    raw = pot.read()                       # 0~4095
    value = raw * 1023 // 4095             # scale to 0~1023
    percent = raw * 100 // 4095            # scale to 0~100
    print("ADC =", value, " Percent =", percent, "%")
    if value * 0.1 > 51.2:
        led.value(1)
        print(" -> LED ON")
    else:
        led.value(0)
        print(" -> LED OFF")
    time.sleep_ms(200)
