# File name: ultrasonic
# Function: Measure distance; LED on when 0 < distance < 10 cm
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, time_pulse_us
import time

TRIG_PIN, ECHO_PIN = 5, 13
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)


def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)   # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000               # 0.0343cm/us / 2


print("Ultrasonic sensor ready!")
while True:
    cm = read_distance_cm()
    if 0 < cm < 10:
        led.value(1)
        print("Distance: {} cm -> too close!".format(cm))
    else:
        led.value(0)
        print("Distance: {} cm -> clear".format(cm))
    time.sleep_ms(200)
