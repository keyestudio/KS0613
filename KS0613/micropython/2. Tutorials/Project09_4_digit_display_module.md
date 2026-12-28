# Project 09: 4-Digit Seven-Segment Display Module

## Overview

Small windows on alarm clocks and microwave ovens use seven-segment displays to show numbers. In this project, we’ll use a 4-digit seven-segment display module (CLK connected to GPIO22, DIO connected to GPIO21) to make a stopwatch: after power-on, it starts at 1 and increases by 1 every second until it reaches 9999, then stops; the serial port prints one line at each step: `count = number`.

## Required Components

First, neatly arrange everything you’ll need for this project on your desk. This lesson doesn’t use many components, but the seven-segment display module has four wires, and connecting even one incorrectly may result in “nothing lighting up” or “garbled characters,” so arrange everything before you begin.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Jumper Wires](../media/10220007.jpg) | ![Type-C USB Cable](../media/12600028.jpg) | ![4-Digit Seven-Segment Display Module](../media/KS6060.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×4 | Type-C USB cable ×1 | 4-digit seven-segment display module ×1 |

**Component notes**: See the table above. The controller board is an ESP32 PLUS development board. For long periods of operation, we recommend adding an external power supply and connecting it to the development board. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

We’ve already used the ESP32 PLUS development board and female-to-female jumper wires repeatedly in previous lessons, so we won’t introduce them again here. The only new component in this project is this 4-digit seven-segment display module.

![KS6060 Pinout Diagram](../media/KS6060_pinout.png)

The image above shows the pin locations on this module. Identify them by comparing with the labels printed on the actual component: VCC is the positive power supply, GND is ground, CLK is the clock line, and DIO is the data line. Be sure to follow the printed labels; don’t count pins from the left, since the layout may vary between batches, and counting pins is the easiest way to make a mistake. The front of the module has four “8”-shaped windows, each made up of seven long, thin LED segments, with a small decimal point in the upper-right corner. This is also why this module is much easier to use than wiring up “four separate digit displays” yourself: the development board only needs two signal wires.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | 2-wire serial (TM1650: SCL / SDA) |
| Number of display digits | 4 digits, 7 segments, multiplexed scanning |
| Driver chip | TM1650 |

The driver chip is a TM1650, which communicates over 2 wires. It is **not a 74HC595**; you must use a dedicated TM1650 library, and wire it according to SCL/SDA.
## How It Works

Inside, it actually has 7 small LEDs arranged in the shape of an “8” at positions a, b, c, d, e, f, and g (some modules also have an 8th LED for the dp decimal point).

![KS6060](../media/KS6060.jpg)

The chip uses one byte (8 binary bits) internally to describe “which segments are lit.”

That’s why the program doesn’t need to “light up each segment with a separate wire.” Simply send a byte to the chip, and it turns on the segments that need to light up.

The chip handles all this internally, so our program only needs to send 4 bytes in sequence.

Before sending data, first send a “start signal” (pull DIO from high to low while CLK is HIGH). After sending the data, send a “stop signal” (pull DIO from low to high while CLK is HIGH). The chip uses these two actions to determine “where a message starts and where it ends.”

Inside the chip, a method similar to PWM controls “how long each digit stays lit and how long it stays off” during a scan cycle.

The four-digit display has only four digit positions, each showing 0–9, so the largest number it can display is 9999. The driver’s show(n) function blanks leading zeros: when displaying 1, only the rightmost digit lights up; when displaying 1000, all four digits light up. If you pass in 10000, it will display 0 because the value is taken modulo the four-digit range, so the program’s endpoint is set to 9999.

The number **increases automatically and evenly**, and the count is output to the serial port at the same time. If one segment doesn’t light up (for example, one bar is missing from “8”), the module itself is the problem. If the display is completely dark, first check the power supply and wiring as described in the next section.
## Wiring Instructions

The overall approach is: first power the module (connect VCC to V on the BUS I2C header and GND to GND), then connect the two signal wires to SDA and SCL on the BUS I2C header. The TM1650 uses two serial signal wires, CLK (clock) and DIO (data). In this project, follow the wiring diagram and connect DIO→GPIO21 (SDA) and CLK→GPIO22 (SCL); the program uses these same pin numbers.

| Component pin (label) | Development board GPIO | Description |
| --- | --- | --- |
| GND | G (GND) | Power supply negative; must share a common ground |
| VCC | V | Use V (5V) for power; connect to the V pin on the BUS I2C header, matching the module’s 5V rating |
| DIO | GPIO21 (SDA) | Data line; connect to SDA on BUS I2C, corresponding to DIO_PIN in the program |
| CLK | GPIO22 (SCL) | Clock line; connect to SCL on BUS I2C, corresponding to CLK_PIN in the program |

Wiring note: Always disconnect the power before wiring; do not swap DIO and CLK; do not connect the signal wires to 5V. Push the jumper wires all the way in. The module side has male pins and the development board side has female sockets, so use female-to-female jumper wires. A poor connection may cause the display to flicker.

Check the wiring diagram above once more: GND to GND, VCC to V (5V), DIO to GPIO21 (SDA), and CLK to GPIO22 (SCL). Once all four wires are connected one-to-one, with none missing or added, you can power it on.

![Wiring Diagram](../media/p09_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the 4-digit seven-segment display increase by 1 every second, counting from 1 to 9999. At the same time, it prints `count = number` on each line of the serial output, then stops when the count is complete.

> Before running, upload `lib/tm1650.py` to the development board’s root directory. If you don’t know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: 4digit_display
# Function: Counts 1 to 9999, one step per second, then stops
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from tm1650 import TM1650
import time

CLK_PIN, DIO_PIN = 22, 21

display = TM1650(CLK_PIN, DIO_PIN)

print("4 bit 7-seg stopwatch start")
for n in range(1, 10000):
    display.show(n)
    print("count = " + str(n))
    time.sleep(1)
```

## Code Explanation





This program makes the 4-digit seven-segment display increase by 1 every second, counting from 1 to 9999. At the same time, it prints `count = number` on each line of the serial output, then stops when the count is complete.

**1. Initialize the Seven-Segment Display and Count in a Loop**

```python
from tm1650 import TM1650
import time

CLK_PIN, DIO_PIN = 22, 21

display = TM1650(CLK_PIN, DIO_PIN)

print("4 bit 7-seg stopwatch start")
for n in range(1, 10000):
    display.show(n)
    print("count = " + str(n))
    time.sleep(1)
```

*   Import the TM1650 driver to control the 4-digit seven-segment display.
*   Import the time module for delays and timing.
*   `CLK_PIN, DIO_PIN = 22, 21`: The clock and data pins of the TM1650 seven-segment display, corresponding to SCL and SDA on the BUS I2C.
*   `display`: Create a seven-segment display object, and use `show(n)` to display numbers.
*   First, print a startup message in the Shell.
*   `for n in range(1, 10000)` counts from 1 to 9999: `display.show(n)` updates the seven-segment display and blanks leading zeros; the serial port prints `count = n`; `time.sleep(1)` advances by one each second. The program ends automatically after counting to 9999.

## Experiment Results
![Experiment Results](../media/p09_result.gif)

*Figure: Actual behavior while the program is running (animated)*

1. After power-on, the rightmost digit displays **1**, and the higher digits are blank (the driver automatically suppresses leading zeros). The serial port simultaneously prints `count = 1`.
2. Increments every second: 1, 2, 3……the higher digits remain blank; when the count reaches 1000, all four digits light up with uniform brightness.
3. After counting to **9999**, the loop ends and the program stops (press the reset button to start again); it will not advance to 10000 and display 0.

The number **increases automatically and evenly**, and the count is output to the serial port at the same time. If one segment doesn’t light up (for example, one bar is missing from “8”), the module itself is the problem. If the display is completely dark, first check the power supply and wiring as described in the next section.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output ](../media/p09_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*

## Common Problems and Safety Tips

**Problem: The seven-segment display does not light up at all, and there is no print output in the Shell**
Cause: The module is not receiving power at all.
Solution: First check whether the module's VCC is connected to V on the development board and its GND is connected to GND.

**Problem: The digits display incorrectly, segments are missing, or only part of the display lights up**
Cause: CLK and DIO are connected in reverse.
Solution: Swap these two wires and plug them in again.

**Problem: The number stops changing after counting to 9999**
Cause: The program counts from 1 to 9999 (adding 1 every 1 second), then ends when it finishes counting. There is no infinite loop. The four-digit display cannot show 10000, so the driver takes 10000 modulo the display range and shows 0.
Solution: This is normal. Press the reset button on the development board or run the program again, and it will start over from 1.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
