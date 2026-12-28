# Project 45: The Little Weather Presenter

## Overview

A small weather station combines temperature and humidity readings, a screen, and colorful lights. In this project, a DHT11 (data pin GPIO33) measures temperature and humidity, and an OLED (SCL GPIO22, SDA GPIO21) displays three lines in large text at 2× size: `Weather:`, `Temp:temperature`, `Humi:humidity`. The serial output simultaneously prints the temperature and humidity. The RGB module (GPIO17/25/26) changes color according to the temperature: blue below 18℃, green from 18–28℃, and red above 28℃.

## Required Components

Before starting, tidy up your work surface and straighten the jumper wires so they do not get tangled. The ESP32 PLUS development board, RGB module, OLED module, jumper wires, and Type-C USB cable have all been used repeatedly in the previous several dozen lessons, so this project will not repeat their basic usage. This project uses three components together: the temperature and humidity sensor “feels the air,” the OLED screen “reads the numbers out,” and the RGB module “uses colors to tell you whether it feels comfortable.”

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×11 |
| ![Temperature and Humidity Sensor](../media/KS6033.jpg) | ![OLED Display Module](../media/MD0807.jpg) | ![RGB Module](../media/KS6074.jpg) |
| Temperature and humidity sensor ×1 | OLED display module ×1 | RGB module ×1 |

**Component Description**: The main control board is the ESP32 PLUS development board; this project mainly uses a temperature and humidity sensor, an OLED display module, and an RGB module. For extended operation, we recommend adding an external power supply and connecting it to the development board.

Before connecting them, take a look at the “identity information” for the three modules so you know what’s what and can connect them with confidence:

| Component | Operating Voltage | Measurement Range / Output Capability | Accuracy / Resolution | Interface Type | Pin Definitions |
|---|---|---|---|---|---|
|  Temperature and Humidity Sensor | 3.3～5V (connect to 5V in the POWER area) | Temperature 0～50℃; humidity 20～90%RH | Temperature ±2℃, resolution 1℃; humidity ±5%RH, resolution 1%RH | Single-wire digital output (one data wire) | S=data, V=power, G=ground |
|  OLED Display Module | 3.3～5V | 128×64-pixel monochrome display | Characters 8×8 pixels, can be enlarged 2× in software | I2C (default address 0x3C) | GND, VCC, SCL, SDA |

⚠️ A quick reminder: If your module's silkscreen says DHT22 or AM2302, it has a wider measurement range (about -40～80℃, 0～100%RH). Just replace `dht.DHT11` with `dht.DHT22` in the program; no other code needs to be changed. Also, some RGB modules have an extra V or VCC pin. Refer to the module specifications and wiring diagram to decide whether to connect it, and do not connect it to 5V arbitrarily.

## How It Works

![Temperature and Humidity Sensor Principles](../media/KS6033.png)

![OLED Light-Emitting Principles](../media/MD0807.gif)

The program reads the DHT11 (GPIO33) every 2 seconds, then sends the temperature and humidity to three places at the same time:

- **Serial port**: `Temp: xx.x C | Humi: xx.x %`;
- **OLED screen**: The first line `Weather:`, the second line `Temp:` plus the temperature, and the third line `Humi:` plus the humidity; use `big()` to enlarge the 8×8 dot-matrix characters by 2 times, making each line about 16 pixels high. Set the three Y positions to 0, 20, and 40, respectively. Communicate via I2C (SCL=GPIO22, SDA=GPIO21, address 0x3C);
- **RGB module**: Change the color according to the temperature—blue (0,0,200) below 18 ℃, red (200,0,0) above 28 ℃, and green (0,200,0) between 18 and 28 ℃.

The RGB channels use a PWM frequency of 490 Hz. Convert brightness values from 0 to 255 to duty values using `value * 1023 // 255`. At startup, first print `Weather Station Ready` to the serial port.

A small weather station combines temperature and humidity readings, a screen, and colorful lights. In this project, a DHT11 (data pin GPIO33) measures temperature and humidity, and an OLED (SCL GPIO22, SDA GPIO21) displays three lines in large text at 2× size: `Weather:`, `Temp:temperature`, `Humi:humidity`. The serial output simultaneously prints the temperature and humidity. The RGB module (GPIO17/25/26) changes color according to the temperature: blue below 18℃, green from 18–28℃, and red above 28℃.

In the program implementation, read the DHT11 (GPIO33) temperature and humidity every 2 seconds: use the OLED (SCL GPIO22, SDA GPIO21) to display three lines in text enlarged by 2 times: `Weather:`, `Temp:temperature`, and `Humi:humidity`; print Temp/Humi to the serial port. The RGB LED (GPIO17/25/26) is blue below 18℃, green from 18 to 28℃, and red above 28℃.

Import Pin, I2C, and PWM: control pin levels; drive I2C devices; output PWM signals.

`i2c`: SCL GPIO22, SDA GPIO21, 400 kHz; `oled` creates a 128×64 OLED display; `sensor` is a DHT11 on GPIO33.

`PWM_FREQ = 490`: The red (GPIO17), green (GPIO25), and blue (GPIO26) PWM channels share a frequency, with an initial value of 0.

The DHT11 outputs 40 bits of data over a single bus, including a checksum bit; discard the data and read again if the checksum fails. The OLED writes to video memory page by page and then refreshes the entire screen. Clear the screen before updating text to prevent old characters from remaining. Reversing SDA and SCL or using an address other than 0x3C will cause the screen to remain blank; the three RGB PWM channels share a frequency, and to change the brightness, you only need to change the duty cycle.
## Wiring Instructions

The wiring is simple: follow two lines, “power” and “signals.” Connect the temperature and humidity sensor's V pin to 5V in the POWER area, the OLED's VCC to the 5V pin header at the top, and GND to GND. The signal pins each use an available GPIO. The temperature and humidity sensor uses a single bus and needs only one signal wire. The OLED uses I2C; on the ESP32 PLUS, GPIO21 is used by default for SDA and GPIO22 for SCL. The RGB module needs three signal wires. We will use GPIO17, GPIO25, and GPIO26; all three pins can output PWM, so you can adjust them to produce different colors.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Temperature and humidity sensor S | GPIO33 | Single-bus data pin; one wire is used both to send commands and receive data |
| Temperature and humidity sensor V | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| Temperature and humidity sensor G | GND | Common ground; without a ground connection, the data definitely cannot be read |
| OLED VCC | 5V pin header at the top | Connect to the 5V pin header at the top as shown in the wiring diagram |
| OLED GND | GND | Common ground |
| OLED SCL | GPIO22 | I2C clock line |
| OLED SDA | GPIO21 | I2C data line |
| RGB R | GPIO17 | Red channel; PWM adjusts brightness |
| RGB G | GPIO25 | Green channel |
| RGB B | GPIO26 | Blue channel |
| RGB GND | GND | Common ground for the three-color LED |

A few common pitfalls to watch out for:

First, connect the temperature and humidity sensor's V pin to 5V in the POWER area, and the OLED's VCC to the 5V pin header at the top. Do not connect signal pins to power.

After connecting everything, check the table above from start to finish and say aloud, “S to GPIO33, V to 5V, G to GND…” Confirm that every pin is connected correctly, then plug in the USB cable.

![Wiring Diagram](../media/p45_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p45_flowchart.png)

**Flow summary**: Every 2 s the main loop reads the DHT11: on a read exception it simply delays and retries; on success it sets RGB by '<18 blue, >28 red, else green', prints temperature and humidity to Serial and refreshes the title, temperature and humidity lines on the OLED in 2x enlarged font.

## Example Program
This program reads the DHT11 (GPIO33) temperature and humidity every 2 seconds: the OLED (SCL GPIO22, SDA GPIO21) displays `Weather:`, `Temp:Temperature`, and `Humi:Humidity` in three lines of text at 2× size; the serial monitor prints Temp/Humi; the RGB LED is blue below 18°C, green at 18–28°C, and red above 28°C (GPIO17/25/26).

> Before running the program, upload `lib/ssd1306.py` to the root directory of the development board. If you don't know how to upload it, see [MicroPython Tutorial 1.8 Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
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
```

## Code Explanation





This program reads the DHT11 (GPIO33) temperature and humidity every 2 seconds: the OLED (SCL GPIO22, SDA GPIO21) displays `Weather:`, `Temp:Temperature`, and `Humi:Humidity` in three lines of text at 2× size; the serial monitor prints Temp/Humi; the RGB LED is blue below 18°C, green at 18–28°C, and red above 28°C (GPIO17/25/26).

**1. Initialize I2C, OLED, DHT11, and RGB LED**

```python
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
```

*   Import Pin, I2C, and PWM: control pin levels; drive I2C devices; output PWM signals.
*   Import the ssd1306 driver to control the OLED screen, and import framebuf to enlarge bitmap text.
*   Import the dht driver to read the DHT11 temperature and humidity.
*   Import the time module for delays and timing.
*   `i2c`: SCL GPIO22, SDA GPIO21, 400 kHz; `oled` creates a 128×64 OLED screen; `sensor` is the DHT11 on GPIO33.
*   `PWM_FREQ = 490`: PWM for the red (GPIO17), green (GPIO25), and blue (GPIO26) channels shares one frequency, with an initial value of 0.

**2. `set_color()` and `big()`: Color settings and 2× text**

```python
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
```

*   `set_color(r, g, b)` converts brightness from 0–255 to a duty cycle from 0–1023.
*   `big(text, x, y, s=2)`: Use `framebuf` to draw 8×8 bitmap characters into a buffer, then enlarge each lit pixel according to `s×s` into `(x, y)`, making the screen text larger and clearer.

**3. Main loop: Read temperature and humidity, set the color according to temperature, and refresh the OLED**

```python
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
```

*   `try ... except OSError` wraps the DHT11 reading: if reading fails, wait 2 seconds and `continue` skip this iteration.
*   `sensor.measure()` triggers a measurement; `temperature()` and `humidity()` retrieve the temperature `t` and humidity `h`, respectively.
*   Set the color according to temperature: `t < 18` blue `(0,0,200)`, `t > 28` red `(200,0,0)`, and green otherwise `(0,200,0)`.
*   Print the temperature and humidity to the serial monitor, keeping two decimal places.
*   `oled.fill(0)` clear the screen, then use `big()` to write three lines in 2× text at Y=0, 20, and 40: `Weather:`, `Temp:` with the temperature, and `Humi:` with the humidity; `oled.show()` refresh, wait 2 seconds, then start the next iteration.

## Experiment Results
![Experimental Results](../media/p45_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. After powering on, the serial monitor prints `Weather Station Ready`, then the OLED displays the title `Weather:` in 2× text.
2. After that, it refreshes every 2 seconds: the OLED displays three lines in 2× text—`Weather:`, `Temp:Temperature`, and `Humi:Humidity`; the serial monitor simultaneously prints `Temp: Temperature C | Humi: Humidity %` (photos `Temp: 25.00 C | Humi: 95.00 %`–`28.00 C | 95.00 %`).
3. When the room temperature is between 18 and 28°C, the RGB LED displays green (G channel output 200); hold the sensor in your hand to warm it up, and it turns red above 28°C (R channel output 200); put it in a cool place to lower the temperature, and it turns blue below 18°C (B channel output 200).
4. Breathe onto the sensor, and the humidity reading will rise noticeably.

The screen displays stable temperature and humidity readings, and the RGB LED changes to the corresponding color as the temperature changes.

> The temperature and humidity readings `Temp: ... | Humi: ...` are printed in the Shell at the bottom of Thonny and refresh in sync with the OLED.

![Thonny Serial Output](../media/p45_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The OLED screen remains completely black, or only glows very faintly, and displays nothing**
Cause: In most cases, SCL and SDA have been swapped.
Solution: Disconnect the power first.

**Problem: The data on the screen and in the serial monitor occasionally stops refreshing, then resumes after a while**
Cause: If a DHT11 reading occasionally fails, the program uses `try / except OSError` to skip that iteration (wait 2 seconds before reading again), so the Shell will have one fewer line, and the OLED will keep displaying the previous content.
Solution: If it stops frequently, check that DHT S→GPIO33, V→V, and G→GND are firmly connected, and use shorter jumper wires.

**Problem: The RGB module does not light up, or the colors are exactly opposite to those specified in the code**
Cause: If it does not light up, the common pin is probably not connected to GND.
Solution: First check whether the wire for the common pin is connected to a GND female header.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
