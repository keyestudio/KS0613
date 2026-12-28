# Project 31: Human Infrared Sensor

## Overview

In this project, we’ll connect a human infrared sensor like this to the ESP32 PLUS controller board to make a small device that lights up when someone passes by. Once it has finished warming up, simply wave your hand in front of the sensor. A “Person detected” message will immediately appear on the computer screen, and the small light on GPIO2 will turn on at the same time. After you move your hand away, the module takes about 2–3 seconds to return to its normal state, and the light turns off.

## Required components

Before you begin, one reminder: **do not plug in the Type-C USB cable yet**. Connect all the wires and check each one against the table below. Once you have confirmed that everything is correct, power on the controller board. The human infrared sensor has a “warm-up period” when first powered on, so wait for it to stabilize before testing to ensure accurate results.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Human infrared sensor](../media/KS6018.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Human infrared sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the human infrared sensor. The module is powered directly from the 5V pin on the controller board’s POWER header, so no external power supply is needed. We also use the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2).

> Note: The silkscreen pin order may vary slightly between module batches. Before connecting the wires, check whether the module is marked V, G, S or S, V, G, and use the actual module you have as your reference.

## Get to know the components

The human infrared sensor module used in this project (KS6018) is, simply put, an **electronic switch that can detect people moving**. It is not a camera and cannot capture any images; it can only determine whether there is a moving heat source in its field of view.

There are a few things on it worth taking a look at first:

- **The white square lens cover**: This is called a Fresnel lens. It divides the area in front of it into many small zones. When a person walks by, their movement switches between the zones, allowing the sensor to generate a “change” signal.
- **Model and batch notes**: The actual unit used in this lesson has no potentiometer or jumper cap, and its sensitivity and delay are fixed and cannot be adjusted. If you have a large green board with potentiometers (HC-SR501 type), the parameters are different; refer to the documentation for your actual unit.
- **A three-pin header**: The pins are marked S, V, and G. S is the signal output pin, V connects to the positive power supply, and G connects to ground.

![ Pin diagram](../media/KS6018_pinout.png)

### Technical specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3 – 5 V (onboard voltage regulator) |
| Control signal | Digital; outputs a HIGH level when human movement is detected |
| Trigger mode | This lesson’s batch has no jumper cap; the trigger mode is fixed, and L/H cannot be selected |
| Maximum detection distance | 7 m |
| Sensing angle | < 100° |
| Delay time | About 2.3 – 3 s (not adjustable) |
## How it works

The human eye cannot see infrared radiation at this wavelength, but the pyroelectric crystal inside the human infrared sensor is very sensitive to it.

![ Schematic](../media/KS6018.gif)

Dual-element pyroelectric detector: It has two sensing elements inside, connected as a differential pair. When both sensing elements experience the same temperature change at the same time, their signals cancel each other out and the output is zero. Only a change caused by a person moving, where the two elements experience the change at different times, produces a voltage difference. This is the secret behind its ability to resist interference from sunlight and gradual changes in room temperature.

BISS0001 processing chip: It amplifies the weak millivolt-level signal from the detector by several thousand times, then compares it with a set threshold. Once the signal exceeds the threshold, it outputs a HIGH level from the S pin.

The delay time is about 2.3–3 seconds (official specification; this is the hold time for the HIGH-level output; **it is not adjustable from 0.3–18 s like on HC-SR501-type modules**). After a person leaves, the S pin does not immediately return to a LOW level; it stays high for about 2–3 seconds. This KS6018 model used in this lesson has no delay potentiometer, so the delay cannot be adjusted. This design prevents the signal from flickering due to brief obstructions while a person is walking. In this lesson, observe that it returns to normal about 2–3 seconds after the person walks away; actual results may vary by module.

Warm-up: The program waits 30 seconds before starting detection to avoid the unstable output immediately after power-on.

Reading data: Use the `read digital pin` block to read the level on the S pin. It returns `HIGH` (activity detected) or `LOW` (no activity).
## Wiring instructions

With the power off, connect the wires according to the table below. Check each wire to make sure it is connected correctly before powering on.

| Human infrared sensor pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO33 | Digital input; reads a HIGH/LOW level. GPIO33 is also specified in the code |
| V (positive power) | POWER area 5V | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| G (ground) | GND | Must share a common ground; otherwise, the signal has no reference and readings will be erratic |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Module positive power; connect to the V column in the io2 row of the ANALOG area (3.3V) (ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p31_wiring.png)

The output level on the module’s S pin depends on its supply voltage. ESP32 GPIO uses 3.3V logic. Before connecting it to a GPIO, measure it to ensure it does not exceed 3.3V; add a voltage divider if necessary. Once you have finished wiring, say this to yourself: signal to GPIO33, power to 5V, ground to GND.

## Example program

The program blocks are shown below:

![Program block diagram](../media/p31_program.png)

## Program explanation

![Program block breakdown](../media/p31_part01.png)

- Startup initialization: Set GPIO33 as an input (PIR signal) and GPIO2 as an output (LED), set the serial baud rate to 115200, print `PIR warming up 30s...`, wait 30 seconds for warm-up, then print `Warm-up done. Start monitoring.`.

![Program block breakdown](../media/p31_part02.png)

- Main loop: When GPIO33 is 1 (human movement detected), GPIO2 outputs a HIGH level and prints `>>> Motion detected!`; otherwise, it outputs a LOW level and prints `No motion`. Wait 0.1 seconds each cycle.

## Observed results

![Experimental results](../media/p31_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the program, open the KidsBlock serial monitor and set the baud rate in the lower-right corner to **115200**.

1. **First, you will see `PIR warming up 30s...`**, followed by about 30 seconds with no new serial output—this is the module warming up. False detections may occur during this time; this is normal, so do not test yet.
2. **After warm-up is complete**, the serial monitor prints `Warm-up done. Start monitoring.`, then displays one line of `No motion` every 0.1 seconds, while the white LED module connected to GPIO2 remains off.
3. **Wave your hand about 20–30 cm in front of the sensor**: The white LED module connected to GPIO2 lights up, and the serial output changes to `>>> Motion detected!`.
4. **Stop moving your hand**: The module's output remains active for about 2–3 seconds (official specifications), then returns to `No motion`, and the white LED module turns off.
5. Wave your hand repeatedly, and this set of text will appear repeatedly on the screen while the small light turns on and off accordingly. The serial output and the white LED module turning on and off are synchronized.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p31_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The serial monitor shows no output, or keeps displaying `No motion`**
Cause: The baud rate is incorrect, the wrong serial port is selected, the module's S pin is not connected to the GPIO33 specified in the program, or warm-up is not complete.
Solution: Set the baud rate to 115200 and select the correct serial port; disconnect the power, check S→GPIO33, V→5V, and G→GND, and wait for the 30-second warm-up to finish before testing.

Safety tip: Always disconnect the power before wiring or changing wiring; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
