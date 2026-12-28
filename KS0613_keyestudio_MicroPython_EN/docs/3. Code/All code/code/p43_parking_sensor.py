# File name: parking_sensor
# Function: Ultrasonic distance on the 4-digit display; motor vibrates when closer than 10 cm
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, time_pulse_us
from tm1650 import TM1650
import time

TRIG_PIN, ECHO_PIN = 5, 13
MOTOR_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
motor = Pin(MOTOR_PIN, Pin.OUT, value=0)
display = TM1650(CLK_PIN, DIO_PIN)


def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)     # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000                 # 0.0343cm/us / 2


print("reverse radar start")
while True:
    dist = read_distance_cm()
    print(dist)
    try:
        display.show(dist)
    except OSError:
        print("TM1650 display error")  # keep measuring and alarming

    if 0 < dist < 10:
        motor.value(1)
        time.sleep_ms(100)
        motor.value(0)
    time.sleep_ms(60)
