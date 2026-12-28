# File name: joystick
# Function: Read raw joystick X/Y and button state; press the stick to light the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import ADC, Pin
import time

x_adc = ADC(Pin(35))
y_adc = ADC(Pin(34))
x_adc.atten(ADC.ATTN_11DB)
y_adc.atten(ADC.ATTN_11DB)

button = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Joystick ready!")
while True:
    x = x_adc.read()          # 0~4095
    y = y_adc.read()          # 0~4095
    if button.value() == 0:
        led.value(1)
        state = "PRESSED"
    else:
        led.value(0)
        state = "RELEASED"
    print("X: {}  Y: {}  Button: {}".format(x, y, state))
    time.sleep_ms(200)
