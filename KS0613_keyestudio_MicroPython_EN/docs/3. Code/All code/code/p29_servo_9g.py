# File name: servo_9g
# Function: Servo turns to 0 deg and 180 deg alternately (180-degree servo)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

SERVO_PIN = 13
servo = PWM(Pin(SERVO_PIN), freq=50)


def set_angle(angle):
    # 0~180 deg -> duty 25~128 (0.5~2.5 ms at 50 Hz), same as map(angle,0,180,25,128)
    duty = 25 + angle * 103 // 180
    servo.duty(duty)


print("9G Servo ready!")
while True:
    set_angle(0)
    print("Servo: 0 deg")
    time.sleep(1)
    set_angle(180)
    print("Servo: 180 deg")
    time.sleep(1)
