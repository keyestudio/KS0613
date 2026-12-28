# Project 09: 4-Digit 7-Segment Display Module

## Overview

In this project, we connect a 4-digit 7-segment display module to the ESP32 PLUS controller board and turn it into a little stopwatch that runs on its own. Just connect the wires and run the program: the variable `n` starts at 1, increments by 1 every second, and loops 10000 times. Meanwhile, the serial monitor prints `count = ` and the current count n on two separate lines. The display has only 4 digits, and the program does not limit n to 9999; when n=10000 on the final iteration, the screen displays only the first four digits, `1000` (see “Observed results” for details).

## Required components

Before you begin, disconnect power from the controller board. Connect all the wires, check them against the wiring table, and then power the controller board using a Type-C USB cable. Only hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![4-digit 7-segment display module](../media/KS6060.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×4 | Type-C USB cable ×1 | 4-digit 7-segment display module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; this project mainly uses the 4-digit 7-segment display module. For long periods of operation, it is recommended to add an external power supply, connected to the controller board.

## Get to know the components

![ Pinout](../media/KS6060_pinout.png)

The image above shows the pin locations on this module. The actual module is generally marked with 4 names: GND, VCC, DIO, and CLK.
- GND: The negative power terminal, or ground, of the module. It must be connected to the controller board's ground; otherwise, the signal will have no reference point.
- VCC: The positive power terminal. In this project, connect it to V (5V).
- DIO: The data line. The controller board uses it to send “what to display” to the chip one bit at a time.
- CLK: The clock line. It tells the chip, “The data on the line can be read now.” Unlike the buttons and touch modules in previous lessons, the 4-digit 7-segment display does more than just “turn on or off”; it can display the digits 0–9 and the letters A–F.

### Technical parameters

| Parameter | Value |
| --- | --- |
| Module model | 4-digit 7-segment display module (TM1650) |
| Operating voltage | DC 5 V |
| Control signal | 2-wire serial (TM1650: CLK / DIO) |
| Number of display digits | 4-digit 7-segment, multiplexed scanning |
| Driver chip | TM1650 |
| Operating temperature | 0 ℃ ~ +50 ℃ |
| Module dimensions | Approx. 45 × 21 × 10 mm |

The driver chip is TM1650, which communicates over 2 wires; it is **not a 74HC595**. Use the dedicated TM1650 library, and wire it according to CLK/DIO.

Source of parameters: Checked against the Parameters / Specifications table in keyestudio's official English module documentation and BOM production materials.

## How it works

So, “displaying a number” essentially means “controlling which segments are powered on.”

The current-limiting resistors for each segment are already built into the module, so we don't need to calculate or connect resistors ourselves—this is one of the benefits of modular components.

Inside the chip, it is like a flashlight that rapidly shines on each position in turn: first, it lights up the 1st position and displays its number; then it immediately turns off the 1st position and lights up the 2nd; then it lights up the 3rd and 4th positions, and so on. The positions cycle several hundred times per second.

Brightness control: There are 8 brightness levels inside the chip, adjustable by command.

This is also why we need only 4 wires for the connection.

The diagram shows the general principle only; refer to the main text of this project for the chip model and pins.

![How the 4-digit 7-segment display works](../media/p09_digit_tube_schematic.png)

The four-digit display itself cannot represent 10000; this project retains the boundary behavior of the original SB3 and does not change the loop limit to 9999.

The display packages the seven light-emitting diode segments a–g together. In a common-cathode type, the negative terminals of the segments are connected together, and segment codes are sent by digit; in a common-anode type, the logic is reversed. TM1650 receives display commands over the two wires CLK and DIO, stores them internally in a buffer, and rapidly scans the four digits in turn, making them appear to be lit simultaneously to the naked eye. Brightness is controlled by the chip's constant-current levels, so only two signal wires are needed. The segment-code table determines which segments light up for each digit; an incorrect segment code will display garbled characters.
## Wiring instructions

The general idea is: first power the module (VCC to V, GND to GND), then connect the two signal wires to the BUS I2C header on the controller board. TM1650 uses two serial signal lines, CLK (clock) and DIO (data). The “TM1650 Clear” and “TM1650 Display String” blocks in KidsBlock **do not have CLK/DIO pin selection fields**; the extension library is fixed to use the ESP32 PLUS default I2C pins: SDA=GPIO21, SCL=GPIO22 (the same BUS I2C header as the OLED in Lesson 10). The generated Arduino code is `Wire.begin();` (ESP32 default SDA=GPIO21, SCL=GPIO22), and there are no DIO_PIN / CLK_PIN variables in the program, so the wiring must connect DIO→SDA and CLK→SCL on BUS I2C.

| Component pin (silkscreen) | Controller board GPIO | Description |
| --- | --- | --- |
| GND | G (GND) | Negative power terminal; must share a common ground |
| VCC | V | Use V (5V) for power; connect to the V hole on the BUS I2C header, matching the module's 5V rating |
| DIO | GPIO21 (SDA) | Data line; the extension is fixed to the default I2C SDA, and the block has no pin field |
| CLK | GPIO22 (SCL) | Clock line; the extension is fixed to the default I2C SCL, and the block has no pin field |

Wiring note: Always disconnect the power before wiring; do not swap DIO and CLK (DIO→SDA, CLK→SCL); do not connect the signal lines to 5V; push the jumper wires all the way in. The module has male pins and the controller board has female sockets, so use female-to-female jumper wires. Poor contact can cause the display to flicker. To use other GPIOs, switch to a TM1650 library/blocks that support the specified pins; this project's SB3 file cannot be configured.

Look at the wiring diagram above again: GND to G, VCC to V (5V), DIO to SDA (GPIO21), and CLK to SCL (GPIO22). The four wires are connected exactly to the BUS I2C header, with none added or missing, so you can power it on.

![Wiring diagram](../media/p09_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the module's silkscreen labels and the wiring table in this tutorial.

## Example program

The program blocks are shown below:

![Program block diagram](../media/p09_program.png)

## Program explanation

![Program block breakdown](../media/p09_part01.png)

- Startup initialization: Set the serial baud rate to 115200, clear the TM1650 display, print `4 bit 7-seg stopwatch start`, and set the variable `n = 0`.

![Program block breakdown](../media/p09_part02.png)

- The main loop repeats 10000 times: increment `n` by 1, convert `n` to a string using the “join” block, then pass it to “TM1650 Display String”; print `count = ` and the current `n` to the serial monitor, and wait 1 second. The program does not check the 4-digit limit or perform modulo/wraparound handling. The boundary is reached on the 10000th loop: after the string `"10000"` is passed in, the TM1650 library `displayString` writes only the first 4 digits, so the display shows `1000`; it does not wrap around.

## Observed results

![Experiment results](../media/p09_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

1. After power-on, the display quickly shows **0001**, while the serial monitor prints `count = ` and `1` on two lines.
2. The number increments every second: 0001, 0002, 0003… All four digits remain lit together, with uniform brightness.
3. After counting to **9999**, on the next second `n=10000`: the TM1650 library's `displayString` implementation loops through `i = 0..iNumDigits-1` (4 digits) and takes `aString[i]` one by one, writing only the **first 4 characters** of the string. Therefore, the fifth digit of `"10000"` is truncated, and the display shows **1000** (it does not wrap around to `0000`, flicker, or report an error); the serial monitor still prints `count = ` and `10000` in full. After that, the 10000 loops finish and the program stops (press the reset button to start again).

A four-digit display cannot represent 10000; this project retains the original SB3 boundary behavior and does not change the loop limit to 9999. To avoid exceeding the limit, the program must be changed: set the repeat count to 9999, or apply modulo to `n` before displaying it (`n % 10000`), but in that case the 10000th iteration will display `0000`; the example program does neither. The number **increments automatically and uniformly**, with the count output to the serial monitor at the same time. If one segment does not light (for example, the middle bar is missing from “8”), the module itself is the problem; if the whole display is dark, first check the power supply and wiring as described in the next section.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p09_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: No serial output or the display is completely dark**
Cause: The baud rate or serial port is incorrect, or DIO/CLK is not connected to the default BUS I2C pins, or there is no common ground.
Solution: Set the baud rate to 115200 and select the correct serial port; with the power off, check DIO→SDA (GPIO21), CLK→SCL (GPIO22), V→V, and G→GND.

**Problem: Upload error `Error during build`**
Cause: “Display number” only accepts strings; inserting a numeric variable directly will cause compilation to fail.
Solution: Add a “join” block beforehand to convert the number to text before displaying it (the project has been fixed).

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal lines to the positive power supply.