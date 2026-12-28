# Project 04: 6812 RGB Module

## Overview

When you turn on a computer or TV at night, the ambient lights behind it slowly change color, instantly creating a cozy atmosphere in the room. In this project, we’ll also make a little color-changing light using a small 6812 RGB module (with 4 cascaded LEDs on the board), so all 4 LEDs light up red, green, and blue in turn. Once connected, the 4 LEDs will change color in sync every second, while the serial monitor prints the current color name (`RED`、`GREEN`、`BLUE`).

## Required Components

First, disconnect power from the controller board. Connect all the wires, check them against the wiring table, and only then power the controller board with a Type-C USB cable. The list below includes only the hardware and wires in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![6812 RGB module](../media/KS6009.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×3 | Type-C USB cable ×1 | 6812 RGB module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; this project mainly uses the 6812 RGB module. For extended operation, it is recommended to add an external power supply connected to the controller board.

## Get to Know the Components

![ Pinout diagram](../media/KS6009_pinout.png)

It has only one S signal pin, and the color data is sent in sequence through this single wire. This differs from ordinary RGB modules, which have three signal pins: R, G, and B. The 6812 (WS2812-type) LEDs have not only three light-emitting chips (red, green, and blue) inside, but also a driver chip. This little chip acts like a “mail sorter”: it receives data from the signal wire, remembers its own color, and controls the brightness of the three light-emitting chips. There are 4 cascaded LEDs on this module, and the principle is exactly the same: the controller board sends 4 sets of color data at once, and the 4 LEDs each remember their data and display it together.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Single-wire serial (800 kHz, WS2812/6812 timing) |
| Number of LEDs | 4 cascaded, NEO_GRB order |

For this lesson, connect the module directly with jumper wires according to the wiring table. **There is no need to add a 300–500 Ω resistor in series or a 1000 µF capacitor in parallel**; neither component is included in the parts list or wiring diagram. Refer to the actual module for its onboard peripheral components. For extended applications involving multiple cascaded modules, long wires, or high-current power supplies, evaluate the power supply and signal compatibility separately.
## How It Works

![ Schematic](../media/KS6009.png)

Inside the driver chip are a shift register (which receives data in sequence), a latch (which “freezes” the received data), and three constant-current outputs (which drive the three light-emitting chips, respectively).

The data wire has only two states, HIGH and LOW. So how can it represent values such as “red 255, green 128, blue 0”?

To represent a “0”: the HIGH level lasts for about 0.3 microseconds, followed by a LOW level; the entire period is about 1.25 microseconds;

To represent a “1”: the HIGH level lasts for about 0.6 microseconds, followed by a LOW level; the entire period is also about 1.25 microseconds.

The voltage levels of the two logic states differ: the HIGH level is about 3.3 V, and the LOW level is about 0 V. The difference used to encode “0/1” is actually the **duration of the HIGH level** (about 0.3 µs or about 0.6 µs), not a difference in voltage level.

After the data is sent, the signal wire remains at a LOW level for more than 80 microseconds. All the LEDs then “latch” simultaneously and display the colors just received—this corresponds to strip.show() in the program.

Each LED takes 24 bits for its own color and automatically forwards the remaining data to the next LED, so the number of LEDs determines the transmission length. When the signal wire remains at a LOW level for more than 80 microseconds, all LEDs latch at once. If the power supply is insufficient or the wires are too long, the LEDs at the end of the chain may flicker or show incorrect colors. Adding a capacitor across the power supply or a small resistor in series with the data wire can help.
## Wiring Instructions

The basic idea is simple: connect the module’s G to ground on the controller board, V to the V (5V) power supply, and S to a GPIO that can output a digital signal. This project uses GPIO25; note that GPIO output is still 3.3V logic.

| Module pin | Controller board GPIO / power | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | Single-wire data line; the LEDs will not respond if connected to the wrong pin |
| V (positive power) | V | Connect to V (5V), which matches the IO voltage level (DIGITAL’s V pin) |
| G (ground) | GND | Must share a common ground; otherwise, the data has no reference level |

Wiring note: connect the wires with the power off. Before plugging in or unplugging jumper wires, disconnect the Type-C cable to avoid accidentally touching an adjacent pin and causing a short circuit. Push the jumper wires all the way in. If a female connector is not fully seated on the pin header, contact resistance will increase, which can cause the lights to flicker or change colors unpredictably.

After connecting everything, don’t power it on yet. Use your finger to check each connection: is S in the GPIO25 hole, V in the 5V hole, and G in the GND hole? Once you’ve confirmed they’re correct, plug in the USB cable.

(Read the letters, not the positions)

![Wiring diagram](../media/p04_wiring.png)

The diagram shows the actual wiring. When connecting the wires, refer to the labels printed on the module and the wiring table in this text.

## Example Program

The program blocks are shown below:

![Program block diagram](../media/p04_program.png)

## Program Explanation

![Program blocks by section](../media/p04_part01.png)

- Startup initialization: Open the serial monitor, initialize 4 6812 LEDs on GPIO25, set the brightness to 80, and print `6812 RGB module test start`.

![Program blocks by section](../media/p04_part02.png)

- Main loop: Fill all 4 LEDs with red, green, and blue in turn. After displaying each color, print its name (`RED`/`GREEN`/`BLUE`) and wait for 1 second.

- Colors are made by combining three values from 0 to 255 for R, G, and B. Change these three values to create any color.

## Observed results

![Observed results](../media/p04_result.gif)

*Figure: Actual results while the program is running (animated)*

1. All **4 LEDs on the board light up synchronously** in the order **red → green → blue**, with each color staying on for **1 second**; after one cycle, the sequence starts over.
2. The serial monitor synchronously prints `RED`, `GREEN`, and `BLUE`, which can be compared with the LED colors.

If all 4 LEDs light up together and the three colors appear in the correct order, the single-bus data transmission and LED decoding are both working normally.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p04_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The serial monitor shows no output at all, but the 4 LEDs still cycle through red, green, and blue**
Cause: The LEDs changing color indicates that the program is running. The problem is with serial monitoring (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a single-bus signal fault.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: The 4 LEDs do not light up, only the first one lights up, or the colors jump around**
Cause: Module S is not connected to GPIO25, V is not connected to 5V, G does not share a common ground, or the single-bus/pin-header connection is poor; if only the first LED lights up, it means the first LED received the data but the downstream LEDs did not receive it correctly or were not refreshed. Colors jumping around is usually caused by loose wiring resulting in data transmission errors.
Solution: Disconnect the power, then check S→GPIO25, V→DIGITAL header 5V, and G→GND, and make sure every jumper wire is firmly inserted. Under normal operation, the serial monitor first prints `6812 RGB module test start`, then synchronously prints `RED`, `GREEN`, and `BLUE`, while all 4 LEDs change color together every 1 second: if the serial monitor shows color messages but the LEDs do not light up or only the first one lights up, check the LED module power supply and S wire; if the LEDs work normally but the serial monitor shows no text, check only the serial monitor settings.

Safety tip: Always disconnect the power before wiring or changing connections; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
