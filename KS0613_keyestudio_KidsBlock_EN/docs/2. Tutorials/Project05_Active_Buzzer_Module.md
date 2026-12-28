# Project 05: Active Buzzer Module

## Overview

When the microwave at home is done, it goes “ding”; when you press the doorbell, it goes “ding-dong.” Behind these little sounds is a small component called a buzzer. In this project, we connect an active buzzer module to the ESP32 PLUS controller board and make it beep rhythmically like a doorbell. Connect the wires and run the program, and you’ll hear the buzzer beep three times, pause for 2 seconds, and repeat continuously; the serial monitor will also print `Beep 1`, `Beep 2`, `Beep 3`, and `Pause 2s` in sequence.

## Required Components

First, disconnect power from the controller board. Connect all the wires, check them against the wiring table, and only then power the controller board with a Type-C USB cable. The table below lists only the hardware and wires included in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![active buzzer module](../media/KS6010.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×3 | Type-C USB cable ×1 | Active buzzer module ×1 |

**Component Notes**: The controller board is an ESP32 PLUS controller board; this project mainly uses the active buzzer module. The module is powered directly from V (5V) in the controller board's DIGITAL header area, so no external power supply is needed.

## Get to Know the Components

There’s just one new component in this project: the active buzzer module. We’ve already tried out LEDs, RGB LEDs, and 6812 LEDs in earlier lessons, and are familiar with the development board and jumper wires, so we won’t go over them again here.

![Active buzzer module pinout diagram](../media/KS6010_pinout.png)

First, look at the front of the module: it has a small black cylinder with a tiny hole at the top. The sound comes out of that hole.- S: Signal. The controller board uses this pin to tell the buzzer whether to “beep” or “stay silent.”- V: The module’s positive power supply pin. Connect it to the V (5V) header on the controller board.- G: Ground. Connect it to GND on the controller board. Be sure not to mix up these three letters. Many students find that the buzzer doesn’t work the first time because they swapped S and G.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Active buzzer module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital (HIGH level activates the buzzer) |
| Output tone | Fixed frequency; pitch cannot be changed |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The active buzzer has a built-in oscillator and sounds as soon as it is powered; use a passive buzzer if you want to play melodies.

Source of specifications: Checked against keyestudio's official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![Schematic](../media/p05_schematic.gif)

The diagram above shows how the module works internally: the signal first passes through a driver transistor, which then drives the buzzer to produce sound, so the controller board does not need to handle the buzzer's current directly.

A GPIO pin on the ESP32 can safely output only a current on the order of a few tens of milliamps, while the buzzer needs more current than that when it operates.

That’s why a transistor is soldered onto the module as a “small switch and small amplifier”: the GPIO only needs to supply a tiny amount of current to “turn on” the transistor, while the actual higher current flows from the V (5V) power supply through the transistor to the buzzer.

GPIO outputs HIGH level (3.3V) → transistor conducts → buzzer sounds

GPIO outputs LOW level (0V) → transistor stops conducting → buzzer stops

The entire cycle takes about 3.8 seconds: three beeps and the intervals between them take a total of 1.8 seconds, followed by 2 seconds of silence. The sound should be crisp and steady, not intermittent or continuously sustained.

The active buzzer has a built-in oscillator circuit and produces a fixed-frequency sound when supplied with the appropriate voltage. You can only control whether it sounds or not; you cannot play melodies by changing its frequency. Use a passive buzzer to play melodies. The onboard transistor handles current amplification, and the GPIO supplies only a small current; the buzzer current is supplied through the V pin. Reversing the V and G connections will damage the component. The operating current is supplied through the V pin and does not pass through the GPIO.
## Wiring Instructions

The basic steps are simple: disconnect power → use three female-to-female jumper wires to connect the module’s S, V, and G pins to GPIO25, V (5V), and GND in the controller board’s DIGITAL header area, respectively → check the connections → then connect the USB cable to power the board. **Always disconnect power before wiring**; plugging and unplugging while powered can cause a momentary short circuit between the S and V wires.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The buzzer sounds when the program outputs a HIGH level and stops when it outputs a LOW level |
| V (positive power) | V (DIGITAL header area, 5V) | Use V (5V) for power; do not connect to 3V3 |
| G (ground) | GND | Must share a common ground with the controller board, otherwise the circuit will not work |

GPIO25 is selected because it is a standard digital pin that can output HIGH and LOW levels and is not a boot configuration pin; GPIO34~GPIO39 are input-only and cannot output, so the buzzer will not sound even if the program is written correctly when S is connected to one of those pins. Although the module supports 3.3–5V, in this lesson **connect V in only one place**: connect it to **V (5V)** in the DIGITAL header area. Do not connect it to 3V3 or connect 5V to a GPIO.

⚠️ Before powering on, check the table again: **connect S to GPIO25, V to V (5V) in the DIGITAL header area, and G to GND** (do not connect to the board’s 3V3 header). Do not leave any of the three wires disconnected. Once everything is confirmed, connect the Type-C USB cable.

![Wiring diagram](../media/p05_wiring.png)

The image shows the actual wiring arrangement. When connecting the wires, follow the labels printed on the module and the wiring table in this document.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p05_program.png)

## Program Explanation

![Program blocks by section](../media/p05_part01.png)

- Startup initialization: Open the serial monitor at 115200 baud and set the buzzer signal pin GPIO25 as an output.

![Program blocks, section ](../media/p05_part02.png)

- At the start of each loop, first reset the counter `beepCount` to 0.

![Program blocks, section ](../media/p05_part03.png)

- Repeat 3 times: Add 1 to `beepCount`, set GPIO25 to HIGH to sound the buzzer, and print `Beep 1/2/3`. After sounding for 0.3 seconds, set the pin LOW, then wait another 0.3 seconds.

![Program blocks, section ](../media/p05_part04.png)

- After the three beeps, print `Pause 2s`, wait silently for 2 seconds, then start the next loop.

- One cycle (3 beeps plus 2 seconds of silence) takes about 3.8 seconds.

## Observed results

After uploading the program, you should hear the buzzer beep three times in short bursts: “beep—beep—beep—”. Each beep lasts about 0.3 seconds, with a 0.3-second pause between beeps, creating a steady rhythm. After the three beeps, it will remain silent for about 2 seconds, then beep three times again, repeating this cycle.

The entire cycle takes about 3.8 seconds: the three beeps and intervals total 1.8 seconds, followed by 2 seconds of silence. The sound should be clear and steady, not intermittent or continuous.

If the buzzer sounds continuously or does not sound at all, don't worry. Check the troubleshooting items in the next section one by one.

Open the KidsBlock serial monitor. It will print in a repeating sequence of `Beep 1` → `Beep 2` → `Beep 3` → `Pause 2s`, synchronized with the buzzer's beeps.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p05_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: Nothing appears in the serial monitor, but the buzzer continues the “beep—beep—beep—2 seconds of silence” cycle**
Cause: If the buzzer is beeping in rhythm, the program is running. The problem is only with the serial monitor settings (incorrect baud rate or port selected, or a USB cable that cannot transmit data), not with the buzzer signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, use a USB cable that can transmit data.

**Problem: The buzzer does not sound at all, or sounds continuously**
Cause: If it does not sound, check whether S is connected to GPIO25, V to the DIGITAL header's 5V, and G shares a common ground with the controller board. If it sounds continuously, check whether S is connected to a HIGH level at 5V/3V3, whether V/G are reversed, or whether a passive buzzer requiring square-wave drive was used by mistake.
Solution: Disconnect the power and check the connections: S→GPIO25, V→DIGITAL header V (5V), G→GND. Under normal operation, the serial monitor repeatedly prints `Beep 1` → `Beep 2` → `Beep 3` → `Pause 2s`, while the buzzer sounds three short beeps (about 0.3 seconds each), then remains silent for about 2 seconds. If the serial monitor is printing but the buzzer is silent, check the buzzer power and S wire. If the buzzer works normally but nothing appears in the serial monitor, check only the serial monitor settings.

Safety tip: Always disconnect the power before wiring or changing connections. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
