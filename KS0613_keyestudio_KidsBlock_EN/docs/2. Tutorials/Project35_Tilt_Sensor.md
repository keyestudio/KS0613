# Project 35: Tilt Sensor

## Overview

In this project, we’ll connect the tilt sensor to the ESP32 PLUS controller board to make a small device that “lights up when tilted.” First, connect a few wires as shown in the diagram, then run the program, and tilt the sensor back and forth by hand. The program will poll every 0.2 seconds, displaying a prompt on the screen while the small light on GPIO2 turns on; when the sensor is level again, the prompt and light return to their original states.

## Required Components

Before you begin, one reminder: **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the table below, and only power the controller board after confirming everything is correct. When connecting or disconnecting jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Tilt sensor module](../media/KS6017.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Tilt sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses the tilt sensor module. The tilt sensor module is powered directly from the 5V pin in the controller board’s POWER header, so no external power supply is needed. We also use the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). Connect the tilt module’s S pin directly to GPIO33; testing with the wiring in this lesson confirms that HIGH and LOW levels are recognized correctly.

## Get to Know the Components

When you get it, you’ll notice how small it is: a tiny black board with a small black cylindrical component soldered onto it, and three white silkscreen labels—S, V, and G—printed along the edge of the board (on the unit used in this lesson, they are S, V, and G from top to bottom). This black cylindrical component is the core of the module. Its technical name is a “ball switch,” also called a “tilt switch.”

![ Pinout](../media/KS6017_pinout.png)

The diagram above labels the module’s three pins: S is the signal pin and outputs a HIGH or LOW level; V connects to the positive power supply; G connects to ground. On the unit used in this lesson, the labels printed beside the header pins are S, V, and G from top to bottom. **Always follow the labels printed on the board you have**; do not connect wires from memory.

There is one thing about this module you need to understand first: it is not an “angle sensor.” It won’t tell you “it’s tilted 23 degrees”; it will only tell you “it’s tilted” or “it’s not tilted.” It’s like a household light switch: it has only on and off, with no intermediate state. This is important; keep this in mind when writing the program and observing the results.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital |
| Trigger condition | The ball shifts, connecting or disconnecting the internal contacts and toggling the output |
## How It Works

The ball switch itself is just a mechanical switch; it does not output HIGH or LOW levels on its own. The small circuit on the module (a pull-up resistor and an indicator light) converts the open or closed state into clean HIGH and LOW levels and sends them to the controller board. What we read is a digital value.

![ Principle](../media/KS6017.gif)

The trigger orientation depends on the structure of the ball switch inside the module and the module’s installation direction. The manufacturer has not specified a fixed angle threshold, and there is no “set angle” option in the instructions; there may be slight differences between modules.

Hold the module in your hand and tilt it slowly while watching the serial monitor. The direction in which the reading changes is its trigger orientation.

When installing it in a project, first test which direction triggers it, then secure the module in that direction.

We use the `read digital pin` block to read it. It answers just one question: is this pin currently at a HIGH level or a LOW level?

There is no “edge detection” in the program’s main loop: it reads the current level of GPIO33 every 0.2 seconds. If it reads 0, it turns on the small light and prints `TILT! Tilted`; otherwise, it turns the light off and prints `Level - flat`. It does not save the previous state or distinguish between “just tilted” and “held tilted”—this is called **level polling**. As long as the sensor remains tilted, it continuously outputs the tilted state, with a maximum delay of about 0.2 seconds between the action and the display. If the sensor is tilted and returned to level quickly between two polls, the program may miss it. If you want it to trigger only once at the moment it “changes from level to tilted,” you need to save the previous state and compare for an edge; the example program does not do this.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO33 | Reads the HIGH or LOW level output by the module |
| V (positive power) | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| G (ground) | GND | Must share a common ground; otherwise, the signal has no reference point and readings will be erratic |
| White LED module S | GPIO2 | Module LED signal pin |
| White LED module V | 3V3 | Module positive power; connect to the V column in the io2 row of the ANALOG area (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p35_wiring.png)

The module needs to communicate, so connect S to a GPIO that can read digital signals.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p35_program.png)

## Program Explanation

![Program blocks by section](../media/p35_part01.png)

- Startup initialization: Set GPIO33 as an input (tilt signal) and GPIO2 as an output (LED), set the serial port to 115200, and print `Tilt sensor ready`.

![Program blocks by section](../media/p35_part02.png)

- Main loop: When GPIO33 is 0 (tilted), turn on GPIO2 and print `TILT! Tilted`; otherwise, turn it off and print `Level - flat`. Wait 0.2 seconds after each loop.

## Observed Results

After the program uploads successfully, you’ll see the following behavior:

1. **When first powered on**: Place the module flat as shown in this lesson (the untriggered position). The white LED module on GPIO2 is off; the serial monitor first displays a line of `Tilt sensor ready`, then prints a line of `Level - flat` every 0.2 seconds. If the module is already in the triggered position when powered on, it will directly print `TILT! Tilted` and light the LED. Place it flat to return to the normal state.
2. **Slowly tilt the module**: When tilted to the triggered position, the ball inside the module closes the switch, and the white LED module on GPIO2 **lights up** (this is reflected in the next polling cycle, after at most about 0.2 seconds). The line on the screen also changes to `TILT! Tilted`.
3. **Return the module to an upright, flat position**: The small light turns off, and the screen returns to `Level - flat`.
4. **Tilt and flatten it repeatedly**: The light and text switch in sync. Polling occurs every 0.2 seconds, so switching may lag by up to about 0.2 seconds; it does not respond instantaneously to an edge.

If the text on the screen never changes, don't change the code yet. Check the wiring again—there's a very good chance the S pin is in the wrong position or the wire isn't firmly inserted.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p35_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: Nothing appears in the serial monitor, but the white LED on GPIO2 turns on and off normally when tilted**
Cause: Since the light changes with the module's orientation, the program and tilt signal are working normally. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not with the module or LED signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: Tilting it in any direction has no effect, and the serial monitor keeps displaying `Level - flat`**
Cause: Usually, S is not connected to GPIO33, V is not connected to 5V in the POWER section, G does not share a common ground, or a jumper wire is making a loose connection. The tilt direction may also be wrong (this module only triggers in a specific position; tilting in any direction will not trigger it).
Solution: Turn off the power, then check that S→GPIO33, V→5V in the POWER section, and G→GND, and make sure the wires are firmly inserted. Hold the module and slowly tilt it in different directions to see which direction changes the display to `TILT! Tilted`, then secure it in that direction.

Safety tip: Always disconnect the power before connecting or changing wires. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
