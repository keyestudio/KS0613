# Project 02: RGB Module

## Overview

In this project, we’ll connect the RGB module to the ESP32 PLUS controller board and have it automatically change colors in sequence. Connect the module’s wires and run a program, and the small light will take turns glowing red, green, and blue, staying on each color for one second. The serial monitor will also display the current R, G, and B values at the same time.

## Required Components

First, disconnect power from the controller board, plug in all the wires, and check them against the wiring table. Then power the controller board with a Type-C USB cable. The table below lists only the hardware and wires included in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![RGB module](../media/KS6074.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×4 | Type-C USB cable ×1 | RGB module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; the main component used in this project is the RGB module. For extended operation, we recommend adding an external power supply, connected to the controller board.

> Use the silkscreen on your actual module as the reference: if it is marked R / G / B / GND, connect it according to the table below; if it is marked VCC instead of GND, you have a common-anode version. Stop and verify before connecting the wires.

## Get to know the components

We’ve already used the ESP32 PLUS controller board, jumper wires, and Type-C USB cable, so we won’t introduce them again. The only new component in this project is the **RGB module**.

![Pinout diagram](../media/KS6074_pinout.png)

The image above shows the pin layout of this module: there are four pins on one end, marked R, G, B, and GND (some batches are marked “-”). Turn it over and hold it up to the light, and you can see a small transparent square housing. Inside are three tiny light-emitting chips—one red, one green, and one blue—that share a ground wire in the middle. There are also three surface-mount resistors on the bottom of the module, which are current-limiting resistors for each color channel. This means you can connect R, G, and B directly to the pins on the controller board; unlike with individual LEDs, you don’t need to calculate or wire in resistors yourself.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Common-cathode RGB module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signals | 3 PWM channels (R / G / B) |
| Color mixing method | Three primary colors mixed by PWM; 0–255 per channel |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The three signal lines must be connected to pins that support PWM.

Source of specifications: Checked against the Parameters / Specifications table in keyestudio’s official English module documentation and the BOM production documentation.

## How It Works

![Schematic](../media/KS6074.png)

The negative terminals (cathodes) of the red, green, and blue light-emitting chips are all connected together and connected to the module’s GND pin; their positive terminals (anodes) are routed to the R, G, and B pins, respectively.

The direct result of the common-cathode structure is that setting a pin to a HIGH level turns on the corresponding color, while setting it to a LOW level turns it off.

In a common-anode structure (where the positive terminals of the three chips are connected together and connected to VCC), the LEDs turn on when set to a LOW level—the logic is exactly the opposite.

The “color changing” we want to achieve is essentially controlling how brightly each of the three chips lights up.

The ESP32 generates PWM using its internal LEDC hardware module, which provides multiple independent channels. Each channel can be freely assigned to a GPIO that supports PWM output; in this project, R/G/B use CH0/CH1/CH2, respectively.

The conversion is: duty cycle percentage = value ÷ 255 × 100%; average voltage at the pin = 3.3V × value ÷ 255.

Combining three PWM signals with different duty cycles mixes colors: red and green at full brightness produce yellow, all three at full brightness produce white, and all three at 0 turn off the light. The LEDC hardware toggles the pins automatically, so the program only changes the duty cycle and doesn’t need to delay manually; gradually changing each channel produces a smooth transition. The V pin on a common-cathode module only supplies power to the LEDs; the signal levels must still be compatible with the controller board. 0 means off and 255 means full brightness; intermediate values adjust brightness proportionally. Color mixing relies on the human eye’s perception of the combined primary colors; it does not create a new wavelength.
## Wiring Instructions

The overall idea is simple: connect the R, G, and B wires to three pins on the controller board that can output PWM, and connect GND to the controller board’s ground. **Disconnect power before wiring**, and check everything once more before plugging in the USB cable.

| Module pin | Controller board GPIO | Description |
| --- | --- | --- |
| R | GPIO17 | Red channel; write 0~255 in the program to control brightness |
| G | GPIO25 | Green channel; write 0~255 in the program to control brightness |
| B | GPIO26 | Blue channel; write 0~255 in the program to control brightness |
| GND (or “-”) | GND | Common ground; must be connected, or none of the three channels will light up |

Why choose GPIO17, GPIO25, and GPIO26? All three are general-purpose output pins that can be freely assigned to LEDC channels. They do not involve boot configuration and will not affect program downloads. They are neither analog-input-only pins nor pins used by the onboard Flash, making them convenient choices for PWM output.

Wiring notes: GND must be connected to GND on the controller board; do not connect the R, G, or B signal wires to the 5V or 3.3V power pins; both ends of the jumper wires are female connectors; check your wiring once after connecting it.

![Wiring diagram](../media/p02_wiring.png)

The image shows the actual wiring. When connecting the wires, follow the module’s silkscreen labels and the wiring table in this tutorial. Check the pins aligned vertically: RGB module GND (purple wire) goes to the G row in the DIGITAL area, and R, G, B (three blue wires) go in order to io17, io25, io26 in the S row, corresponding one-to-one with the wiring table and CH0/CH1/CH2 in the program. The silkscreen labels are printed between the two rows, so take care not to shift by one position.

## Example program

The program blocks screenshot is shown below:

![Program blocks image](../media/p02_program.png)

## Program explanation

![Program blocks section](../media/p02_part01.png)

- Startup initialization: Open serial port 0 at a baud rate of 115200.

![Program blocks section](../media/p02_part02.png)

- Red light phase: GPIO17 (CH0) = 255, GPIO25 (CH1) = 0, GPIO26 (CH2) = 0; print `RED R=255 G=0 B=0` and wait for 1 second.

![Program blocks section](../media/p02_part03.png)

- Green light phase: Set the three channels to 0/255/0, print `GREEN R=0 G=255 B=0`, and wait for 1 second.

![Program blocks section](../media/p02_part04.png)

- Blue light phase: Set the three channels to 0/0/255, print `BLUE R=0 G=0 B=255`, and wait for 1 second before returning to red.

- When all three channels are 0, the light is off. Mixing the R, G, and B values from 0 to 255 in different proportions produces other colors.

## Observed results

![Experimental results](../media/p02_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

After uploading the code, the module lights up red, green, and blue in sequence, staying on each color for 1 second before repeating the cycle. The serial monitor prints `RED R=255 G=0 B=0`, `GREEN R=0 G=255 B=0`, and `BLUE R=0 G=0 B=255` in sync, one line each time the color changes.

If red, green, and blue all light up with pure colors, the three PWM channels and the color-mixing logic are working properly. If a color does not light up, first check its corresponding signal wire. If a color is shifted (for example, orange instead of red), the other two channels still have some brightness; check whether their values in the program are 0.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p02_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The serial monitor has no output at all, but the RGB module still cycles through red, green, and blue**
Cause: The module cycling means the program is running. The problem is only with serial monitoring (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault with the R/G/B signal wires.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: A color does not light up, the color order is wrong, or red appears orange**
Cause: The R / G / B signal wires are not connected as R→GPIO17, G→GPIO25, B→GPIO26, or GND does not share a common ground. A single color not lighting up is usually caused by its signal wire being disconnected or connected to the wrong pin; an incorrect color order means the connections are reversed; a color shift during mixing means the other two channels that should be off still have some brightness.
Solution: Disconnect the power, then check each wire: R→GPIO17, G→GPIO25, B→GPIO26, and GND→GND. Also confirm that the values of the other two channels in the program are 0. Under normal operation, the serial monitor prints `RED R=255 G=0 B=0`, `GREEN R=0 G=255 B=0`, and `BLUE R=0 G=0 B=255` in sync: if the color names in the serial monitor change but the light color is wrong, check the signal wires; if the light color is normal but there is no serial output, check only the serial settings as described in the previous item.

Safety tip: Always disconnect the power before wiring or changing connections. A common-cathode RGB module has a GND pin but no V pin. GND must be connected to the controller board’s GND; do not connect the R / G / B signal wires to the 5V or 3.3V power pins.
