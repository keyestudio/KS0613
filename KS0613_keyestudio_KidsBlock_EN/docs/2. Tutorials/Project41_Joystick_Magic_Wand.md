# Project 41: Joystick Magic Wand

## Overview

Push the controller on a video game console to the left, and the character runs left; tap the screen on a phone, and the character on the screen jumps. In this project, we’ll use a small joystick, a color LED, and a small speaker to make a “joystick magic wand.” Connect these three components, then run the program.

## Required Components
Before you get started, one thing: **do not plug in the Type-C USB cable yet**. Connect all the wires, then check them one by one against the table below. Make sure everything is correct, and only then power on the controller board. When you connect or disconnect jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Female-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×11 | Type-C USB cable ×1 |
| ![Joystick module](../media/KS6050.jpg) | ![6812 RGB module](../media/KS6009.jpg) | ![Passive buzzer module](../media/KS6011.jpg) |
| Joystick module ×1 | 6812 RGB module ×1 | Passive buzzer module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; this project mainly uses the joystick module, 6812 RGB module, and passive buzzer module. For extended operation, we recommend adding an external power supply and connecting it to the controller board.

The main new component used in this project is the joystick module. Keep its technical specifications in mind, as they will be useful when wiring and adjusting the program:

| Parameter | Joystick module  | 6812 RGB module  | Passive buzzer  |
| --- | --- | --- | --- |
| Operating voltage | 3.3V (module V must connect to 3V3, not 5V) | 3.3V–5V | 3.3V–5V |
| Measurement range | Approximately 0–100% travel on both the X and Y axes, corresponding to ADC readings of approximately 0–4095 | 256 brightness levels per channel | Input square-wave frequency approximately 200–5000Hz |
| Resolution/accuracy | The ESP32 ADC is 12-bit, approximately 0.8mV per step; slight jitter occurs near the midpoint, so a dead zone is needed | Single-wire serial transmission, 8-bit grayscale | Frequency is set by the program; error depends on program parameters |
| Interface type | 2 analog outputs (X, Y), 1 digital output (button) | Digital serial (single bus) | Digital square-wave input |
| Pin definitions | G=ground, V=power, X (X axis), Y (Y axis), B (button) | G=ground, V=power, S=data | G=ground, V=power, S=signal |

> The pin labels on joystick modules may vary slightly by manufacturer. Before wiring, check the labels on your actual module: as long as you connect G to GND, V to 3V3, and S to the signal, you’ll be fine. Note that the joystick’s V must connect to 3V3, not 5V.

## How It Works

The joystick turns your hand movements into two sets of voltages. The program interprets the direction, then makes the light and sound respond together.

Moving the joystick moves the potentiometer wipers, changing the voltage divider and causing the voltages at the two analog pins, X and Y, to change.

The program reads the raw analog values from Y (GPIO34) and X (GPIO35) in sequence (0–4095), first dividing them by a number less than 99 and then comparing them against thresholds less than 99 (`÷ 40 > 65` is equivalent to > 2600, `÷ 30 < 50` is equivalent to < 1500): only values greater than 2600 or less than 1500 count as being pushed; values from 1500 to 2600 are treated as centered to prevent accidental triggering due to hand jitter. According to the X→ / Y↓ directions marked on the module, high X means right, low X means left, high Y means down, and low Y means up.

![Joystick module schematic](../media/KS6050.gif)

Each time, the program uses “Fill LEDs” to fill all 4 LEDs with the same color (red 255,0,0; green 0,255,0; blue 0,0,255; yellow 255,255,0). When centered, it fills them with black and stops the buzzer.

![6812 RGB module schematic](../media/KS6009.png)

Each of the four directions has a fixed color and tone, and the sound stops when the joystick returns to center. This project initializes and fills the 6812 module as 4 LEDs, so all 4 change color together for each direction. Direction detection first divides the raw reading by 40 / 30, then compares it with 65 / 50 (equivalent to comparing with 2600 / 1500).

The joystick’s two potentiometers are perpendicular to each other, and the center value varies slightly due to component tolerances. Using upper and lower limits to create a dead zone is more reliable than using a single threshold; each of the four directions corresponds to a fixed color and tone, and returning to center turns off the lights and stops the sound. When centered, all the LEDs are off and the buzzer is silent.
## Wiring Instructions

With the power off, wire the components according to the table below. Check that everything is correct before powering on.

| Component Pin | Controller Board GPIO | Description |
| --- | --- | --- |
| Joystick module G | GND | Share a common ground; the ground pins of all modules must be connected together |
| Joystick module V | 3V3 | When connected to 3V3, the stationary reading is about 2048, within the centering range of 1500–2600; do not connect it to 5V, or the stationary reading will be about 3100 and cause constant false triggering (POWER 3V3 pin) |
| Joystick module S (X axis) | GPIO35 | Input-only analog pin, part of ADC1, with stable readings; consistent with the program `analogRead(35)` |
| Joystick module S (Y axis) | GPIO34 | Same as above, an ADC1 channel; consistent with the program `analogRead(34)` |
| Joystick module B (button) | GPIO36 | ADC1 input pin used for digital reading; no internal pull-up, and testing shows an external pull-up resistor is required |
| 6812 RGB module G | GND | Share a common ground |
| 6812 RGB module V | V | Use V (5V) for power; this matches the signal level and is the safest option (DIGITAL V pin) |
| 6812 RGB module S | GPIO25 | Single-wire data; the number here must exactly match pinLED in the program |
| Passive buzzer G | GND | Share a common ground |
| Passive buzzer V | V | Connect the passive buzzer to 5V power (DIGITAL V pin) |
| Passive buzzer S | GPIO26 | The program uses tone() to output a square wave on this pin |

> Connect joystick V to 3V3 (connecting it to 5V will cause false triggering); connect 6812 and buzzer V to 5V. Do not connect signal pins to 5V.

![Wiring diagram](../media/p41_wiring.png)

The image shows the actual wiring. When wiring, follow the module labels and the wiring table in this article. In the image, the red wire for the joystick module V is connected to the controller board's 3V3 header pin, while V for the 6812 and buzzer is connected to 5V, consistent with the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p41_flowchart.png)

**Flow summary**: On start it sets the buzzer pin and 4 LEDs, then enters forever: every 0.1 s it tests four thresholds in order - Y down / up (GPIO34), X right / left (GPIO35); the first hit turns the whole strip to its color and plays its tone for 200 ms, with a final else branch that turns the LEDs off and stops the tone.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p41_program.png)

## Program Explanation

![Program block sections](../media/p41_part01.png)

- Startup initialization: Set the serial baud rate to 115200, set GPIO26 as an output (buzzer), initialize 4 6812 LEDs on GPIO25, and print `joystick magic wand start`.

![Program block sections](../media/p41_part02.png)

- Check for downward movement: when `analogRead(34) ÷ 40 > 65` (read interface IO34, joystick Y axis), fill the entire LED strip with red and display it; the GPIO26 buzzer sounds at 523 Hz for 200 ms.

![Program block sections](../media/p41_part03.png)

- Otherwise, check for upward movement: when `analogRead(34) ÷ 30 < 50` (IO34, joystick Y axis), fill the LED strip with green and display it; the buzzer sounds NOTE_E5 (659 Hz) for 200 ms.

![Program block sections](../media/p41_part04.png)

- Otherwise, check for rightward movement: when `analogRead(35) ÷ 40 > 65` (IO35, joystick X axis), fill the LED strip with blue and display it; the buzzer sounds NOTE_G5 (784 Hz) for 200 ms.

![Program block sections](../media/p41_part05.png)

- Otherwise, check for leftward movement: when `analogRead(35) ÷ 30 < 50` (IO35, joystick X axis), fill the LED strip with yellow and display it; the buzzer sounds at 1047 Hz for 200 ms.

![Program block sections](../media/p41_part06.png)

- If none of the conditions are met (joystick centered): fill the LED strip with black to turn it off, stop the buzzer, and wait 0.1 seconds at the end of each loop.

## Observed Results

![Experiment results](../media/p41_result.gif)

*Figure: Actual results while the program is running (animated image)*

1. Joystick centered: the LEDs are off and the buzzer is silent;
2. Push **down** (Y-axis reading > 2600): the LEDs turn **red**, and the buzzer plays the low note “do” at 523 Hz;
3. Push **up** (Y-axis reading < 1500): the LEDs turn **green**, and the buzzer plays “mi” at 659 Hz;
4. Push **right** (X-axis reading > 2600): the LEDs turn **blue**, and the buzzer plays “sol” at 784 Hz;
5. Push **left** (X-axis reading < 1500): the LEDs turn **yellow**, and the buzzer plays the high note “do” at 1047 Hz;
6. Release the joystick and let it center: the LEDs turn off and the sound stops.

Each of the four directions has a fixed color and tone, and the sound stops when the joystick returns to center. In this project, the 6812 module is initialized and filled with 4 LEDs, so all 4 LEDs change color together in each direction; direction is determined by first dividing the raw reading by 40 / 30, then comparing it with 65 / 50 (equivalent to comparing it with 2600 / 1500).

## Troubleshooting and Safety Tips


**Problem: No output in the serial monitor, or no response when moving the joystick**
Cause: The baud rate is incorrect, the wrong serial port is selected, the joystick X / Y pins are not connected to the GPIO35 / GPIO34 specified in the program, or G does not share a common ground.
Solution: Set the baud rate to 115200 and select the correct serial port; with the power off, check X→GPIO35, Y→GPIO34, V→3V3, G→GND.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal wires to the positive power terminal.
