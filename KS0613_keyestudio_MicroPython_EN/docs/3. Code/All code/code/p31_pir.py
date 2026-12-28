# File name: pir
# Function: PIR warm-up 30s, then LED on when motion detected
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

pir = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("PIR warming up 30s...")
time.sleep(30)
print("Warm-up done. Start monitoring.")

while True:
    if pir.value() == 1:
        led.value(1)
        print(">>> Motion detected!")
    else:
        led.value(0)
        print("No motion")
    time.sleep_ms(100)
