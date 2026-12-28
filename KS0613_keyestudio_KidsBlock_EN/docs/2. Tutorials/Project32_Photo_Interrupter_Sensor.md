# Project 32: Photo-Interrupter Sensor

## Overview

When the office printer is printing, it can tell on its own whether the paper has run out; when the gears in some small toys turn, the machine can count each rotation clearly. How do these machines “see” when something passes by? In this project, we’ll use a photo-interrupter sensor to make a small device that “lights up as soon as something blocks it.”

## Required Components

Before getting started, one thing to note: **Do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the table below, and only power the controller board once you have confirmed everything is correct. Plugging or unplugging jumper wires while powered can easily cause a wire end to touch an adjacent pin and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![photo-interrupter sensor](../media/KS6014.jpg) | ![white LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Photo-interrupter sensor ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses a photo-interrupter sensor and the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). **Power the two modules separately**: connect the photo-interrupter sensor’s V pin to 5V in the POWER area, and the white LED module’s V pin to 3V3; the two modules do not share the same power supply, and no external power supply is needed. Connect the photo-interrupter sensor’s S pin directly to GPIO33. Testing with the wiring in this lesson confirms that it can correctly detect HIGH and LOW levels. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

![Pin diagram](../media/KS6014_pinout.png)

Take a photo-interrupter sensor and have a look at it. It is easy to recognize: a small black board with a black U-shaped plastic piece standing on it, like a little clip with its mouth open.
- S: Signal, the signal output pin.
- V: Voltage, the positive power pin.
- G: Ground, the power ground. It must share a common ground with the controller board for the circuit to work.
Note: The module pins are labeled S/V/G on the actual component. Do not treat them as “+ / -” and connect them arbitrarily. S is the signal pin; if connected to the wrong position, the module will not work. This module does not require any library files; you can use it directly with the Read Digital block or the `read digital pin` block.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Photo-interrupter sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 30 mA |
| Maximum power | 0.2 W |
| Control signal | Digital |
| Detection method | Infrared beam interruption; S outputs a LOW level (0) when unobstructed and a HIGH level (1) when blocked (consistent with the program condition “Read digital pin IO33 = 0”) |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The slot has a limited width, so the object being detected must completely block the optical path. Software debouncing is recommended when using it for counting.

Source of parameters: checked against the official keyestudio module English documentation (Parameters / Specifications table) and BOM production materials.

## How It Works

![Schematic](../media/KS6014.gif)

The receiver turning on and off is just a small change in the internal current.

There is also a small comparator circuit on the module. It amplifies and shapes this small change, then outputs a clean HIGH or LOW level on the S pin.

The physical component, wiring diagram, program screenshot, and serial monitor screenshot in this lesson all correspond to the following two clearly defined states (**HIGH level when blocked**, based on the program condition “Read digital pin IO33 = 0”):

- **Unblocked (optical path clear)**: S outputs `LOW` (0) → the program condition `reading = 0` is true → GPIO2 outputs LOW, the light is off, and the serial monitor prints `Clear - HIGH -> LED OFF`.
- **An object such as a piece of paper blocks the slot**: S outputs `HIGH` (1) → the condition is false, so the else branch runs → GPIO2 outputs HIGH, the light is on, and the serial monitor prints `Blocked - LOW -> LED ON`.

The active trigger polarity is “LOW when unblocked, HIGH when blocked,” and the comparison direction is determined by the condition `= 0`; the two serial messages are copied exactly from the original program (HIGH / LOW are fixed message text; the actual levels are determined by the condition). If testing shows that your module works in exactly the opposite way (HIGH level when unblocked and LOW level when blocked), change the program condition to `= 1` and swap the two serial messages accordingly. This will not damage the module.

Read the level: the `read digital pin` block checks the S pin every short while and returns `HIGH` (HIGH level) or `LOW` (LOW level).

When the office printer is printing, it can tell on its own whether the paper has run out; when the gears in some small toys turn, the machine can count each rotation clearly. How do these machines “see” when something passes by?
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO33 | Digital input; reads its HIGH or LOW level |
| V (positive power) | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| G (power ground) | GND | Must share a common ground, or the correct level cannot be read |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Module positive power; connect to the V column on the io2 row in the ANALOG area (3V3), not to 5V |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p32_wiring.png)

When inserting it, hold the plastic head of the jumper wire and push it onto the pin. Do not pull on the wire insulation.

## Example Program

The program blocks are shown below:

![Program Blocks](../media/p32_program.png)

## Program Explanation

![Program Blocks by Section](../media/p32_part01.png)

- Startup initialization: Set GPIO33 as an input (photo-interrupter signal) and GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Photo-interrupter ready!`.

![Program Blocks by Section](../media/p32_part02.png)

- Main loop: Check whether “read digital pin IO33 = 0.” If the condition is true (the optical path is unobstructed), print `Clear - HIGH -> LED OFF` and set GPIO2 to output a LOW level to turn off the light; otherwise (the path is blocked), print `Blocked - LOW -> LED ON` and set GPIO2 to output a HIGH level to turn on the light. Wait 0.2 seconds after each iteration.

## Observed Results

![Test Results](../media/p32_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

After the upload succeeds, open the serial monitor (select a baud rate of 115200 in the lower-right corner). You will see:

- When your hand is not touching the module, the serial monitor prints `Clear - HIGH -> LED OFF` at a rate of about 5 lines per second, and the white LED module on GPIO2 of the controller board remains off;
- Take a business card, a piece of paper, or a folded piece of cardboard and **insert it into the middle of the U-shaped slot**. The display immediately changes to print `Blocked - LOW -> LED ON`, and the white LED module on GPIO2 lights up at the same time;
- Remove the paper, and the display immediately returns to `Clear - HIGH -> LED OFF`; the small light turns off;
- Quickly move a card back and forth across the slot opening. The two messages appear alternately, and the small light flashes along with them, indicating that the module responds quickly.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial Monitor Output](../media/p32_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and Safety Tips

**Problem: The serial monitor shows no output at all, but the white LED module on GPIO2 turns on and off normally when the slot is blocked**
Cause: The program is running; the problem is with the serial settings (baud rate or wrong serial port selected) or the USB cable cannot transmit data.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: After inserting a piece of paper, the serial monitor keeps displaying `Clear - HIGH -> LED OFF`, and the light does not turn on**
Cause: Usually, S is not connected to GPIO33, V is not connected to 5V, G does not share a common ground, or the paper does not fully block the optical path inside the U-shaped slot.
Solution: Disconnect the power, then check S→GPIO33, V→5V in the POWER area, and G→GND. Make sure the jumper wires are firmly inserted. Insert the paper fully into the middle of the slot opening to block the beam; do not block only half of it.

Safety tip: Always disconnect the power before wiring or changing wires. Do not reverse the connections for V and G, and do not connect the signal wire to the positive power terminal.
