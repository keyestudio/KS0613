# File name: encoder_arm
# Function: Turn the encoder to move the servo arm; angle is shown on the 4-digit display
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
from tm1650 import TM1650
import time

PIN_ENC_A, PIN_ENC_B = 14, 13
PIN_SERVO = 26
PIN_CLK, PIN_DIO = 22, 21

enc_a = Pin(PIN_ENC_A, Pin.IN, Pin.PULL_UP)
enc_b = Pin(PIN_ENC_B, Pin.IN, Pin.PULL_UP)
servo = PWM(Pin(PIN_SERVO), freq=50)
display = TM1650(PIN_CLK, PIN_DIO)


def set_angle(angle):
    duty = 25 + angle * 103 // 180          # map(angle, 0, 180, 25, 128)
    servo.duty(duty)


last_ab = (enc_a.value() << 1) | enc_b.value()
step = 0
angle = 0
last_angle = -1
print("Encoder arm ready")
while True:
    ab = (enc_a.value() << 1) | enc_b.value()
    if ab != last_ab:
        a0, b0 = last_ab >> 1, last_ab & 1
        a1, b1 = ab >> 1, ab & 1
        delta = (a0 ^ b1) - (b0 ^ a1)       # +1 / -1 per quadrature edge
        step += delta
        if step >= 4:                       # 4 edges = 1 detent = 30 deg
            angle = min(180, angle + 30)
            step -= 4
        elif step <= -4:
            angle = max(0, angle - 30)
            step += 4
        last_ab = ab
    if angle != last_angle:
        set_angle(angle)
        display.show(angle)
        print(angle)
        last_angle = angle
    time.sleep_ms(2)
