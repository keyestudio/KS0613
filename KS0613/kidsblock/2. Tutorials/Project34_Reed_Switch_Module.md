# Project 34: Reed Switch Module

## Overview

In this project, we’ll connect a reed switch module to the ESP32 PLUS controller board and make a small device that “lights up when a magnet comes near.” We’ll connect the module with jumper wires, run the program, and then bring a small magnet close to the module and move it away. The program polls every 0.2 seconds, and a message appears on the screen while the small light on GPIO2 turns on at the same time. Move the magnet away, and the message and light return to their original states.

## Required components

Before getting started, one thing: **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the table below, and only power the controller board after confirming everything is correct. When connecting or disconnecting jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board's pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Reed switch module](../media/KS6015.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Reed switch module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; this project mainly uses the reed switch module. The reed switch module is powered directly from 5V on the controller board's POWER header and does not require an external power supply. We also use the white LED module from Lesson 1 (the module's LED S pin connects to GPIO2). Connect the reed switch module's S pin directly to GPIO33; testing with the wiring in this lesson confirmed that HIGH and LOW levels can be recognized correctly.

> Note: A reed switch module is a “switch-type” sensor. It does not give you a numerical magnetic field strength; it only tells you “whether there is a magnet.” If you need to measure magnetic field strength, you need a linear Hall-effect sensor, which is not covered in this project.

## Get to know the components

![ Pin diagram](../media/KS6015_pinout.png)

The image above shows the pin positions on this module. The three pins are S, V, and G. Match them to the silkscreen when wiring; do not guess.

The reed switch module has a simple appearance: a small black circuit board with a tiny transparent glass tube soldered onto it—that is the **reed switch**. There are also a few SMD resistors, a small indicator light, and a three-pin header (the silkscreen labels, from top to bottom, are S, V, and G). You’ll notice that the glass tube is fragile when you hold it. **Never squeeze it or bend its leads**. If the glass casing cracks, the reeds inside will no longer be protected, and the module will be ruined.

### Technical specifications

| Parameter | Value |
| --- | --- |
| Module model | Reed switch module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital |
| Trigger condition | The reeds close and conduct when a magnet approaches, and open when it moves away; observed in this lesson: S=HIGH without a magnet, S=LOW with a magnet (active-low) |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

A reed switch is a mechanical contact, so it has slight contact bounce during operation and a limited lifespan; it is suitable for low-frequency detection such as opening and closing doors or windows.

Source of specifications: Checked against the keyestudio official module English documentation (Parameters / Specifications table) and BOM production documentation.

## How it works

![ Schematic](../media/KS6015.gif)

The reed switch itself is just a switch; it does not output HIGH or LOW levels on its own.

The small circuit on the module connects a pull-up resistor to it: when the reeds are open, the resistor pulls the S pin HIGH; when the reeds close, the S pin is pulled LOW.

In this lesson, based on the actual test and program, the two states are defined as follows (**a LOW level is active when a magnet approaches**):

- **No magnet**: reeds open → S outputs `HIGH` (1) → the program's `reading = 0` condition is false, so it takes the else branch → GPIO2 outputs LOW, the light is off, and the serial monitor prints `No magnet -> LED OFF`.
- **Magnet near the reed switch**: reeds close → S outputs `LOW` (0) → the program's `reading = 0` condition is true → GPIO2 outputs HIGH, the light turns on, and the serial monitor prints `Magnet detected -> LED ON`.

In other words, the effective trigger polarity measured for the module in this lesson is “magnet approaches → LOW level”; the logic direction and the two serial labels are both determined by these two states. **Polarity calibration**: If your module gives the opposite readings (LOW with no magnet and HIGH with a magnet), make these two synchronized changes: ① Change the condition from `reading = 0` to `reading = 1` (change to HIGH-level triggering); ② Swap `Magnet detected` and `No magnet` in the two serial messages to ensure that “light on” still corresponds to `LED ON` and “light off” still corresponds to `LED OFF`. The wiring diagram, program screenshot, and serial output in this lesson correspond to the states above: “magnet approaches → LOW level.”

For reading, the program uses the `read digital pin` block every 0.2 seconds to read the current level on the S pin (GPIO33). The result is either `HIGH` (1) or `LOW` (0), corresponding to “no magnet” and “magnet present,” respectively. Then `if reading = 0` directly checks the current state and updates the GPIO2 light and serial message in the next polling cycle.

This is called **level polling, not edge triggering**: the program only recognizes “whether the level is HIGH or LOW right now.” It does not save the previous reading or detect the instant when the magnet “just moved close” or “was just moved away.” While the magnet remains in place, the output stays in the same state; after the magnet is moved close or away, the change is reflected within at most about 0.2 seconds (one loop cycle). If the magnet quickly passes by and moves away between two polling cycles, the program may not read it at all. This lesson is about static detection and does not need to capture this kind of momentary action; if you want to trigger only at the moment of an action, you need to save the “previous state” and compare edges. The example program does not include this step.
## Wiring instructions

After disconnecting the power, wire the components according to the table below. Check each wire one by one to make sure everything is correct before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Reed switch module S | GPIO33 | Digital signal input; the program uses it to determine whether a magnet is present |
| Reed switch module V | POWER area 5V | Connect to POWER area 5V (5V) as shown in the wiring diagram |
| Reed switch module G | GND | Share a common ground; this must be connected, or the signal will have no reference point |
| White LED module S | GPIO2 | The module LED's signal pin |
| White LED module V | 3V3 | Module power positive; connect to the V column in the io2 row of the ANALOG area (3.3V) (ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p34_wiring.png)

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p34_program.png)

## Program explanation

![Program block sections](../media/p34_part01.png)

- Startup initialization: Set GPIO33 as an input (reed switch signal) and GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Reed switch ready. Bring a magnet close!`.

![Program block sections](../media/p34_part02.png)

- Main loop: When GPIO33 is 0 (the magnet is close and the reed switch closes), turn on GPIO2 and print `Magnet detected -> LED ON`; otherwise, turn it off and print `No magnet -> LED OFF`. Wait 0.2 seconds each cycle.

## Observed results

After the upload succeeds, open the serial monitor (baud rate 115200). You should see:

1. When the program starts, one line of `Reed switch ready. Bring a magnet close!` first appears on the screen, followed by one status line every 0.2 seconds.
2. When there is no magnet, the line reads `No magnet -> LED OFF`, and the white LED module on GPIO2 remains off.
3. Take a small magnet and slowly bring it close to the glass tube of the reed switch module. When it is close enough to attract and close the reed switch (the distance depends on the magnet's strength and orientation, and the module's position; it is not fixed at a specific number of centimeters), the line changes to `Magnet detected -> LED ON` during the next polling cycle (within at most about 0.2 seconds), and the small light **turns on**.
4. Move the magnet away. After the next polling cycle, the line changes back to `No magnet -> LED OFF` and the small light turns off; if the magnet stays in place without moving, the line remains unchanged.
5. Repeatedly move the magnet close and away. The small light and text switch in sync, indicating that the experiment was successful.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p34_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: There is no output at all in the serial monitor, but the white LED on GPIO2 still lights when the magnet is brought close and turns off when it is moved away**
Cause: If the light changes with the magnet, the program and reed switch signal are working correctly. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault in the reed switch or LED signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board; if there is still no output, replace the USB cable with one that can transmit data.

**Problem: The small light does not turn on when the magnet is brought close, and the serial monitor continuously displays `No magnet -> LED OFF`**
Cause: Usually, S is not connected to GPIO33, V is not connected to POWER area 5V, G does not share a common ground, or the magnet is too weak or too far from the glass tube to close the reed switch; if the module polarity is reversed, it will continuously display `No magnet`.
Solution: Disconnect the power, check that S→GPIO33, V→POWER area 5V, and G→GND are connected correctly, and press the connections firmly into place; try a stronger magnet and slowly bring it close to the glass tube; if the behavior is exactly reversed, follow the two steps under “How it works” to calibrate the polarity.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the power positive terminal.
