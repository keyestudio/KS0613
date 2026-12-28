# File name: lm35
# Function: Read the ambient temperature from LM35
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

lm35 = ADC(Pin(35))
lm35.atten(ADC.ATTN_11DB)

print("LM35 temperature sensor ready!")
while True:
    raw = lm35.read()
    temp = raw * 3.3 / 4095 * 100      # LM35: 10mV/C
    print("Temperature: {:.2f} C".format(temp))
    time.sleep(1)
