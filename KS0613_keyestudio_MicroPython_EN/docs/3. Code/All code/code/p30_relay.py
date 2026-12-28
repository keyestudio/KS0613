# File name: relay
# Function: Toggles every 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

relay = Pin(25, Pin.OUT)
relay.value(0)

print("Relay ready!")
while True:
    relay.value(1)
    print("Relay ON")
    time.sleep(2)
    relay.value(0)
    print("Relay OFF")
    time.sleep(2)
