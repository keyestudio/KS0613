# Project 15: Photoresistor Module

## Overview

Hallway lights turn on and off automatically by detecting the brightness of the light. In this project, connect the photoresistor module to GPIO35 and the white LED module to GPIO2: the program reads the light level every 0.2 seconds, converts it to a value from 0~256, and prints `Light value: value -> LED ON/OFF`; when the value is less than 99 (the environment is relatively dark), the white LED module lights up, and when it is greater than or equal to 99 (the stronger the light, the higher the value), it turns off.

## Required Components

First, arrange the items you need for this project neatly on your desk. The module has only 3 pins, and inserting even one incorrectly means you will not get a reading, so check the printed labels carefully before you begin. You have used the development board, jumper wires, and USB cable in earlier lessons, so they will not be introduced again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Photoresistor module](../media/KS6026.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Photoresistor module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The main controller is an ESP32 PLUS development board; this project mainly uses a photoresistor module. For long periods of operation, we recommend adding an external power supply and connecting it to the main controller. The white LED module from Lesson 1 is also used (connect the module LED’s S to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

> If your module has an extra pin labeled DO (or D), this is the “bright/dark” digital output provided by the onboard comparator. This project does not use it, so leave it unconnected.

## Get to Know the Components

There is only one new component in this project: the photoresistor module. The development board, jumper wires, and USB cable have all been used repeatedly in earlier lessons, so we will skip their introduction.

![KS6026 pin diagram](../media/KS6026_pinout.png)

The image above shows the module’s pin locations. The actual module is usually printed with the letters S, V, and G: S stands for Signal, V for VCC (power), and G for GND (ground). On the front of the module is a small round disc with two winding, “snake-like” traces on it. This is the photoresistor itself; the transparent window in the middle is its “eye,” where light enters. There are also a few nearby surface-mount components that convert changes in the photoresistor’s resistance into changes in voltage, allowing us to take readings.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Photoresistor module |
| Operating voltage | DC 5 V |
| Control signal | Analog |
| Light-sensing element | Photoresistor (GL5528 type) |
| Output characteristic | The stronger the light, the higher the reading (voltage-divider type) |

Readings are greatly affected by ambient light and the installation angle, so measure baseline values for both bright and dark conditions before setting a threshold.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![Schematic](../media/p15_schematic.gif)

The image above is a schematic of the module circuit: the photoresistor and a fixed resistor are connected in series, and the point between them is brought out as pin S.

The module’s internal circuit is roughly as follows: power comes in through V, passes through the photoresistor, then through a fixed resistor, and finally reaches G.

The ESP32 has an ADC (analog-to-digital converter) inside. Its job is to compare the voltage on a pin with a “reference voltage” (about 3.3V), measure what fraction of the reference voltage it is, and then convert it into an integer.

You must set the attenuation (atten). The ESP32’s default ADC range is only about 0–1V. If the voltage exceeds 1V, the reading will stay stuck at 4095. We call `light.atten(ADC.ATTN_11DB)` to widen the range to about 0–3.6V so it can measure the module’s 0–3.3V output completely.

Choose the right pin. The ESP32 has two ADCs. When ADC2 is being used by Wi-Fi, its readings may be inaccurate. GPIO35, used in this project, belongs to ADC1, and this pin can only be used as an input, making it ideal for connecting a sensor without conflicting with other functions.

`ADC(Pin(35))`: Tells the program, “I want to read the voltage on pin 35.”

The raw value read back, `raw` (0–4095), is converted by `raw * 512 // 8190` into a value from 0–255: **the stronger the light, the larger the value**. The program uses 99 as the threshold: when the value is less than 99 (the environment is relatively dark), it turns on the white LED module connected to GPIO2 and prints `Light value: xx -> LED ON`; when the value is greater than or equal to 99, it turns it off and prints `-> LED OFF`. It checks every 200 milliseconds.

Import Pin, ADC: controls pin levels; reads analog values.

`light`: GPIO35 is connected to the photoresistor, and the ADC range is extended to about 0–3.3V.
## Wiring Instructions

The overall idea is simple: supply 3.3V to the module (connect V to 3V3 in the POWER area), connect the module’s ground to the development board’s ground, and then send the voltage from the S pin to GPIO35 for the ADC to read. Before connecting anything, unplug the USB cable. Working with the power off is safest.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO35 | Analog input pin, belongs to ADC1, input only |
| V (positive power) | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| G (ground) | GND | A common ground is required; otherwise, the voltage has no reference point |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ Note these three points:

1. **As shown in the wiring diagram, connect V to 3V3 in the POWER area, G to GND, and S directly to GPIO. Do not connect to 5V.**
2. **Do not mix up S, V, and G**: connect them according to the labels printed on the module. If V and G are reversed, the module will not work; if S is connected to the power supply, the development board may be damaged instantly.
3. **After connecting the wires, gently tug each one by hand** to make sure it is fully inserted and has a good connection. Erratic readings are usually caused by a poor connection.

Connect the three wires according to the table above, then check the printed labels and pin numbers on the development board again from the beginning. Once everything is correct, plug in the USB cable to power it on.

![Wiring diagram](../media/p15_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the photoresistor (GPIO35): it converts the reading to a value from 0–256, turns on the white LED module (GPIO2) when the value is less than 99, and turns it off when the value is greater than or equal to 99. It also prints the reading and the LED status.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: photoresistor
# Function: Read light value; LED on when value < 99, off when >= 99
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

light = ADC(Pin(35))
light.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Light sensor ready!")
while True:
    value = light.read() * 512 // 8190
    if value < 99:
        led.value(1)
        print("Light value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Light value: {} -> LED OFF".format(value))
    time.sleep_ms(200)
```

## Code Explanation





This program reads the photoresistor (GPIO35): it converts the reading to a value from 0–256, turns on the white LED module (GPIO2) when the value is less than 99, and turns it off when the value is greater than or equal to 99. It also prints the reading and the LED status.

**1. Initialize the photoresistor ADC and LED**

```python
from machine import Pin, ADC
import time

light = ADC(Pin(35))
light.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Light sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `light`: GPIO35 is connected to the photoresistor, and the ADC range is extended to about 0–3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: Convert the light level and classify it using the threshold of 99**

```python
while True:
    value = light.read() * 512 // 8190
    if value < 99:
        led.value(1)
        print("Light value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Light value: {} -> LED OFF".format(value))
    time.sleep_ms(200)
```

*   Convert the raw reading from 0–4095 to 0–256 (≈ half of the 0–512 range) so it is easier to compare with the threshold of 99.
*   `value < 99` indicates that the light is relatively dim: `led.value(1)` turns on and prints `LED ON`; otherwise, `led.value(0)` turns off and prints `LED OFF`.
*   `time.sleep_ms(200)`: Checks every 0.2 seconds and avoids flooding the screen with printouts.

## Experiment Results
![Experiment results](../media/p15_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the program uploads successfully, open the serial window and set the baud rate to **115200**.

You should see a display like this:

1. **When you first power it on**, the serial window first displays `Light sensor ready!`, indicating that the control board has started up and is ready.
2. **After that, one line is printed every 0.2 seconds**, `Light value: xxx`. The number should fluctuate slightly and steadily within a certain range (the exact value depends on the brightness in your room, so there is no need to compare it with anyone else’s).
3. **Shine a flashlight on the light-sensitive window of the module**. The stronger the light, the larger the number. In actual tests, it was about 159–185 under bright light (for example, `Light value: 177 -> LED OFF`). At this point, the value is greater than 99, and the white LED module connected to GPIO2 stays **off**.
4. **Cover the light-sensitive window with your hand (or turn off the lights to darken the room)**. The number will decrease; when it falls below 99, the small LED will **turn on** immediately.
5. The threshold is 99: below 99, the LED turns on; at or above 99, it turns off. You can immediately see the LED switch states when shining a flashlight on the sensor or covering it with your hand.

> View the light reading `Light value: xxx` in the Shell at the bottom of Thonny. It changes in sync with the white LED module on GPIO2 turning on and off.

![Thonny serial output](../media/p15_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The raw value stays at 0, or stays stuck at 4095; covering it makes little difference**
Cause: A wiring problem.
Solution: Turn off the power, then check the three wires against the wiring table again.

**Problem: An error appears while running, saying the pin does not support ADC or something similar**
Cause: The S pin is connected to a regular digital pin.
Solution: This project uses GPIO35 exclusively.

**Problem: The value jumps around, and covering and uncovering the sensor show no clear pattern**
Cause: The G pin does not share a common ground (GND is not connected properly).
Solution: Unplug the USB cable.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
