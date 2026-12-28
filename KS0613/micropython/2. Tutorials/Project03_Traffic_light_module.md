# Project 03: Traffic Light Module

## Overview

When crossing the road, traffic lights switch in a fixed sequence. In this project, we use a traffic light module (the red, yellow, and green signals are connected to GPIO26, 25, and 17, respectively). After the program runs, it repeats the sequence “red light on for 2 seconds → yellow light on for 1 second → green light on for 2 seconds,” printing the current light color and duration to the serial port at each step.

## Required Components

Before you start, tidy up your workspace and straighten the jumper wires so they do not get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used repeatedly in earlier lessons, so this project will not go over their basic use again. The focus is on just one new component—the traffic light module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Traffic light module](../media/KS6008.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×4 | Type-C USB cable ×1 | Traffic light module ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; this project mainly uses the traffic light module. For extended operation, we recommend adding an external power supply yourself and connecting it to the controller board.

---

## Get to Know the Components

Traffic light module  It looks much like a miniature version of the pole at a road intersection: on a small green board, three LEDs are arranged vertically—the red one at the top, the yellow one in the middle, and the green one at the bottom. The color of each LED is also printed in front of it. Turn it over, and you will see four metal pins standing side by side. These are where we will connect the wires.

- **GND**: Common ground; the negative terminals of all three LEDs are connected here. Connect it to GND on the development board.
- **R**: Red light control pin. The pin it is connected to can control the red light.
- **Y**: Yellow light control pin.
- **G**: Green light control pin.

⚠️ Here is something beginners often mix up: **G means Green, not Ground**. The actual common ground is the pin labeled **GND** on the module. Do not mistake G for ground and connect it to GND, or the green light will stay on and cannot be controlled.

The module itself **does not require any library files to be installed**. It is simply three lights that can be switched on and off. The two built-in MicroPython modules `machine` and `time` are sufficient to drive it. You do not need to search for and install a driver library in the library manager as you would for some sensors.

![KS6008 pin diagram](../media/KS6008_pinout.png)

---

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signals | 3 digital signals (independent control of red / yellow / green) |
## How It Works

You can imagine it as a water gate that allows flow in only one direction: normally, current cannot pass through, but once the voltage reaches a sufficiently high level (called the “forward conduction voltage”—about 1.8~2.0V for a red LED, about 2.0~2.2V for a green LED, and about 2.0V for a yellow LED), electrons move from one side to the other and “collide head-on” with holes. The excess energy from these collisions is released as photons—that is the light we see.

In other words, to keep the current at around 10mA, a resistor of about 130Ω in series will do.

The good news is that these three resistors are already soldered inside the module. The module we have can be connected directly to V, so there is no need to calculate or add them ourselves.

The module connects the positive terminals of the three LEDs to the R, Y, and G signal pins, respectively, and joins their negative terminals to the common GND. So the control method is straightforward: when a pin outputs a high level (3.3V), the corresponding light turns on; when it outputs a low level (0V), there is no voltage difference across it, so the light turns off.

In other words, “controlling the traffic light” essentially means “making different pins output a high level at different times.”

Turn on the faucet (set the level HIGH), and water flows down; turn it off (set the level LOW), and the water stops.

![KS6008 schematic](../media/KS6008.gif)

The roles of these four pins are clear. Let’s memorize them first (refer to the labels on your module):

`red`, `yellow`, and `green` connect to GPIO26, 25, and 17, respectively, and are all set as outputs.
## Wiring Instructions

With the power off, connect the wires according to the table below. GND must be connected, or none of the three lights will turn on.

| Module Pin | Development Board GPIO | Description |
| --- | --- | --- |
| GND | GND | Common ground; must be connected, or none of the three lights will turn on |
| V | V | Positive power supply; connect to V (5V) on the controller board (the DIGITAL V pin) |
| R | GPIO26 | Red light control; HIGH level turns it on |
| Y | GPIO25 | Yellow light control; HIGH level turns it on |
| G | GPIO17 | Green light control, lights up at HIGH level |

Disconnect the power before plugging in wires; do not connect the signal wire to the development board’s 3.3V or 5V pin; push the jumper wires all the way in to avoid poor contact.

![Wiring diagram](../media/p03_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the traffic light module cycle through red for 2 seconds, yellow for 1 second, and green for 2 seconds, and prints the current light color.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: traffic_light
# Function: Red 2s, yellow 1s, green 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

red = Pin(26, Pin.OUT)
yellow = Pin(25, Pin.OUT)
green = Pin(17, Pin.OUT)

while True:
    red.value(1)
    print("RED 2s")
    time.sleep_ms(2000)
    red.value(0)

    yellow.value(1)
    print("YELLOW 1s")
    time.sleep_ms(1000)
    yellow.value(0)

    green.value(1)
    print("GREEN 2s")
    time.sleep_ms(2000)
    green.value(0)
```

## Code Explanation





This program makes the traffic light module cycle through red for 2 seconds, yellow for 1 second, and green for 2 seconds, and prints the current light color.

**1. Initialize the output pins for the three lights**

```python
from machine import Pin
import time

red = Pin(26, Pin.OUT)
yellow = Pin(25, Pin.OUT)
green = Pin(17, Pin.OUT)
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `red`, `yellow`, and `green` are connected to GPIO26, 25, and 17, respectively, and are all set as outputs.

**2. Main loop: red 2 seconds → yellow 1 second → green 2 seconds**

```python
while True:
    red.value(1)
    print("RED 2s")
    time.sleep_ms(2000)
    red.value(0)

    yellow.value(1)
    print("YELLOW 1s")
    time.sleep_ms(1000)
    yellow.value(0)

    green.value(1)
    print("GREEN 2s")
    time.sleep_ms(2000)
    green.value(0)
```

*   First, `red.value(1)` lights the red light and prints `RED 2s`. After waiting 2 seconds, use `red.value(0)` to turn it off.
*   `red.value(0)`: Output LOW level to turn off the red light
*   Next, `yellow.value(1)` lights the yellow light for 1 second, prints `YELLOW 1s`, and then turns it off.
*   `yellow.value(0)`: Output LOW level to turn off the yellow light
*   Finally, `green.value(1)` lights the green light for 2 seconds, prints `GREEN 2s`, and then turns it off before returning to the beginning and repeating.
*   `green.value(0)`: Output LOW level to turn off the green light

## Experiment Results
![Experiment results](../media/p03_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the program, you will see the red light on the module turn on for 2 seconds and then turn off; next, the yellow light turns on for 1 second and then turns off; finally, the green light turns on for 2 seconds and then turns off. This repeats continuously. If you see the three lights turn on in this order, the experiment was successful. The Shell window simultaneously prints `RED 2s` → `YELLOW 1s` → `GREEN 2s` in a repeating sequence, matching the on/off rhythm of the red, yellow, and green lights.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p03_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: All three lights are off, but the serial port is printing normally**
Cause: The common GND is not connected properly, or the module is not receiving power.
Solution: With the power off, check whether GND is connected to GND on the development board, V is connected to V, and the R/Y/G wires are connected to GPIO26 / 25 / 17, respectively.

**Problem: The on/off sequence is exactly the opposite of the program—the program says the green light is on, but the red light is actually on; or all the lights are off when they are supposed to be on**
Cause: The R, Y, and G signal wires are connected in the wrong order.
Solution: Check each wire against the wiring table: R→GPIO26, Y→GPIO25, G→GPIO17; the program prints `RED 2s`, `YELLOW 1s`, and `GREEN 2s` in sequence.

**Problem: Only one light turns on; the other two stay off**
Cause: The three LEDs on the module are independent.
Solution: With the power off, unplug all three control wires and plug them all the way in again.

Safety reminder: Always unplug the USB cable and disconnect the power before wiring or changing wires; when plugging in or unplugging wires while powered, the metal ends of jumper wires can easily touch two adjacent pins at once and cause a short circuit. This may cause the development board to restart in minor cases or burn out a pin in more serious cases.
