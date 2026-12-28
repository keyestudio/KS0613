# Project 36: Knock Sensor

## Overview

The lights in hallways turn on when someone stomps, and some toys make a sound when you tap them. How do they “know” that someone has touched them? In this project, we’ll use a knock sensor to make a small device that “turns on a light when you tap it.” The small light on GPIO2 will turn on for about 0.2 seconds and then turn off automatically, while the computer screen prints `Knock detected!` (the vibration at the moment of a knock may trigger it several times in a row).

## Required Components

Before getting started, one thing: **Do not plug in the Type-C USB cable yet**. Connect all the wires, check each item against the table below, and only power the controller board once you’ve confirmed everything is correct. Plugging or unplugging jumper wires while powered can easily cause the wire ends to touch nearby pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Knock sensor module](../media/KS6021.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Knock sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board. This project mainly uses the knock sensor module and the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). The two modules **are powered separately**: connect the knock sensor’s V pin to 5V in the POWER area, and the white LED module’s V pin to 3V3; the two do not share the same power supply, and no external power supply is needed. Connect the knock module’s S pin directly to GPIO33. Tests with the wiring in this lesson confirmed that it can correctly detect HIGH and LOW levels.

## Get to Know the Components

![ Pinout diagram](../media/KS6021_pinout.png)

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Knock sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Digital |
| Sensing element | Piezoelectric disc / vibration switch |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

## How It Works

![ Schematic](../media/KS6021.png)

A pull-up resistor and an SMD indicator LED are connected to this switch on the module (the actual module used in this lesson has neither a potentiometer nor a comparator chip): when at rest, S is pulled HIGH; when the spring vibrates and makes contact, it briefly pulls S LOW, creating a pulse.

**Key point: Tests of the module used in this lesson confirmed that it is “active LOW”**—when there is no knock, the signal pin S outputs a HIGH level (1); at the moment it is tapped, it is pulled LOW (0), then quickly returns HIGH. So the program needs to detect the falling edge, “from 1 to 0.”

Also, this LOW pulse is very short. If we “read the pin at intervals,” it’s easy to miss it. So this project’s program uses an **external interrupt** instead: set GPIO33 to “trigger on a falling edge,” and as soon as the pin changes from HIGH to LOW, the controller board immediately pauses what it is doing and runs a short interrupt function. The function does only one very brief task—sets the variable `knocked` to 1. After the main loop sees `knocked = 1`, it can then turn on the LED, print a message, and turn it off after 0.2 seconds. This way, the short pulse is not missed, and the interrupt does not run for long.

`set pin mode` block: Set GPIO33 as an input, telling the controller board, "This pin is for listening, not for output."

The lights in hallways turn on when someone stomps, and some toys make a sound when you tap them. How do they “know” that someone has touched them?
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Knock sensor S (signal) | GPIO33 | Digital signal input; the program reads the HIGH/LOW level here |
| Knock sensor V (power) | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| Knock sensor G (ground) | GND | They must share a common ground; otherwise, the level has no reference and readings will fluctuate wildly |
| White LED module S | GPIO2 | The module LED’s signal pin |
| White LED module V | 3V3 | Positive module power; connect to the V column on the ANALOG area io2 row (3V3), not 5V |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p36_wiring.png)

Connect the knock sensor’s signal wire to GPIO33, V to 5V in the POWER area, and G to GND. First unplug the controller board from USB to disconnect the power, then connect the wires, check them, and power it on.

## Example Program

The program block screenshot is shown below:

![Program blocks](../media/p36_program.png)

## Program Explanation

![Program blocks, divided into sections](../media/p36_part01.png)

- Startup initialization: Set GPIO33 as an input (knock signal), GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Knock sensor ready!`.
- **Initialization**: `pinMode(33, INPUT)` sets the signal pin as an input; `attachInterrupt(33, ISR_FALLING_33, FALLING)` configures a falling-edge interrupt on GPIO33—as soon as S changes from HIGH to LOW, it immediately calls `ISR_FALLING_33`.

![Program blocks, divided into sections](../media/p36_part02.png)

- Interrupt event: When GPIO33 detects a falling edge (the instant of a tap), set the variable `knocked` to 1. Only set a flag; do not add a delay in the interrupt.
- **Interrupt function** (`ISR_FALLING_33`): It contains just one line, `knocked = 1;`. Do not perform time-consuming tasks in an interrupt (no delays or printing). It should only “make a note,” so it can return in a few microseconds without missing other pulses that immediately follow or triggering a watchdog reset.

![Program block sections](../media/p36_part03.png)

- Main loop: When `knocked = 1` is detected, clear it to 0, turn on GPIO2, and print `Knock detected!`. Keep it on for 0.2 seconds, then turn it off; wait 0.02 seconds at the end of each cycle.
- **Main loop**: On each loop, check whether `knocked == 1` is true. If it is, first clear `knocked` to 0 (to prevent the same tap from being processed repeatedly), then turn on the LED on GPIO2, print a line `Knock detected!` to the serial monitor, and wait 0.2 seconds before turning it off. Finally, wait 0.02 seconds to let the loop rest briefly.
- **About repeated triggering (the program does not debounce)**: The program uses an interrupt to record each falling edge as `knocked = 1`. When the main loop sees 1, it clears it to 0, turns on the LED for 0.2 seconds, and prints a line. It **does not use a time-window debounce**: mechanical bounce from a single tap can produce multiple falling edges within tens of milliseconds. If another falling edge occurs while the LED is on for 0.2 seconds, `knocked` will be set to 1 again, and when the 0.2 seconds are up, the LED will turn on again and another line will be printed. Depending on how long the bouncing lasts, this may happen several times—the rows of `Knock detected!` in the serial monitor screenshot are produced this way. To make “one tap light the LED only once,” add a lockout window of about 50–200 ms in the interrupt or main loop. This lesson’s example program does not include this step.

## Observed results

**1. At power-on**: The white LED module connected to GPIO2 flashes once (this is a normal remnant of uploading the program), then turns off; a line `Knock sensor ready!` first appears in the serial monitor.

**2. Gently tap the module with your finger** (tap the module itself or the tabletop 2–3 cm beside it): The LED on the white LED module lights for about 0.2 seconds, then turns off automatically, while the serial monitor prints `Knock detected!`. Because the program does not debounce, repeated bouncing during a tap may cause this process to repeat several times in a row. Seeing multiple lines of `Knock detected!` (as in the serial monitor screenshot) is normal.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p36_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: No `Knock detected!` appears in the serial monitor when tapping, and the small LED does not flash**
Cause: This lesson is triggered by a falling-edge interrupt on GPIO33. When still, S should be at HIGH level and change to LOW level at the instant of a tap. The interrupt will not trigger if S is not connected to GPIO33, V is not connected to 5V in the POWER area, G does not share a common ground, or S on the module does not change between HIGH and LOW when tapped.
Solution: With the power off, check the tap sensor connections: S→GPIO33, V→5V in the POWER area, and G→GND; check the white LED module connections: S→GPIO2, V→3V3, and G→GND. Make sure the jumper wires are firmly inserted. Tap the transparent spring component on the left side of the module, or gently tap the tabletop beside it, to ensure the module receives enough vibration. The program already uses a falling-edge interrupt, `attachInterrupt(33, ISR_FALLING_33, FALLING)`, so no changes are needed.

**Problem: A single tap makes the light turn on and off several times, multiple lines of `Knock detected!` are printed continuously in the serial monitor, or it occasionally prints by itself when untouched**
Cause: The first behavior is not a fault—the program does not debounce, and mechanical bouncing at the instant of a tap produces multiple falling edges. The interrupt sets `knocked` to 1 each time, and the main loop processes it again every 0.2 seconds, so the light repeatedly turns on and off and lines are printed continuously (the rows of `Knock detected!` in the serial monitor screenshot show this normal behavior). The second behavior occurs because the module is very sensitive to vibration: tapping the desk, moving the module, or jostling the jumper wires can trigger it. Poor contact on the S wire may also cause the signal level to fluctuate.
Solution: Repeated flashing does not require repairing the module or wiring. If you want “one tap to light the LED only once,” add a lockout window of about 50–200 ms in the interrupt or main loop; this lesson’s example program does not implement this step. To prevent accidental triggering, steady and secure the module and wires to avoid vibrations transmitted through the tabletop. With the power off, check that the jumper wires are firmly inserted.

Safety tip: Always disconnect power before wiring or changing connections. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.

