# File name: motor_130
# Function: PWM speed control: low speed -> high speed -> stop
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

MOTOR_IN_PLUS = 25
MOTOR_IN_MINUS = 26
PWM_FREQ = 490

motor = PWM(Pin(MOTOR_IN_PLUS), freq=PWM_FREQ, duty=0)
motor_dir = Pin(MOTOR_IN_MINUS, Pin.OUT)
motor_dir.value(0)  # IN- low = forward


def set_speed(pwm_8bit):                 # 0~255 -> 0~1023 duty
    motor.duty(pwm_8bit * 1023 // 255)


print("130 motor ready!")
while True:
    set_speed(120)
    print("Low speed (PWM 120)")
    time.sleep(2)
    set_speed(255)
    print("High speed (PWM 255)")
    time.sleep(2)
    set_speed(0)
    print("Stop (PWM 0)")
    time.sleep(1)
