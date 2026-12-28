# File name: joystick_wand
# Function: Joystick direction changes the 6812 LED color and the buzzer pitch
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import ADC, Pin, PWM
import neopixel
import time

adc_x = ADC(Pin(35))
adc_y = ADC(Pin(34))
adc_x.atten(ADC.ATTN_11DB)
adc_y.atten(ADC.ATTN_11DB)

RGB_PIN = 25
BUZZER_PIN = 26
RGB_COUNT = 4

np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)


def show(color, freq):
    np.fill(color)
    np.write()
    buzzer.freq(freq)
    buzzer.duty(512)


print("joystick magic wand start")
while True:
    x = adc_x.read()            # 0~4095
    y = adc_y.read()            # 0~4095

    if x // 40 > 65:
        show((255, 0, 0), 523)          # right -> red
    elif x // 30 < 50:
        show((0, 255, 0), 659)          # left  -> green
    elif y // 40 > 65:
        show((0, 0, 255), 784)          # -> blue
    elif y // 30 < 50:
        show((255, 255, 0), 1047)       # -> yellow
    else:
        np.fill((0, 0, 0))
        np.write()
        buzzer.duty(0)
    time.sleep_ms(100)
