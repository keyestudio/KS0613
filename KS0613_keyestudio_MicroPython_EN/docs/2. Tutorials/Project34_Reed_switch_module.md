# Project 34: Reed Switch Module

## Overview

The two metal reeds inside the reed switch make contact when exposed to a magnetic field. In this project, connect the reed switch module to GPIO33 and the white LED module to GPIO2: check every 0.2 seconds; when a magnet approaches (LOW level 0), turn on the white LED module and print `Magnet detected -> LED ON`; when the magnet moves away, turn it off and print `No magnet -> LED OFF`.

## Required Components

Before getting started, tidy up your desk and leave out only the items needed for this project, so the wires don't get tangled with one another. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in earlier lessons, so we won't go into them again here. There is just one new item in this project: the reed switch module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Reed switch module](../media/KS6015.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Reed switch module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; this project mainly uses the reed switch module. For extended operation, we recommend adding an external power supply and connecting it to the controller board. We also use the white LED module from Lesson 1 (connect the module LED's S pin to GPIO2).

> Note: The reed switch module is simply a “magnetically controlled mechanical switch” inside. It does not need any third-party library; MicroPython's built-in machine module is sufficient, so there is no “library installation” step. If you use a sensor that needs a driver someday (such as an OLED or a temperature and humidity sensor), you will need to add the corresponding library file to the development environment.

## Get to Know the Components

The reed switch module is the only new component in this project. The most noticeable part on its front is a slender glass tube with metal caps sealed at both ends. You can just make out two metal reeds inside—this is the reed switch itself. There is usually also a small capacitor, a resistor, and an SMD LED next to the glass tube. These convert the reeds' open and closed states into a clean HIGH or LOW level, and the light tells you “I've been triggered.”

![KS6015 Pinout Diagram](../media/KS6015_pinout.png)

The image above shows the module's pinout. You only need to identify three pins: S (signal), V (positive power), and G (ground). Be careful not to mix up V and G. Although the module itself has protection, if you connect them the wrong way around, it will most likely “simply not work.”

The back of the module usually has a layer of double-sided tape or two mounting holes. These aren't just for show—in real-world projects, a reed switch is most commonly attached to a door frame, with a magnet attached to the door. When the door opens, the magnet moves away and the switch is activated. You can stick it to the edge of a cardboard box now, too, to make the experiment feel more realistic later.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Trigger condition | Closes when a magnet approaches; opens when it moves away |
## How It Works

Two reeds made of an iron-nickel alloy are sealed inside the glass tube. Their contacts are normally separated by a tiny gap, so the circuit is open.

![KS6015 Schematic](../media/KS6015.gif)

The module's circuit is simple: a pull-up resistor connects the S pin to V. When the reeds are open, S outputs a HIGH level (3.3V); when the reeds make contact, S is pulled directly to G (ground) and outputs a LOW level (0V).

No magnet → reeds open → S outputs HIGH → program reads 1

Magnet approaches → reeds make contact → S outputs LOW → program reads 0

In MicroPython, use `Pin(33, Pin.IN)` to configure GPIO33 as an input, then use `.value()` to read its value, which is 0 or 1.

When mechanical contacts close, the reeds may “bounce” repeatedly for a few milliseconds. Therefore, the program samples only every 200 milliseconds, avoiding most of the bouncing. It also does not count edges, but instead prints `Magnet detected -> LED ON` / `No magnet -> LED OFF` in real time based on the current level.

The two metal reeds inside the reed switch make contact when exposed to a magnetic field. In this project, connect the reed switch module to GPIO33 and the white LED module to GPIO2: check every 0.2 seconds; when a magnet approaches (LOW level 0), turn on the white LED module and print `Magnet detected -> LED ON`; when the magnet moves away, turn it off and print `No magnet -> LED OFF`.

In the program, read the reed switch (GPIO33): when a magnet approaches (LOW level), turn on the white LED module (GPIO2) and print Magnet detected -> LED ON; otherwise, turn it off and print No magnet -> LED OFF.

`reed` (GPIO33) reads the reed switch's S pin; `led` (GPIO2) is set as an output.

`time.sleep_ms(200)`: Check once every 0.2 seconds.
## Wiring Instructions

With the power off, connect the wires according to the table: S to GPIO33, V to 5V in the POWER area, and G to GND. Use female-to-female jumper wires.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Reed switch module S | GPIO33 | Digital signal input; the program uses it to determine whether a magnet is present |
| Reed switch module V | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| Reed switch module G | GND | Common ground; must be connected, or the signal will have no reference point |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Do not connect the signal pin to power, and do not hot-plug it; face the reed switch's glass tube outward and do not stick it to a metal tabletop; a magnet that is too weak may not trigger it.

![Wiring Diagram](../media/p34_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the reed switch (GPIO33): when a magnet approaches (LOW level), it turns on the white LED module (GPIO2) and prints Magnet detected -> LED ON; otherwise, it turns it off and prints No magnet -> LED OFF.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: reed_switch
# Function: Reed switch: LED on when magnet close (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

reed = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Reed switch ready. Bring a magnet close!")
while True:
    if reed.value() == 0:
        led.value(1)
        print("Magnet detected -> LED ON")
    else:
        led.value(0)
        print("No magnet -> LED OFF")
    time.sleep_ms(200)
```

## Code Explanation





This program reads the reed switch (GPIO33): when a magnet approaches (LOW level), it turns on the white LED module (GPIO2) and prints Magnet detected -> LED ON; otherwise, it turns it off and prints No magnet -> LED OFF.

**1. Initialize the reed switch input and LED**

```python
from machine import Pin
import time

reed = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Reed switch ready. Bring a magnet close!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `reed` (GPIO33) reads the reed switch's S pin; `led` (GPIO2) is set as an output.

**2. Main loop: Light up the LED when a magnet approaches**

```python
while True:
    if reed.value() == 0:
        led.value(1)
        print("Magnet detected -> LED ON")
    else:
        led.value(0)
        print("No magnet -> LED OFF")
    time.sleep_ms(200)
```

*   When the reed switch closes (a magnet approaches), the reading is 0: `led.value(1)` turns on the LED and prints `Magnet detected -> LED ON`; otherwise, `led.value(0)` turns off the LED and prints `No magnet -> LED OFF`.
*   `print("Magnet detected -> LED ON")`: Print a message in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `print("No magnet -> LED OFF")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `time.sleep_ms(200)`: Check once every 0.2 seconds.

## Experiment Results
After uploading successfully, first open the serial monitor window (baud rate 115200). You should see:

1. When the program has just started, a line of `Reed switch ready. Bring a magnet close!` appears on the screen first, followed by a status line every 0.2 seconds.
2. When there is no magnet, the line reads `No magnet -> LED OFF`, and the white LED module on GPIO2 stays off.
3. Take a small magnet and slowly bring it close to the glass tube on the reed switch module. When it is about 1–2 centimeters away, the line content immediately changes to `Magnet detected -> LED ON`, and the small light **turns on**.
4. Move the magnet away. The line content changes back to `No magnet -> LED OFF` and the small light turns off; if the magnet stays in place without moving, the line content remains unchanged.
5. Bring the magnet close and move it away repeatedly. The small light and text switch in sync, indicating that the experiment was successful.

> Check the magnet status `No magnet -> LED OFF` / `Magnet detected -> LED ON` in the Shell at the bottom of Thonny.

![Thonny Serial Output](../media/p34_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The magnet is very close, but the module indicator light does not turn on and the serial port shows no response**
Cause: The magnet is too small or its magnetic force is too weak.
Solution: Replace it with a slightly larger neodymium magnet.

**Problem: After the magnet is set in place, the serial output keeps switching between `Magnet detected -> LED ON` and `No magnet -> LED OFF`**
Cause: The magnet is at the threshold distance, or the contacts are experiencing slight bounce.
Solution: Move the magnet a little closer and hold it steady; if it still switches, increase `time.sleep_ms(200)` at the end of the loop as appropriate.

**Problem: “Magnetic field detected” keeps printing as soon as the board is powered on, even though no magnet has been placed nearby**
Cause: The logic level is the opposite of what the code assumes.
Solution: First disconnect the power, then check whether V is really connected to V and G is really connected to GND.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
