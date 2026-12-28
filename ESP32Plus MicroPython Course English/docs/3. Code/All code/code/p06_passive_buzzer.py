# File name: passive_buzzer
# Function: Plays the C major scale (8 notes), then rests 1s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

BUZZER_PIN = 25

buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)

NOTES = (262, 294, 330, 349, 392, 440, 494, 523)

print("passive buzzer scale test start")
while True:
    for freq in NOTES:
        buzzer.freq(freq)
        buzzer.duty(512)
        time.sleep_ms(400)
        buzzer.duty(0)
        time.sleep_ms(400)
    print("one round scale end, rest 1 s")
    time.sleep(1)
