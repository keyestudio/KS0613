# File name: fire_fan
# Function: Flame triggers the fan and a red warning
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC, PWM
import time

FLAME_PIN = 35
FAN_IN_PLUS = 13
FAN_IN_MINUS = 14
R_PIN, G_PIN, B_PIN = 17, 25, 26
PWM_FREQ = 490

flame = ADC(Pin(FLAME_PIN))
flame.atten(ADC.ATTN_11DB)
fan_dir = Pin(FAN_IN_PLUS, Pin.OUT, value=0)   # IN+ low = forward blow
fan = PWM(Pin(FAN_IN_MINUS), freq=PWM_FREQ, duty=0)
red = PWM(Pin(R_PIN), freq=PWM_FREQ, duty=0)
green = PWM(Pin(G_PIN), freq=PWM_FREQ, duty=0)
blue = PWM(Pin(B_PIN), freq=PWM_FREQ, duty=0)


def pwm8(pin, value):                    # 0~255 -> 0~1023 duty
    pin.duty(value * 1023 // 255)


pwm8(fan, 0)
pwm8(red, 0)
pwm8(green, 60)                          # standby green
pwm8(blue, 0)
print("smart fire-extinguish fan start")
while True:
    raw = flame.read()
    print("Flame: {} voltage: {:.2f}".format(raw, raw * 3.3 / 4095))
    if raw < 500:
        print("detect flame -> fan ON, Red LED alarm")
        pwm8(fan, 255)
        pwm8(red, 255)
        pwm8(green, 0)
        pwm8(blue, 0)
        time.sleep_ms(200)
    else:
        print("safe -> fan stop, Green LED standby")
        pwm8(fan, 0)
        pwm8(red, 0)
        pwm8(green, 60)
        pwm8(blue, 0)
    time.sleep_ms(50)
