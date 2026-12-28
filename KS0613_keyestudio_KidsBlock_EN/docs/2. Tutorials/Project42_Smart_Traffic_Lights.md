# Project 42: Smart Traffic Light

## Overview

In this project, we’ll make a smart traffic light like this: the traffic light module controls the lights, the 4-digit display counts down second by second, and the button module acts as the “pedestrian button.” Connect these three components to the ESP32 PLUS and run the program.

## Required Components

A quick reminder before you get started: **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the table below, and make sure everything is correct before powering on the controller board. When connecting or disconnecting jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Female-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×12 | Type-C USB cable ×1 |
| ![Traffic light module](../media/KS6008.jpg) | ![Button module](../media/KS6012.jpg) | ![4-digit display module](../media/KS6060.jpg) |
| Traffic light module ×1 | Button module ×1 | 4-digit display module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board. This project uses a traffic light module, a button module, and a 4-digit display module. All three modules draw power from the power pins on the controller board and do not need an external power supply.

| Module | Operating voltage | Output/display range | Accuracy/resolution | Interface type | Pin definitions |
| --- | --- | --- | --- | --- | --- |
| Traffic light module  | 3.3V ~ 5V | 3 digital outputs (on/off) | Not applicable (digital output, no intermediate state) | 3 digital-level inputs | V power pin, GND common ground, R, Y, G are the three signal pins |
| Button module  | 3.3V ~ 5V | 1 digital output (pressed/released) | Not applicable (digital output) | 1 digital output | S signal pin, V power pin, G ground pin |
| 4-digit display module  | 3.3V ~ 5V | Can display 0 ~ 9999 | 1 digit (minimum change of 1) | 2-wire serial (TM1650 chip, CLK + DIO) | V power pin, G ground pin, CLK clock pin, DIO data pin |
| Controller board ESP32 PLUS | 5V power / 3.3V logic | ADC 0 ~ 4095, GPIO HIGH/LOW levels | — | Digital I/O, PWM, ADC | Refer to the silkscreen on the actual board |

## How It Works

Traffic light module: It combines three LEDs—red, yellow, and green—each with its own control line (R, Y, G). Applying a HIGH level turns the LED on.

![Traffic light module schematic](../media/KS6008.gif)

The module has a pull-up resistor, so the S pin is at a HIGH level when released and is pulled to a LOW level when pressed.

The program repeatedly checks whether GPIO33 equals 0 in the main loop: whenever it reads a LOW level, it performs one “switch” without comparing the button’s previous state or waiting for it to be released. So a short press advances one light; if the button is held down, the program will enter the branch again and advance further whenever the 0.3-second delay at the end of each branch finishes and the pin is still at a LOW level.

![Button module schematic](../media/KS6012.gif)

The program runs as a state machine: the current light color and remaining time determine the next action, the button advances the state, and the 4-digit display shows the current countdown. The three outputs are common-cathode and turn on at a HIGH level. When switching, the previous output is first pulled LOW before the next one is turned on, preventing two lights from being on at the same time. The button uses an internal pull-up; pressing it connects it to ground and produces a LOW level. A delay of about 20 milliseconds before checking again eliminates mechanical bounce. The TM1650 drives the display over two wires, and the chip automatically handles segment encoding and dynamic scanning, so the controller board only needs to update the number once per second. The countdown’s starting value is updated at the same time as the light changes to keep the light color and seconds in sync. Serial output makes it easy to check the switching times and current light color.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Traffic light module V (power) | V | Connect to V (5V) (V pin on DIGITAL) |
| Traffic light module R (red light signal) | GPIO26 | The red light turns on when the output is at a HIGH level |
| Traffic light module Y (yellow light signal) | GPIO25 | The yellow light turns on when the output is at a HIGH level |
| Traffic light module G (green light signal) | GPIO17 | The green light turns on when the output is at a HIGH level |
| Traffic light module GND (common ground) | GND | The circuits for all three lights use this pin; it must be connected |
| Button module S (signal) | GPIO33 | Digital input; the program enables the internal pull-up |
| Button module V (power) | POWER area 5V | Connect to 5V (5V) in the POWER area as shown in the wiring diagram |
| Button module G (ground) | GND | Must share a common ground with the controller board |
| 4-digit display module V (power) | V | Connect to V (5V) (V pin on BUS I2C) |
| 4-digit display module G (ground) | GND | Must share a common ground with the controller board |
| 4-digit display module DIO (data) | GPIO21 | Connect to SDA on BUS I2C; the TM1650 extension uses the default I2C interface |
| 4-digit display module CLK (clock) | GPIO22 | Connect to SCL on BUS I2C; the TM1650 extension uses the default I2C interface |

![Wiring diagram](../media/p42_wiring.png)

Connect the button module’s V to 5V in the POWER area, S directly to GPIO33, and G to GND. Tests with the wiring in this lesson confirmed that it is recognized correctly; no voltage divider resistor or level shifter is needed. First, do not connect the three signal lines of the traffic light module to GPIO34, GPIO35, GPIO36, or GPIO39. These pins are input-only and cannot output a HIGH level, so the lights will never turn on.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p42_flowchart.png)

**Flow summary**: On start it configures the RGB LEDs, button and display, then enters forever: (1) '(millis - lastTick) / 20 > 50' detects a full second, then decrements the countdown and switches to the next state below 1 (yellow state lasts 2 s); (2) if digitalRead(33) == 0 (button pressed), it switches state at once and waits 0.3 s at the end of the branch - there is no release check or previous-state comparison, so holding the button repeats the switch roughly every 0.3 s; (3) every round it turns all three off, lights one by state and refreshes the display.

## Example Program

The program blocks are shown below:

![Program blocks](../media/p42_program.png)

## Program Explanation

![Program block section](../media/p42_part01.png)

- First half of startup initialization: Set the serial baud rate to 115200; configure GPIO26, GPIO25, and GPIO17 as outputs (red/yellow/green lights), and GPIO33 as an input with the internal pull-up enabled (button).

![Program block section](../media/p42_part02.png)

- Second half of startup initialization: Clear the TM1650 7-segment display; declare the global variables `state = 0`, `remaining = 5`, and `lastTick = 0`, and print `Smart traffic light ready`.

![Program block section](../media/p42_part03.png)

- Timing check: When `(elapsed milliseconds − lastTick) ÷ 20 > 50` (1 second has elapsed), update `lastTick` to the current millisecond value and decrement `remaining` by 1.

![Program block section](../media/p42_part04.png)

- Switch state: When `remaining < 1`, reset `state = (state + 1) % 3` and `remaining` to 5; if the new state is 2 (yellow light), set `remaining` to 2.

![Program block section](../media/p42_part05.png)

- After the timing branch ends, print the current `remaining` to the serial monitor (to observe the countdown each second).

![Program block section](../media/p42_part06.png)

- Button check: When `digitalRead(33) == 0` (pressed), `state = (state + 1) % 3`, and reset `remaining` to 5. This only checks whether the current level is equal to 0; it does not record the previous state or wait for the button to be released.

![Program block section](../media/p42_part07.png)

- Continue button switching: If `state = 2`, then `remaining = 2`; update `lastTick` to the current millisecond value, print `Button -> next state`, and wait 0.3 seconds at the end of the branch. This delay only provides simple debouncing and does not wait for the button to be released; if the button is still at a LOW level after 0.3 seconds, the next loop iteration will enter this branch again and continue switching.

![Program block section](../media/p42_part08.png)

- First half of output refresh at the end of each loop: First set the outputs for all three lights on GPIO26, GPIO25, and GPIO17 to LOW level to turn them off.

![Program block section](../media/p42_part09.png)

- Second half of output refresh at the end of each loop: Turn on the corresponding light according to `state`—0 turns on the red light on GPIO26, 1 turns on the green light on GPIO17, and otherwise the yellow light on GPIO25; the TM1650 displays `remaining`, then waits 0.02 seconds.

## Observed results

![Experimental results](../media/p42_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

1. After power-on, the red light turns on, the 7-segment display shows `5`, and the value decreases by 1 each second.
2. After 5 seconds, it switches to the green light, and the 7-segment display starts counting down again from `5`.
3. After the green light ends, the yellow light turns on for 2 seconds, and the 7-segment display shows `2` and `1`.
4. After the yellow light ends, it returns to the red light, and the cycle repeats.
5. Whenever GPIO33 reads a LOW level (the button is pressed), it immediately advances to the next light and restarts the countdown; a short press advances one light, while holding the button advances continuously by one light approximately every 0.3 seconds. The serial monitor prints the current remaining seconds once per second, and prints `Button -> next state` each time the button branch is entered.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p42_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: The red, yellow, and green lights do not turn on, the 7-segment display does not show the countdown, or pressing the button does not switch the lights**
Cause: A wiring or power supply problem in one of the branches. If the red light does not turn on, check R→GPIO26; if the yellow light does not turn on, check Y→GPIO25; if the green light does not turn on, check G→GPIO17 (make sure not to confuse the G marking on the green light signal terminal with GND); if neither the lights nor the 7-segment display works, check the common GND and the V→5V connections on each module; if the 7-segment display does not turn on, check DIO→GPIO21 (SDA), CLK→GPIO22 (SCL), V→5V, and G→GND; if the button does not respond, check S→GPIO33, V→5V in the POWER area, and G→GND (the program has enabled the internal pull-up, so the level is LOW when pressed).
Solution: Disconnect the power, check the wiring of each branch as listed above, then power on and observe. Under normal conditions, the serial monitor first prints `Smart traffic light ready`, then prints the current remaining seconds every second; the red, green, and yellow lights turn on in sequence while the 7-segment display counts down in sync. Each button press switches to the next light and prints `Button -> next state`. If the serial monitor is printing these messages but the corresponding light, 7-segment display, or button does not respond, check only that branch's wiring.

**Problem: The serial monitor shows no output at all, but the red and green lights and the 7-segment display still switch according to the countdown**
Cause: If the lights and 7-segment display are working normally, the program is running. The problem is only with the serial monitoring settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault in the modules or signal wires.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: When you hold the button, the lights keep switching continuously instead of switching only once**
Cause: This is the intended behavior of the example program. The main loop only checks `digitalRead(33) == 0`; it does not compare the previous button state or wait for the button to be released. There is only a 0.3-second delay at the end of the button branch, so while the button is held, the light switches again approximately every 0.3 seconds; this is the observed behavior.
Solution: Use a short press to switch one step at a time. If you need “one switch per press,” you must add logic to compare against the previous state or wait for the button to be released (this is not implemented in the example program; the webpage example describes the existing program).

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal wires to the positive power terminal.
