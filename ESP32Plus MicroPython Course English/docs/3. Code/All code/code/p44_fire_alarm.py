# File name: rain_detector
# Function: Steam sensor detects rain and triggers the buzzer
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

BUZZER_PIN = 25
buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)

print("Rain Detector Ready")
while True:
    raw = steam.read()
    print(raw)
    if raw // 10 > 60:
        print(">>> RAIN DETECTED")
        buzzer.value(1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(200)
    time.sleep_ms(50)
