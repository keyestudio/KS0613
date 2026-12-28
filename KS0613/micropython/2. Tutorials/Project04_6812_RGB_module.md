# Project 04: 6812 RGB Module

## Overview

Color lights and keyboard backlights are made up of individually programmable LEDs. In this project, we use a 6812 RGB module (4 LEDs connected in a chain, with the data pin connected to GPIO25). After the program runs, all 4 LEDs light up in sync, showing red → green → blue for 1 second each, and printing `RED` / `GREEN` / `BLUE`.

## Required Components

Before getting started, tidy up your workspace and straighten out the jumper wires so they do not get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in previous lessons, so this project will not repeat their basic usage. Focus on today’s main component—the **6812 RGB module**. It is not the same as the regular RGB module used in Lesson 2: a regular RGB module needs three signal wires, while the 6812 module can control colors with just **one data wire**. That is what makes it so interesting.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![Jumper wires](../media/10220007.jpg) | ![6812 RGB module](../media/KS6009.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×3 | 6812 RGB module ×1 |

**Component description**: The main controller is an ESP32 PLUS development board; this project mainly uses the 6812 RGB module. For extended operation, we recommend adding an external power supply connected to the development board.

## Get to Know the Components

The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used before. Here we will introduce only the project’s one and only “new face”—the ** 6812 RGB module**.

![KS6009 pinout diagram](../media/KS6009_pinout.png)

The diagram above shows the pin definitions for this module. - S (Signal, data): This is the module’s “ear”; color information is sent in one bit at a time through it. It is a digital signal wire, not an analog signal. - V (VCC, positive power): Supplies power to the LEDs. In this project, connect it to the V pin on the development board. - G (GND, ground): The power return path; it must be connected, or the circuit will not work. Be careful not to mix up the S, V, and G pins. In particular, if V and G are reversed, the chips inside the LEDs may burn out the moment power is applied.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module Model | 6812 RGB Module |
| Operating voltage | DC 3.3–5 V |
| Operating Current | 200 mA maximum |
| Maximum Power | 1 W |
| Control Signal | Single-wire serial (800 kHz, WS2812/6812 timing) |
| Number of LEDs | 4 cascaded, NEO_GRB order |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

A 300–500 Ω resistor must be connected in series with the data line, and a 1000 µF capacitor must be connected in parallel with the power supply; when multiple modules are cascaded, their currents add up, so a separate power supply is recommended.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

To get the color you want, you have to adjust the brightness of the red, green, and blue signals separately. The three signals mix to produce the final color, which means more wiring and a more complicated program.

The 6812 module is completely different: a small driver chip is integrated inside each LED.

This chip has one very specific job—it listens to the digital signal sent over a single wire, then adjusts the brightness of the three internal LED dies by itself.

![KS6009 schematic](../media/KS6009.png)

The diagram above shows the schematic inside the module: data enters the driver chip through the S pin, and the chip then drives the red, green, and blue LEDs.

You only need to care about "what color to send in"; the chip takes care of the voltage, current, and brightness distribution.

There are only two states on the data line: HIGH and LOW, or "electricity on" and "electricity off." So how can it represent large numbers like 0~255?

Color lights and keyboard backlights are made up of individually programmable LEDs. In this project, we use a 6812 RGB module (4 LEDs connected in a chain, with the data pin connected to GPIO25). After the program runs, all 4 LEDs light up in sync, showing red → green → blue for 1 second each, and printing `RED` / `GREEN` / `BLUE`.

If all 4 LEDs light up together and the three colors appear in the correct order, that means both single-bus data transmission and LED decoding are working properly.

For the program, make the 4 6812 RGB LEDs light up synchronously in red→green→blue order for 1 second each, and print the color name.

`DATA_PIN = 25`: connect the 6812 data pin to GPIO25; `NUMPIXELS = 4` indicates a total of 4 LEDs; `BRIGHTNESS = 80` serves as the brightness baseline to avoid dazzling full brightness.
## Wiring Instructions

The overall idea is simple: connect G on the module to the development board's ground, V to the V (5V) power supply, and S to a GPIO that can output digital signals. This project uses GPIO25; note that GPIO output is still 3.3V logic.

| Module Pin | Development Board GPIO / Power | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | Single-bus data line; the LEDs will not be controlled if connected to the wrong pin |
| V (power positive) | V | Connect to V (5V); matches the IO level (DIGITAL's V pin) |
| G (ground) | GND | A common ground is required; otherwise, the data has no reference point |

Wiring note: connect the wires with the power off. Before plugging in or unplugging jumper wires, disconnect the Type-C cable to avoid accidentally touching adjacent pins and causing a short circuit; push the jumper wires all the way in. If a female connector is not fully seated on a pin, the contact resistance increases, which can cause the lights to flicker or the colors to jump around.

After connecting everything, do not power it on right away. Check with your finger: is S in the GPIO25 hole, V in the 5V hole, and G in the GND hole? Once you have confirmed everything is correct, plug in the USB cable.

(Identify the letters, not the positions)

![Wiring diagram](../media/p04_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the 4 6812 RGB LEDs light up synchronously in red→green→blue order for 1 second each, and prints the color name.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: rgb_module
# Function: 4 x 6812 RGB LEDs show red, green, blue in turn, 1s each
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

import machine
import neopixel
import time

DATA_PIN = 25
NUMPIXELS = 4
BRIGHTNESS = 80            # brightness baseline 80

np = neopixel.NeoPixel(machine.Pin(DATA_PIN), NUMPIXELS)
np.fill((0, 0, 0))
np.write()

COLORS = (
    ("RED", (BRIGHTNESS, 0, 0)),
    ("GREEN", (0, BRIGHTNESS, 0)),
    ("BLUE", (0, 0, BRIGHTNESS)),
)

print("6812 RGB module test start")
while True:
    for name, color in COLORS:
        np.fill(color)
        np.write()
        print(name)
        time.sleep(1)
```

## Code Explanation





This program makes the 4 6812 RGB LEDs light up synchronously in red→green→blue order for 1 second each, and prints the color name.

**1. Initialize the 6812 LEDs and color table**

```python
import machine
import neopixel
import time

DATA_PIN = 25
NUMPIXELS = 4
BRIGHTNESS = 80            # brightness baseline 80

np = neopixel.NeoPixel(machine.Pin(DATA_PIN), NUMPIXELS)
np.fill((0, 0, 0))
np.write()

COLORS = (
    ("RED", (BRIGHTNESS, 0, 0)),
    ("GREEN", (0, BRIGHTNESS, 0)),
    ("BLUE", (0, 0, BRIGHTNESS)),
)

print("6812 RGB module test start")
```

*   Import the machine module
*   Import the neopixel module to drive the 6812 RGB LEDs
*   Import the time module for delays and timing.
*   `DATA_PIN = 25`: connect the 6812 data pin to GPIO25; `NUMPIXELS = 4` indicates a total of 4 LEDs; `BRIGHTNESS = 80` serves as the brightness baseline to avoid dazzling full brightness.
*   `np`: create the LED object using the data pin and the number of LEDs.
*   `np.fill((0, 0, 0))` sets all LEDs to black (off), then `np.write()` sends the colors to the LEDs.
*   `COLORS` table stores the red, green, and blue values as `(color name, (R, G, B))`, with all brightness values set to `BRIGHTNESS`.
*   `print("6812 RGB module test start")`: print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.

**2. Main Loop: Iterate Through the Color List and Refresh the LEDs in Order**

```python
while True:
    for name, color in COLORS:
        np.fill(color)
        np.write()
        print(name)
        time.sleep(1)
```

*   `for name, color in COLORS:` Take out each color in turn: `np.fill(color)` set the color, `np.write()` refresh, `print(name)` print the color name, and wait 1 second.

## Experiment Results
![Experiment results](../media/p04_result.gif)

*Figure: Actual behavior while the program is running (animated)*

1. The **4 LEDs on the board light up in sync** in the order **red → green → blue**, staying on for **1 second** for each color. After completing one round, they start again from the beginning.
2. In the Shell window, one line of `6812 RGB module test start` is printed first, followed by `RED`, `GREEN`, and `BLUE` in sync, so you can compare them with the LED colors.

If all 4 LEDs light up together and the three colors appear in the correct order, that means both single-bus data transmission and LED decoding are working properly.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p04_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The LEDs do not light up at all after running the program, and there is no output on the serial port**
Cause: The program did not start running.
Solution: Check whether `6812 RGB module test start` is output in Thonny's Shell. After that, `RED`, `GREEN`, and `BLUE` should appear in sequence every 1 second.

**Problem: The LEDs light up, but the colors are dim or inaccurate, and white looks pale blue**
Cause: Insufficient power supply or excessive contact resistance.
Solution: ① Reinsert the three jumper wires firmly.

**Problem: The program reports an error `ImportError: no module named 'neopixel'`**
Cause: The MicroPython firmware version on the development board is old.
Solution: ① First check whether you saved the file with the name `neopixel.py`.

Safety tip: Always unplug the USB cable before wiring. When connecting or disconnecting header pins while powered, a shaky hand could make V and G touch, causing a short circuit. At best, the development board will restart; at worst, the module will burn out.
