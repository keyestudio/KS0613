# Project 03: Traffic Light Module

## Overview

We see the traffic lights at intersections every day: stop at red, go at green, and wait when yellow is lit. How can they switch lights in sequence automatically? In this project, we’ll use a traffic light module and an ESP32 PLUS controller board to make a small traffic light that cycles automatically.

## Required Components

First, disconnect power from the controller board. Insert all the wires, check them against the wiring table, and only then power the controller board with a Type-C USB cable. The table below lists only the hardware and cables included in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Traffic light module](../media/KS6008.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×5 | Type-C USB cable ×1 | Traffic light module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; the traffic light module is the main component used in this project. The module is powered directly by the controller board: connect V to V (5V) on the controller board and GND to GND on the controller board. No external power supply is needed.

## Get to Know the Components

In the previous two lessons, we already saw the ESP32 PLUS controller board, jumper wires, and Type-C USB cable. The only new component in this project is the traffic light module.

![ Pinout](../media/KS6008_pinout.png)

The image above shows the pin positions on this module. The module has five pins in total: GND (common ground), V/VCC (positive power), and three “switch pins,” R, Y, and G. The negative terminals of the three LEDs are already connected together on the board and all connect to the GND pin. Their positive terminals are brought out separately as R, Y, and G, so each light can be controlled independently. Turn the module over in your hand and check the printed labels to confirm the actual pin order, because the label order may differ between production batches. Use the actual module as your reference when wiring it; don’t assume that “the red light is always on the left.”

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Traffic light module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA (all three lights on) |
| Maximum power | 0.5 W |
| Control signals | 3 digital signals (independent control of red / yellow / green) |
| Operating temperature | −10 ℃ ~ +50 ℃ |

Each of the three lights can be controlled independently and can be lit individually or in combination; when they are all on at the same time, pay attention to the controller board’s available total current.

Source of specifications: checked against the keyestudio official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![ Schematic](../media/KS6008.gif)

The diagram clearly shows that the negative terminals of the three LEDs join at the same GND, while their positive terminals are separated into R, Y, and G.

There is only one core principle we use: current flows from a HIGH level to a LOW level.

When the controller board sets a pin to a HIGH level (3.3V), current flows from this wire into the positive terminal of the LED, through the LED, and back to the controller board through the common GND, lighting the LED. When the pin is set to a LOW level (0V), there is no voltage difference between the two ends and no current flows, so the light goes out.

So, “controlling the traffic lights” essentially means “making different pins output a HIGH level at different times.”

A standalone LED must have a resistor connected in series; otherwise, excessive current will burn it out.

The first is the “Digital Pin Output” block (HIGH level/LOW level), which determines when a pin outputs a HIGH level and when it outputs a LOW level.

Each of the three circuits has a current-limiting resistor in series to limit the current to around ten milliamps and prevent GPIO overload; the module and controller board must share a common GND, otherwise no circuit is formed. The program outputs a HIGH level to each pin in sequence with delays; before switching, the previous pin should be set LOW to ensure only one light is on at a time. If two lights are on at once, you probably forgot to clear one output or connected the signal wires incorrectly. The three lights and delays make up the simplest sequential timing control.
## Wiring Instructions

Disconnect the power before wiring according to the table below. GND must be connected, or none of the three lights will turn on.

| Module pin | Controller board GPIO | Description |
| --- | --- | --- |
| GND | GND | Common ground; must be connected, or none of the three lights will turn on |
| V | V | Positive power; connect to V (5V) on the controller board (the V pin in DIGITAL) |
| R | GPIO26 | Red light control, HIGH level turns it on |
| Y | GPIO25 | Yellow light control, HIGH level turns it on |
| G | GPIO17 | Green light control, HIGH level turns it on |

Disconnect the power before inserting the wires; do not connect the signal wires to the controller board’s 3.3V or 5V pins; push the jumper wires in all the way to avoid poor contact.

![Wiring diagram](../media/p03_wiring.png)

The image shows the actual wiring. When connecting the wires, follow the labels printed on the module and the wiring table in this article.

## Example Program

The program blocks are shown below:

![Program block diagram](../media/p03_program.png)

## Program Explanation

![Program blocks, sections](../media/p03_part01.png)

- Startup initialization: Open serial port 0 at a baud rate of 115200; set GPIO26, GPIO25, and GPIO17 as outputs (for the red, yellow, and green lights).

![Program blocks, sections](../media/p03_part02.png)

- Upper half of the main loop: GPIO26 outputs a HIGH level to turn on the red light and prints `RED 2s`; after 2 seconds, it is set LOW. Next, GPIO25 outputs a HIGH level to turn on the yellow light and prints `YELLOW 1s`; after 1 second, it is set LOW.

![Program blocks, sections](../media/p03_part03.png)

- Lower half of the main loop: GPIO17 outputs a HIGH level to turn on the green light and prints `GREEN 2s`; after 2 seconds, it is set LOW, and then the program returns to the red light.

## Observed Results

![Experiment results](../media/p03_result.gif)

*Image: Actual results while the program is running (animated)*

After uploading the program, you’ll see the red light on the module turn on for 2 seconds and then go out; next, the yellow light turns on for 1 second and then goes out; finally, the green light turns on for 2 seconds and then goes out. This cycle repeats continuously. If you see the three lights turn on in this sequence, the experiment is successful. The serial monitor prints in a continuous cycle in the order `RED 2s` → `YELLOW 1s` → `GREEN 2s`, in sync with the on/off sequence of the red, yellow, and green lights.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![KidsBlock serial monitor output](../media/p03_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The serial monitor shows no output at all, but the red and green lights still turn on and off in rhythm**
Cause: The lights cycling indicates that the program is running. The problem is with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault in the light signal wires.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: All three lights are off, one light is off, or the lighting sequence/duration is incorrect**
Cause: The red light R is not connected to GPIO26, the yellow light Y is not connected to GPIO25, the green light G is not connected to GPIO17, or the common GND does not share a common ground; if only one light is off, first check its corresponding wire; if the sequence is wrong, check whether R/Y/G have been swapped.
Solution: Disconnect the power, then check R→GPIO26, Y→GPIO25, G→GPIO17, and GND→GND. The normal result is a cycle of the red light on for 2 seconds → yellow light on for 1 second → green light on for 2 seconds, with the serial monitor printing `RED 2s` → `YELLOW 1s` → `GREEN 2s` in sync: if the serial monitor is printing but the lights are off, check the corresponding signal wires and common ground; if the lights work normally but the serial monitor shows no text, check only the serial monitor settings.

Safety tip: Always disconnect the power before connecting or changing wires; do not reverse V and G, and do not connect signal wires to the positive power terminal.
