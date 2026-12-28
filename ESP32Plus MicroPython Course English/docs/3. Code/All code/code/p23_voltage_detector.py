# File name: voltage_detector
# Function: Measure voltage; LED on when measured voltage < 4.5V
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

adc = ADC(Pin(35))
adc.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Voltage sensor ready!")
while True:
    raw = adc.read()
    measured = raw * 3.3 / 4095 * 5
    if measured < 4.5:
        led.value(1)
        print("Measured: {:.2f} V -> LOW VOLTAGE".format(measured))
    else:
        led.value(0)
        print("Measured: {:.2f} V -> OK".format(measured))
    time.sleep_ms(500)
