# Project 26: Line-Tracking Sensor

## Overview

In this project, we’ll use a line-tracking sensor to build a small device that can distinguish a black line from a white background. Connect it to the ESP32 PLUS controller board, wire it up, and run the program. Then you can move the sensor’s probe back and forth over a desktop. Open the window on your computer and you’ll see it alternate between displaying “white background” and “black line,” while the reading switches between HIGH and LOW.

## Required Components

Before we get started, one reminder: **Do not plug in the Type-C USB cable yet**. Connect all the wires, check them one by one against the wiring table, and only power on the controller board after confirming everything is correct. Don’t skip this step—we want to avoid connecting wires while the power is on when doing experiments.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Line-tracking sensor](../media/KS6024.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Line-tracking sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the line-tracking sensor, along with the White LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). Connect the line-tracking sensor’s S pin to GPIO35, V pin to 5V in the POWER section, and G pin to GND; connect the White LED module’s V pin to 3V3 and G pin to GND.

## Get to Know the Components

![Line-tracking sensor pin diagram](../media/KS6024_pinout.png)

The line-tracking sensor is a small blue board. The most noticeable components on the front are two small black components: one is transparent (the infrared emitter), and the other is black (the infrared receiver). They are positioned side by side and face downward. There is a small blue potentiometer nearby, which you can turn with a Phillips screwdriver or your fingernail. It adjusts the threshold for deciding “how dark counts as black.” Three pins extend from one side of the board, labeled S, V, and G. - Point the probe down toward the floor or paper. For best results, position it so the line connecting the two lights is perpendicular to the black line; don’t scan at an angle.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Line-tracking sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA |
| Maximum power | 0.5 W |
| Control signal | Digital |
| Detection height | 0 – 3 cm |
| Output logic | Black line outputs HIGH level; white background outputs LOW level |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

We recommend fixing the sensor at a height of 1–2 cm above the surface; if it is too high, it may give false readings. Test the black/white threshold at the actual location.

Source of specifications: Cross-checked against the English documentation for the official keyestudio module (Parameters / Specifications table) and BOM production materials.

## How It Works

![Line-tracking sensor schematic](../media/KS6024.gif)

The diagram above illustrates how this module works: the emitter shines a beam of infrared light downward. A white sheet reflects a large amount of the light back, while a black line absorbs it, reflecting almost none.

The more light the receiver gets, the more strongly it conducts, and the lower the voltage at the module’s internal detection point becomes. The comparator on the module compares this voltage with the threshold set by the blue potentiometer and produces only two possible results:

- **Strong reflection (white background)**: The receiver conducts strongly, the detection-point voltage is below the threshold, and the comparator outputs a **LOW level**; the S pin is LOW.
- **Weak reflection (black line)**: The receiver conducts very little, the detection-point voltage is above the threshold, and the comparator outputs a **HIGH level**; the S pin is HIGH.

**The module outputs a digital signal (only HIGH and LOW levels), not a continuously varying analog signal.** The SB3 example in this lesson uses the `read analog pin` block to read GPIO35. This simply lets the ESP32 ADC sample this digital level, producing one of two raw codes: close to 0 for a LOW level and close to 4095 for a HIGH level. It does not measure continuously varying reflected-light intensity. The program loops every 0.2 seconds, compares the reading `× 0.1` with 50 (equivalent to raw > 500), and thereby determines whether S is HIGH or LOW. If you switch to the `read digital pin` block to read it directly as a digital input, the function is equivalent (similar official modules are usually also used as digital inputs), but the SB3 example on this page is fixed to analog reading.

## Wiring Instructions

With the power off, connect the 6 wires according to the table below, then check each wire before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO35 | Digital signal output (HIGH/LOW level, blue wire); the SB3 example uses “Read analog pin” to sample this level and obtain one of two ADC raw codes |
| V (power) | 5V in the POWER section | Connect to 5V in the POWER section (5V) as shown in the wiring diagram |
| G (ground) | GND | Must share a common ground with the controller board, or the signal will have no reference |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Module power positive; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

Do not connect V to a GPIO. Make sure S is connected to the hole labeled GPIO35, not a neighboring one. Do not press the probe directly with your hand; static electricity and nail polish or dirt can affect light transmission.

![Line-tracking sensor wiring diagram](../media/p26_wiring.png)

The image shows the physical wiring arrangement. When wiring, follow the labels on the module and the wiring table in this document.

## Example Program

The program block screenshot is shown below:

![Line-tracking sensor example program](../media/p26_program.png)

## Program Explanation

![Program blocks by section](../media/p26_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Line tracking sensor ready!`.

![Program blocks by section](../media/p26_part02.png)

- The main loop reads GPIO35: The example program uses the raw code obtained from `read analog pin`. In practice, this is one of two values sampled by the ADC from the digital HIGH/LOW level on pin S (near 0 for LOW and near 4095 for HIGH), and prints `Sensor = value`.

![Program blocks by section](../media/p26_part03.png)

- Check whether the reading multiplied by 0.1 is greater than 50 (equivalent to raw > 500; the HIGH-level ADC raw code is near 4095, and the LOW-level code is near 0; black line detected): Set GPIO2 to HIGH and print ` -> black line`; otherwise, set it to LOW and print ` -> white bottom`. Wait 0.2 seconds each cycle. This comparison simply uses a threshold to distinguish between the two digital HIGH and LOW levels; it is not a continuous brightness measurement, and raw is not a calibrated voltage.

## Observed Results

After the upload succeeds, open the KidsBlock serial monitor. You will first see `Line tracking sensor ready!`, followed by readings scrolling line by line, for example `Sensor = 54 -> white bottom` (54 is the raw code for the LOW-level value sampled by the ADC, not a reflectance percentage or voltage):

1. **Hold the sensor about 1 cm above a sheet of white paper**: The reading stabilizes at a lower value near 0, and the end of the line shows `-> white bottom`. The white LED module on GPIO2 turns off.
2. **Move it slowly sideways across the drawn black line**: When it reaches the black line, the reading `× 0.1` jumps above 50 (equivalent to raw > 500; the measured HIGH-level value in the screenshot is `Sensor = 4095 -> black line`), and the end of the line changes to `-> black line`. The small light **turns on**; when it leaves the black line, it returns to the LOW-level value and the small light turns off.
3. Normally, the reading switches only between the HIGH and LOW levels (LOW level: about 0–60; HIGH level: around 4095). A transitional value may appear only at the instant of switching at the black-and-white boundary or when the potentiometer is at its threshold. If the direction is reversed, change `>` in the program to `<`. To teach using the digital signal directly, you can change the read block to `read digital pin` (this requires modifying the program and is not the example shown on this page).

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p26_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting


**Problem: The serial monitor prints `Sensor = `, but the reading stays near 0 (or stays at 4095) and does not switch between the white paper and black line**
Cause: S is not connected to GPIO35, V is not connected to 5V, G does not share a common ground, the potentiometer threshold is set too far off, or the probe is too far from the paper.
Solution: Disconnect the power and check S→GPIO35, V→5V in the POWER area, and G→GND. Position the probe about 1 cm from the paper and slowly turn the blue potentiometer until the reading switches stably between the white background and black line. If the reading direction is reversed, change `>` in the program to `<`.

**Problem: The serial monitor shows no output at all**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port. Whether the small light turns on and off with the black line can be used to determine whether the program is running.
