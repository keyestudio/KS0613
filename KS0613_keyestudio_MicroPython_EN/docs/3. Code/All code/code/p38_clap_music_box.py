# File name: clap_music_box
# Function: A clap plays a four-note tune and flashes the 6812 RGB LEDs
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC, PWM
import neopixel
import time

SOUND_PIN = 35
BUZZER_PIN = 25
RGB_PIN = 26
RGB_COUNT = 4
BRIGHTNESS = 60            # same as KidsBlock brightness 60 (0~255)

sound = ADC(Pin(SOUND_PIN))
sound.atten(ADC.ATTN_11DB)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)
np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
np.fill((0, 0, 0))
np.write()

NOTES = (
    ((BRIGHTNESS, 0, 0), 523),
    ((0, BRIGHTNESS, 0), 659),
    ((0, 0, BRIGHTNESS), 784),
    ((BRIGHTNESS, BRIGHTNESS, 0), 1047),
)

last_clap = time.ticks_ms()
print("clap down hand try !")
while True:
    raw = sound.read()
    now = time.ticks_ms()
    if raw // 10 > 70 and time.ticks_diff(now, last_clap) > 500:
        last_clap = now
        print("clap ! play music")
        for color, freq in NOTES:
            np.fill(color)
            np.write()
            buzzer.freq(freq)
            buzzer.duty(512)
            time.sleep_ms(150)
            buzzer.duty(0)              # 150ms sound + 150ms rest, same as KidsBlock
            time.sleep_ms(150)
        buzzer.duty(0)
    time.sleep_ms(30)
