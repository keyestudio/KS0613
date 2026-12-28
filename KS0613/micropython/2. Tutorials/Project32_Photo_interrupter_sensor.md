# Project 32: Photo-Interrupter Sensor

## Overview

Printers and automatic doors often use photo-interrupter sensors to detect whether an object is blocking the light. In this project, connect the photo-interrupter sensor to GPIO33 and the white LED module to GPIO2: check every 0.2 seconds; when unobstructed (LOW level 0), print `Clear - HIGH  -> LED OFF` and turn the light off; when blocked (HIGH level 1), print `Blocked - LOW  -> LED ON` and turn on the white LED module (the two lines of serial text are fixed prompt messages; the actual level is determined by the condition `sensor.value() == 0`).

## Required Components

Before you begin, clear some space on your desk and lay out the following items in a row. You have already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in previous lessons, so we won't go over them again here. There is just one new face in this project: the photo-interrupter sensor. It looks like a small plastic clip, with a narrow slot in the middle and a small black tube at each end.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Photo-interrupter sensor](../media/KS6014.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Photo-interrupter sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS development board; the main component used in this project is the photo-interrupter sensor. For extended operation, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Lesson 1 (connect the module's LED S pin to GPIO2).

## Get to Know the Components

![KS6014 pin diagram](../media/KS6014_pinout.png)

The diagram above shows the module's pin locations. The three pins are lined up along the edge of the board and are labeled S, V, and G. S is the signal pin; it tells the development board, as a HIGH or LOW level, whether there is something in the slot. V is the positive power pin; connect it to 5V in the POWER area of the development board. G is ground; connect it to GND on the development board. All three wires are essential: without V and G connected, the infrared tubes inside the module will not work at all, and the output at S will be random. When you get the module, do two things first. Never guess based on the wire length or pin order; always follow the letters on the module.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Photo-interrupter sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 30 mA |
| Maximum power | 0.2 W |
| Control signal | Digital quantity |
| Detection method | Infrared beam interruption; S outputs LOW (0) when unobstructed and HIGH (1) when blocked (consistent with the program condition 「sensor.value() == 0」) |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The slot is narrow, so the object being detected must be able to completely block the light path; when using it for counting, software debouncing is recommended.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6014 schematic](../media/KS6014.gif)

The diagram above shows the operating principle of this sensor: an infrared emitter is installed on one side of the slot and an infrared receiver on the other, facing each other.

The emitter works just like the white LED we turned on in Lesson 1—it emits light when powered, except that it produces infrared light, which is invisible to the human eye.

The comparison circuit on the module board turns this “on/off” change into a clean HIGH or LOW level and sends it out through the S pin.

The photoresistor module in Lesson 15 outputs an analog voltage that changes continuously with brightness.

This module is different: it has a comparison circuit inside that compares the “slowly changing” voltage on the receiver with a fixed threshold. If it exceeds the threshold, the output is HIGH; if it falls below the threshold, the output is LOW.

The program does not detect edges or count: it reads the S pin every 200 milliseconds. When it reads 0 (unobstructed, with a clear light path), the condition `sensor.value() == 0` is true, so it prints `Clear - HIGH  -> LED OFF` and turns off the white LED module connected to GPIO2; when it reads 1 (blocked), it takes the else branch, prints `Blocked - LOW  -> LED ON`, and turns the light on. Therefore, if the light path remains blocked, the same line will scroll in the Shell every 0.2 seconds. This is normal. The two lines of serial text are copied exactly from the original program; HIGH / LOW are fixed prompt messages, and the actual level is determined by the condition `= 0`.

Printers and automatic doors often use photo-interrupter sensors to detect whether an object is blocking the light.

In the program, the photo-interrupter sensor (GPIO33) is read: when unobstructed (LOW level 0), it prints Clear - HIGH -> LED OFF and turns the light off; when blocked (HIGH level 1), it prints Blocked - LOW -> LED ON and turns on the white LED module (GPIO2).
## Wiring Instructions

Disconnect the power, then wire it according to the table below: S to GPIO33, V to 5V in the POWER section, and G to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO33 | Digital input; read its HIGH or LOW level |
| V (Positive Power) | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| G (power ground) | GND | Must share a common ground, or the correct level cannot be read |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ Never mix up S, V, and G, and do not connect the signal pin to power. Make sure you use the GPIO33 pin, and check your connections before powering on.

![Wiring diagram](../media/p32_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the photo-interrupter sensor (GPIO33): when unobstructed (LOW level 0), it prints Clear - HIGH  -> LED OFF and turns the light off; when blocked (HIGH level 1), it prints Blocked - LOW  -> LED ON and turns on the white LED module (GPIO2).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: photo_interrupter
# Function: Photo-interrupter sensor: LED on when beam blocked
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Photo-interrupter ready!")
while True:
    if sensor.value() == 0:
        print("Clear - HIGH  -> LED OFF")
        led.value(0)
    else:
        print("Blocked - LOW  -> LED ON")
        led.value(1)
    time.sleep_ms(200)
```

## Code Explanation





This program reads the photo-interrupter sensor (GPIO33): when unobstructed (LOW level 0), it prints Clear - HIGH -> LED OFF and turns the light off; when blocked (HIGH level 1), it prints Blocked - LOW -> LED ON and turns on the white LED module (GPIO2).

**1. Initialize the photo-interrupter input and LED**

```python
from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Photo-interrupter ready!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `sensor` (GPIO33) reads the S pin of the photo-interrupter sensor; `led` (GPIO2) is set as an output.

**2. Main loop: switch the light state depending on whether the sensor is blocked**

```python
while True:
    if sensor.value() == 0:
        print("Clear - HIGH  -> LED OFF")
        led.value(0)
    else:
        print("Blocked - LOW  -> LED ON")
        led.value(1)
    time.sleep_ms(200)
```

*   Reading 0 means unobstructed (the light path is clear): the condition `sensor.value() == 0` is true, print `Clear - HIGH -> LED OFF`, and turn `led.value(0)` off; reading 1 means obstructed: take the else branch, print `Blocked - LOW -> LED ON`, and turn `led.value(1)` on.
*   `time.sleep_ms(200)`: Check once every 0.2 seconds.

## Experiment Results
![Experiment results](../media/p32_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, open the serial window (select a baud rate of 115200 in the lower-right corner). You will see:

- When your hand is not touching the module, the serial window prints `Clear - HIGH  -> LED OFF` at about 5 lines per second, and the white LED module on GPIO2 of the control board stays off;
- Take a business card, piece of paper, or folded piece of cardboard and **insert it into the middle of the U-shaped slot**. The display immediately changes to printing `Blocked - LOW  -> LED ON`, and the white LED module on GPIO2 lights up at the same time;
- Pull the paper out, and the display immediately returns to `Clear - HIGH  -> LED OFF` and the small light turns off;
- Quickly move a card back and forth across the slot opening. The two messages will alternate, and the small light will flash along with them, showing that the module responds very quickly.

> View the obstruction status `Clear - HIGH -> LED OFF` / `Blocked - LOW -> LED ON` in the Shell at the bottom of Thonny.

![Thonny serial output](../media/p32_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The program keeps displaying “clear,” and inserting a card does not cause any response**
Cause: The S pin is connected to a different GPIO.
Solution: First check whether the module’s power indicator is lit.

**Problem: The serial window keeps printing `Blocked - LOW  -> LED ON` and will not stop**
Cause: Something is blocking the slot, or the output level direction of your module is reversed.
Solution: First make sure the slot is clean and free of foreign objects. If your module outputs a HIGH level when unobstructed and a LOW level when obstructed, change the condition `sensor.value() == 0` to `== 1`, and swap the two printed messages.

**Problem: You block it once, but several lines of `Blocked - LOW` scroll by in the Shell**
Cause: The program prints the current status every 200 milliseconds; it is not counting.
Solution: This is normal. As long as the light turns on when blocked and turns off when unblocked, the module is working normally.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
