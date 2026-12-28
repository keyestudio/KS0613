# File name: weather_station
# Function: Weather station shows temp/humidity on OLED and sets RGB by temperature
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, I2C, PWM
import ssd1306, framebuf
import dht
import time

# I2C: SCL GPIO22, SDA GPIO21
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

sensor = dht.DHT11(Pin(33))

PWM_FREQ = 490
red = PWM(Pin(17), freq=PWM_FREQ, duty=0)
green = PWM(Pin(25), freq=PWM_FREQ, duty=0)
blue = PWM(Pin(26), freq=PWM_FREQ, duty=0)


def set_color(r, g, b):                  # 0~255 -> 0~1023 duty
    red.duty(r * 1023 // 255)
    green.duty(g * 1023 // 255)
    blue.duty(b * 1023 // 255)


def big(text, x, y, s=2):                 # enlarge the 8x8 font s times
    w = 8 * len(text)
    fb = framebuf.FrameBuffer(bytearray(w), w, 8, framebuf.MONO_VLSB)
    fb.text(text, 0, 0, 1)
    for cx in range(w):
        for cy in range(8):
            if fb.pixel(cx, cy):
                oled.fill_rect(x + cx*s, y + cy*s, s, s, 1)


print("Weather Station Ready")
while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
    except OSError:
        time.sleep(2)
        continue

    if t < 18:
        set_color(0, 0,200)              # cold: blue
    elif t > 28:
        set_color(200, 0, 0)             # hot: red
    else:
        set_color(0, 200, 0)             # comfortable: green

    print("Temp: {:.2f} C | Humi: {:.2f} %".format(float(t), float(h)))

    oled.fill(0)
    big("Weather:", 0, 0)                 # 2x font, yellow band (rows 0-15)
    big("Temp:{}".format(t), 0, 20)
    big("Humi:{}".format(h), 0, 40)
    oled.show()
    time.sleep(2)
