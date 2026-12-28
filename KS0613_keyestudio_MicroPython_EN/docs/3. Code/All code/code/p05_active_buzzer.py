# File name: active_buzzer
# Function: Beeps three times, then pauses 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

BUZZER_PIN = 25

buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)

while True:
    for i in range(3):
        buzzer.value(1)
        print("Beep", i + 1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(300)
    print("Pause 2s")
    time.sleep(2)
