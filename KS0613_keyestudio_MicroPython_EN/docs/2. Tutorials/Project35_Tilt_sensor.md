# Project 35: Tilt Sensor

## Overview

There is a small steel ball inside the tilt sensor. When the module tilts, the contacts make and break differently. In this project, connect the tilt sensor to GPIO33 and the white LED module to GPIO2: check every 0.2 seconds. When the module is tilted (LOW level 0), turn on the white LED module and print `TILT! Tilted`; when it is level (HIGH level 1), turn it off and print `Level - flat`.

## Required Components

Before you begin, tidy up your desk and leave out only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in previous lessons, so we will not introduce them again here. There is only one new item in this project: the tilt sensor module. It is a very small board with a transparent or translucent little tube soldered onto it and three pins extending from the bottom.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Tilt sensor module](../media/KS6017.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Tilt sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The development board is an ESP32 PLUS development board; this project mainly uses the tilt sensor module. For extended operation, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Lesson 1 (connect the module's LED S pin to GPIO2).

## Get to Know the Components

At its core is a “ball switch.” Turn the module over and hold it up to the light. Inside the little tube is a tiny metal ball. When the tube is level, the ball rests at the bottom and presses against two contacts. Tilt the tube to a certain angle, and the ball rolls to the other end, breaking the contact. The circuit on the module converts this “connected” or “disconnected” state into one of two logic levels and sends it to the development board through the S pin.

It is much like a Hall sensor: both are “digital” devices. They will not tell you whether the angle is 23 or 47 degrees; they only indicate whether the module is considered tilted. This is important: when we write the program later, we will only check the HIGH or LOW level, not calculate the angle.

The module is small and has no directional requirements, so tilting it in any direction may trigger it. In actual use, it is usually fixed in one direction, and its “default state” is compared with its state after being moved.

![KS6017 pin diagram](../media/KS6017_pinout.png)

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital quantity |
| Trigger condition | Tilt beyond the set angle; the internal ball shifts and the output changes state |
## How It Works

The circuit on the module does one thing: it translates “connected/disconnected” into a logic level.

So the S pin always outputs one of two states: either a HIGH level (close to 3.3V) or a LOW level (close to 0V).

![KS6017 schematic](../media/KS6017.gif)

The diagram above shows how the ball switch makes and breaks contact: the position of the steel ball directly determines whether the two contacts are connected. This is the basic reason it can “sense” a tilt.

The program does not detect edges or count anything: it reads the S pin every 200 milliseconds. If it reads 0 (tilted), it turns on the white LED module connected to GPIO2 and prints `TILT! Tilted`; if it reads 1 (level), it turns the module off and prints `Level - flat`. So, when the module is level, the Shell scrolls `Level - flat` line by line; tilt it slightly, and it immediately changes to `TILT! Tilted`.

The diagram above shows the pin locations on the module for this project. The actual module is generally marked with the letters S, V, and G. Match the letters when wiring; do not guess based on pin length.

There is a small steel ball inside the tilt sensor. When the module tilts, the contacts make and break differently. In this project, connect the tilt sensor to GPIO33 and the white LED module to GPIO2: check every 0.2 seconds. When the module is tilted (LOW level 0), turn on the white LED module and print `TILT! Tilted`; when it is level (HIGH level 1), turn it off and print `Level - flat`.

If the text on the screen doesn’t change, don’t modify the code yet. Go back and check the wiring—most likely, the S pin is in the wrong position or the wire isn’t plugged in securely.

`tilt` (GPIO33) reads the tilt sensor’s S pin; `led` (GPIO2) is set as an output.

`time.sleep_ms(200)`: Check once every 0.2 seconds.
## Wiring Instructions

With the power off, connect the wires according to the table: S to GPIO33, V to 5V in the POWER section, and G to GND, using 3 female-to-female jumper wires.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO33 | Reads the module's HIGH/LOW output |
| V (Positive Power) | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| G (power ground) | GND | Must share a common ground; otherwise, the signal has no reference point and readings will be erratic |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Make sure V and G are not reversed; make sure S is connected to GPIO33 and is not offset by one pin; push the jumper wires in firmly.

![Wiring Diagram](../media/p35_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the tilt sensor (GPIO33): when tilted (LOW), it turns on the white LED module (GPIO2) and prints TILT! Tilted; when level (HIGH), it turns it off and prints Level - flat.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: tilt_sensor
# Function: Tilt sensor: LED on when tilted (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

tilt = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Tilt sensor ready")
while True:
    if tilt.value() == 0:
        led.value(1)
        print("TILT! Tilted")
    else:
        led.value(0)
        print("Level - flat")
    time.sleep_ms(200)
```

## Code Explanation





This program reads the tilt sensor (GPIO33): when tilted (LOW), it turns on the white LED module (GPIO2) and prints TILT! Tilted; when level (HIGH), it turns it off and prints Level - flat.

**1. Initialize the tilt sensor and LED**

```python
from machine import Pin
import time

tilt = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Tilt sensor ready")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `tilt` (GPIO33) reads the tilt sensor's S pin; `led` (GPIO2) is set as an output.

**2. Main loop: turn the light on when tilted and off when level**

```python
while True:
    if tilt.value() == 0:
        led.value(1)
        print("TILT! Tilted")
    else:
        led.value(0)
        print("Level - flat")
    time.sleep_ms(200)
```

*   When the sensor conducts in the tilted position, the reading is 0: `led.value(1)` turns on the light and prints `TILT! Tilted`; when level, the reading is 1, so `led.value(0)` turns off the light and prints `Level - flat`.
*   `print("TILT! Tilted")`: Prints a prompt in the Shell at the bottom of Thonny to make it easier to check the program's progress.
*   `print("Level - flat")`: Prints a prompt in the Shell at the bottom of Thonny to make it easier to check the program's progress.
*   `time.sleep_ms(200)`: Check once every 0.2 seconds.

## Experiment Results
After the program uploads successfully, you will see the following:

1. **When first powered on**: The module is level, and the white LED module on GPIO2 is off. A line of `Tilt sensor ready` appears in the serial window first, followed by one line of `Level - flat` every 0.2 seconds.
2. **Slowly tilt the module**: When it reaches a certain angle, the steel ball inside the module rolls to one end, and the white LED module on GPIO2 **lights up immediately**. The line on the screen also changes to `TILT! Tilted`.
3. **Return the module to an upright, level position**: The light turns off, and the screen returns to `Level - flat`.
4. **Tilt and level it repeatedly**: The light and text switch in sync, with almost no delay (no more than 0.2 seconds).

If the text on the screen doesn’t change, don’t modify the code yet. Go back and check the wiring—most likely, the S pin is in the wrong position or the wire isn’t plugged in securely.

> View the tilt status `Level - flat` / `TILT! Tilted` in the Shell at the bottom of Thonny; it stays in sync with the LED turning on and off.

![Thonny Serial Output](../media/p35_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: It never prints `TILT! Tilted` no matter how much you tilt it, and the serial output keeps showing `Level - flat`**
Cause: This is usually a wiring problem.
Solution: With the power off, check the connections again: S→GPIO33, V→5V, G→GND.

**Problem: No one has touched it, but the serial output keeps switching between `TILT! Tilted` and `Level - flat`**
Cause: The jumper wires are making poor contact, or the module is placed on an uneven or vibrating tabletop.
Solution: First, push the three wires in firmly. Place the module flat on a stable surface and try again.

**Problem: The screen prints only one line and then nothing happens**
Cause: The program is not actually running continuously on the board.
Solution: Press the Run button again.

Safety warning: Always unplug the USB cable and disconnect the power before wiring or changing connections. This prevents your hand from slipping and shorting V to GND.
