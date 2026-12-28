# File name: ir_receiver
# Function: Detect IR remote signal and flash the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

IR_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
ir = Pin(IR_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

print("IR receiver ready!")
while True:
    if ir.value() == 0:
        print("IR signal detected -> LED ON")
        led.value(1)
        time.sleep_ms(250)
        led.value(0)
        time.sleep_ms(50)
    time.sleep_ms(5)
