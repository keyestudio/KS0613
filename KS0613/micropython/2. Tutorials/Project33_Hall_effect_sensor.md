# Project 33: Hall Sensor

## Overview

The Hall sensor can detect a magnetic field through plastic and paper. In this project, connect the Hall sensor to GPIO33 (enable the internal pull-up) and the white LED module to GPIO2. Check once every 0.2 seconds; when a magnet is detected (LOW level 0), turn on the white LED module and print `Magnet detected`. When the magnet is moved away, turn it off and print `No magnet`.

## Required Components

Before you start, tidy up your desk and leave out only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in earlier lessons, so we will not introduce them again here. There is only one new item in this project: the Hall sensor module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![White LED module](../media/KS6001.jpg) | ![Hall sensor module](../media/KS6016.jpg) |
| :---: | :---: |
| White LED module (Lesson 1) ×1 | Hall sensor module ×1 |

**Component description**: The control board is an ESP32 PLUS development board; this project mainly uses the Hall sensor module. For extended operation, we recommend adding an external power supply and connecting it to the control board. We also use the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2).

One more note: this project **does not require installing any third-party libraries**. The MicroPython firmware already includes the `machine` and `time` modules. Just write one line, `from machine import Pin`, and you can use it.

## Get to Know the Components

Pick up the module and look at its front: it is a small circuit board with a small black square on it (this is the Hall element itself), usually accompanied by a small LED indicator and a three-pin header.

![KS6016 pin diagram](../media/KS6016_pinout.png)

The image above shows the module’s pin positions. Identify the three pins by the markings printed on the actual module: **G** is ground, **V** is the positive power pin, and **S** is the signal output. Note that the silkscreen order may be G-V-S on some batches and a different arrangement on others. **Always check the labels printed on the module; do not connect the wires from memory.**

The biggest feature of this module is that it only answers “yes” or “no.” It will not tell you “how strong the magnetic field is”; it will only tell you “whether there is a magnetic field right now.” So it is suitable for yes-or-no checks such as door-magnet alarms, rotation counting, and limit detection, but not for precise distance or field-strength measurements.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital quantity |
| Trigger condition | Output switches when a magnet approaches (magnetic flux density reaches the threshold) |

It only detects whether a magnetic field is present and does not distinguish polarity. To measure rotational speed, place one magnet per rotation and calculate the interval between pulses.
## How It Works

This is what happens inside the Hall element: current flows through a thin semiconductor sheet. When a magnetic field passes perpendicularly through this semiconductor, the moving charges in the sheet experience a sideways force and are pushed to one side. As a result, charges accumulate on the two sides of the sheet, creating a small voltage difference.

There are two key rules:
The stronger the magnetic field, the greater the Hall voltage;
When the magnetic field direction is reversed, the polarity of the Hall voltage is also reversed.

![KS6016 Schematic](../media/KS6016-1.gif)

![KS6016 Schematic](../media/KS6016-2.gif)

Comparison and shaping: Use a comparison circuit with “hysteresis” to make a decision—the output switches to LOW when the voltage exceeds the upper threshold, and switches back to HIGH only when it falls below the lower threshold. This hysteresis is crucial: it prevents the output from fluctuating wildly if the magnet stops right at the threshold position;

Output and pull-up: The output uses an open-drain structure, and a pull-up resistor is already soldered onto the module board, so the S pin is normally HIGH and is pulled LOW when a magnetic field is detected. The program reads the pin every 200 milliseconds: when it reads 0, it lights the white LED module connected to GPIO2 and prints `Magnet detected`; when it reads 1, it turns the LED off and prints `No magnet`.

`Pin(33, Pin.IN, Pin.PULL_UP)`: Set GPIO33 as an input with an internal pull-up, telling the chip, “I want this pin to listen to the outside, not send out a signal”;

The Hall sensor can detect a magnetic field through plastic and paper.

Now pick up a magnet and slowly bring it close to the small black component on the front of the module.
## Wiring Instructions

The overall wiring idea is very simple: the module has only three wires: V supplies power, G is ground, and S sends back the signal. **Disconnect the USB cable first, and reconnect it after wiring.**

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO33 | Digital input, reads whether a magnetic field is present |
| V (Positive Power) | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| G (Ground) | GND | A common ground is required; otherwise, the signal has no reference and the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Pay attention to these three points when wiring:

First, **make sure you do not mix up the order of S, V, and G**. The three jumper wires are joined together, so insert them one at a time. Afterward, check the labels printed on the module again. If V and G are reversed, components on the module may heat up and be damaged immediately.

Second, follow the wiring diagram: connect V to 5V in the POWER area, G to GND, and S directly to a GPIO pin; do not connect the signal pin to a power supply.

Third, **push the jumper wires all the way in**. Poor connections in the breadboard and female header are the most common cause of things “mysteriously not working” for beginners. After inserting the wires, gently tug on them; they are in place if they do not come loose.

After wiring, check the table and wiring diagram above once more: Is S connected to GPIO33, V to 5V, and G to GND? Once you have confirmed everything is correct, plug in the Type-C USB cable.

![Wiring Diagram](../media/p33_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the Hall sensor (GPIO33): when a magnet is detected (LOW), it lights the white LED module (GPIO2) and prints Magnet detected; otherwise, it turns the LED off and prints No magnet.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: hall_sensor
# Function: Hall sensor: LED on when magnet detected (S == 0)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

hall = Pin(33, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Hall sensor ready")
while True:
    if hall.value() == 0:
        led.value(1)
        print("Magnet detected")
    else:
        led.value(0)
        print("No magnet")
    time.sleep_ms(200)
```

## Code Explanation





This program reads the Hall sensor (GPIO33): when a magnet is detected (LOW), it lights the white LED module (GPIO2) and prints Magnet detected; otherwise, it turns the LED off and prints No magnet.

**1. Initialize the Hall Sensor and LED**

```python
from machine import Pin
import time

hall = Pin(33, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Hall sensor ready")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `hall` (GPIO33) is set as an input with a pull-up, so it is HIGH when no magnet is present; `led` (GPIO2) is set as an output.

**2. Main Loop: LOW Means a Magnet Is Detected**

```python
while True:
    if hall.value() == 0:
        led.value(1)
        print("Magnet detected")
    else:
        led.value(0)
        print("No magnet")
    time.sleep_ms(200)
```

*   When a magnet comes close, the sensor pulls the output LOW (0): `led.value(1)` turns on the light and prints `Magnet detected`; otherwise, `led.value(0)` turns the light off and prints `No magnet`.
*   `print("Magnet detected")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `print("No magnet")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `time.sleep_ms(200)`: Check once every 0.2 seconds.

## Experiment Results
After the upload succeeds, first check the serial window: a line of `Hall sensor ready` will appear on the screen, then one line of `No magnet` will be printed every 200 milliseconds. At this point, the white LED module connected to GPIO2 is off.

Now pick up a magnet and slowly bring it close to the small black component on the front of the module. When the distance gets down to about one or two centimeters, you will see that **the white LED module connected to GPIO2 lights up, and the text on the screen changes from `No magnet` to `Magnet detected`**. As long as you keep the magnet there, this line will continue to be printed repeatedly. Move the magnet away, and the light will go out immediately while the text changes back to `No magnet`.

If nothing happens the first time, turn the magnet over and bring it close again; some magnets are weaker and need to be closer. When you see the light turn on and off along with your hand, the experiment has been completely successful.

> Check the magnetic field status `No magnet` / `Magnet detected` in the Shell at the bottom of Thonny; it is synchronized with the white LED module on GPIO2.

![Thonny Serial Output](../media/p33_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The magnet is touching the module, but the indicator light and screen do not respond at all**
Cause: This type of switching Hall sensor is sensitive to only one magnetic pole.
Solution: Turn the magnet over.

**Problem: The magnet is not moving, but the Shell keeps switching randomly between `Magnet detected` and `No magnet`**
Cause: A poor connection, an inadequate common ground, or the magnet is right at the threshold distance.
Solution: Unplug all three wires and push them all the way in again, then bring the magnet a little closer.

**Problem: An error occurs when uploading the program, or the serial terminal shows no output at all**
Cause: The wrong serial port was selected, or the program did not actually start running.
Solution: Confirm that the development board is connected and can enter the MicroPython environment normally.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
