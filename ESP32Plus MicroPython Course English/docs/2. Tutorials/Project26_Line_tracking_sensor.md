# Project 26: Line Tracking Sensor

## Overview

A line-tracking car moves in a straight line by detecting black and white on the ground. In this project, connect the line tracking sensor to GPIO35 and the white LED module to GPIO2: the program prints `Sensor = raw value -> ...` every 0.2 seconds; if the raw value ×0.1 is greater than 50, it identifies a black line, lights the white LED module, and prints `black line`; otherwise, it turns the light off and prints `white bottom`.

## Required Components

Before you begin, clear your desk, leaving only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used many times, so we will not introduce them again here. There is only one new component in this project: the line tracking sensor module. Unlike the photoresistor you used earlier, it emits light and detects reflected light on its own, and is designed specifically to distinguish black from white.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Line tracking sensor module](../media/KS6024.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Line tracking sensor module ×1 | White LED module (Course 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS development board; this project mainly uses the line tracking sensor module. For long-term operation, it is recommended that you add an external power supply yourself and connect it to the development board. This project also uses the white LED module from Course 1 (the module's LED S pin connects to GPIO2).

## Get to Know the Components

![KS6024 pin diagram](../media/KS6024_pinout.png)

The image above shows the pin locations on this module. When holding it in your hand, you will see two small black dots side by side at the bottom of the module; these are the emitter and receiver. On the front are a small chip and two components: one is a potentiometer (a copper-colored knob that can be turned with a small screwdriver), and the other is a status indicator. The three pins are generally labeled G, V, and S. Be sure to check the labels before connecting the wires. Reversing the connections may not burn it out immediately, but you will not be able to read data. When you are just starting out, do not adjust it yet; first run it at the factory setting, and decide whether to make a slight adjustment after you see the readings.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Line tracking sensor |
| Operating voltage | DC 3.3–5 V |
| Operating Current | 100 mA |
| Maximum Power | 0.5 W |
| Control signal | Analog (1 channel) |
| Detection height | 0–3 cm |
| Output characteristics | High reading on a black line (greater than 50 after ×0.1), low reading on a white background |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The recommended height above the ground is 1–2 cm. Secure the sensor at this height; mounting it too high may cause incorrect readings. The black/white threshold must be tested at the actual location.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

The intensity of the reflected light directly determines whether the receiver is conducting or cut off. White paper reflects well, so the receiver gets a lot of infrared light and conducts strongly. Black electrical tape absorbs most of the infrared light, so very little is reflected and the receiver barely operates.

![KS6024 schematic](../media/KS6024.gif)

As the degree of conduction of the receiver changes, the voltage at a point in the module's circuit changes accordingly.

There is also a comparator chip on the module board. It works much like a grading cutoff: when the voltage is higher than this line, the output is HIGH; when it is lower than this line, the output is LOW.

The module used in this project routes the analog voltage before the comparator directly to the S pin, so we use the ESP32's ADC (analog-to-digital converter) to read it: `line = ADC(Pin(35))`. The value read is a raw value between 0 and 4095. The ESP32's ADC is 12-bit; it divides the range between 0V and the reference voltage into 4096 equal parts, with each part called a “step.”

The program multiplies the raw value by 0.1 and compares it with 50 (`raw * 0.1 > 50`, meaning the raw value is greater than 500). If the condition is met, it determines that the sensor is over a black line, lights the white LED module connected to GPIO2, and prints `Sensor = xxx -> black line`; otherwise, it turns the light off and prints `Sensor = xxx -> white bottom`. It takes a reading every 200 milliseconds.

A line-tracking car moves in a straight line by detecting black and white on the ground. In this project, connect the line tracking sensor to GPIO35 and the white LED module to GPIO2: the program prints `Sensor = raw value -> ...` every 0.2 seconds; if the raw value ×0.1 is greater than 50, it identifies a black line, lights the white LED module, and prints `black line`; otherwise, it turns the light off and prints `white bottom`.
## Wiring Instructions

The overall idea is simple: the module has only 3 wires—one supplies power, one connects to ground, and one sends the signal to the development board. **Connect all 3 wires before powering on.** When connecting them, hold the jumper wire by its end; do not pull on the wire.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO35 | Analog input; the program reads it using “Read Analog Pin” |
| V (power) | POWER area 5V | Connect to 5V (5V) in the POWER area as shown in the wiring diagram |
| G (ground) | GND | Must share a common ground with the development board; otherwise, the signal has no reference |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Wiring notes: Do not connect the three wires to the wrong pins. In particular, do not connect V to a GPIO pin, as that would put the power supply directly onto a data pin. This project uses 3 female-to-female jumper wires: the module end has pin headers and the development board end has female headers, so both ends must be female to fit. Do not press directly on the sensor with your hand; static electricity and dirt from fingernails can affect light transmission. After connecting the wires, visually check them first: make sure the S wire really is connected to the hole labeled GPIO35, not the hole next to it.

Check the wiring against the diagram above once more. After confirming that everything is correct, connect the Type-C USB cable.

![Wiring diagram](../media/p26_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the raw value from the line tracking sensor (GPIO35): if ×0.1 is greater than 50, it identifies a black line, lights the white LED module (GPIO2), and prints black line; otherwise, it turns the light off and prints white bottom.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: line_tracking
# Function: Read line sensor; LED on when reading * 0.1 > 50
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

line = ADC(Pin(35))
line.atten(ADC.ATTN_11DB)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Line tracking sensor ready!")
while True:
    raw = line.read()
    if raw * 0.1 > 50:
        led.value(1)
        print("Sensor = {} -> black line".format(raw))
    else:
        led.value(0)
        print("Sensor = {} -> white bottom".format(raw))
    time.sleep_ms(200)
```

## Code Explanation





This program reads the raw value from the line tracking sensor (GPIO35): if ×0.1 is greater than 50, it identifies a black line, lights the white LED module (GPIO2), and prints black line; otherwise, it turns the light off and prints white bottom.

**1. Initialize the line-tracking ADC and LED**

```python
from machine import Pin, ADC
import time

line = ADC(Pin(35))
line.atten(ADC.ATTN_11DB)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Line tracking sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `line`: GPIO35 connects to the line-tracking sensor; `atten()` expands the measurement range to approximately 0–3.3 V; `led` (GPIO2) is set as an output.

**2. Main loop: Distinguish the black line from the white background using a threshold of 50**

```python
while True:
    raw = line.read()
    if raw * 0.1 > 50:
        led.value(1)
        print("Sensor = {} -> black line".format(raw))
    else:
        led.value(0)
        print("Sensor = {} -> white bottom".format(raw))
    time.sleep_ms(200)
```

*   `raw = line.read()` reads the raw value from 0–4095.
*   `raw * 0.1 > 50` (approximately raw > 500) is treated as a black line: `led.value(1)` turns on and prints `black line`; otherwise, `led.value(0)` turns off and prints `white bottom`.
*   `time.sleep_ms(200)`: Check once every 0.2 seconds.

## Experiment Results
After the upload succeeds, open the **Shell** window at the bottom of Thonny. You will first see `Line tracking sensor ready!`, followed by readings scrolling one line at a time, for example, `Sensor = 47 -> white bottom` (actual readings were 42–50 on the white background and `Sensor = 4095 -> black line` on the black line):

1. **Hold the sensor about 1 cm above a sheet of white paper**: The reading stays within a relatively low range, the line ends with `-> white bottom`, and the white LED module on GPIO2 stays off.
2. **Move it slowly sideways so it passes over the drawn black line**: When it reaches the black line, the reading `× 0.1` suddenly jumps above 50, the line ends with `-> black line`, and the small light **turns on**; when it moves away from the black line, the reading jumps back and the small light turns off.
3. The values are only a reference; the exact readings depend on the paper surface, lighting, and detection distance. If your readings go in the opposite direction, change `>` in the program to `<` to get the same effect.

![Thonny serial output ](../media/p26_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The serial output keeps printing almost the same value, whether the sensor is placed over white paper or black tape**
Cause: The signal wire is not actually connected.
Solution: First check whether the power indicator on the module is lit.

**Problem: The value fluctuates wildly and will not stabilize; the status text keeps switching back and forth**
Cause: The module is too far from or too close to the desktop, there is strong sunlight or direct light from a desk lamp nearby, or the potentiometer has been adjusted to be too sensitive.
Solution: Secure the module at a height of about 1 cm above the paper.

**Problem: An error appears as soon as the program runs, such as an ADC parameter error**
Cause: The way `atten()` is written does not match the MicroPython firmware version on the development board.
Solution: The code in this project uses `line.atten(ADC.ATTN_11DB)`. If older firmware does not recognize `ATTN_11DB`, first check the firmware version, or press the development board’s reset button to restart it before running the program again.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
