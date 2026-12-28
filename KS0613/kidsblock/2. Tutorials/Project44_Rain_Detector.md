# Project 44: Rain Detector

## Overview

This project builds a rain detector: place the steam sensor on a windowsill or outdoors. When raindrops fall on its sensing surface, the reading increases. Once it exceeds the threshold, the active buzzer sounds “beep—beep—,” while the serial monitor prints the reading at the same time; when the sensing surface is dry, the buzzer stays quiet. It uses just one steam sensor to detect rain and one buzzer to provide an alert. The program is short and suitable as a comprehensive exercise.

## Required components

Before you begin, one reminder: **Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected, check them against the table one by one, and make sure nothing is connected incorrectly. Only then power on the controller board.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![female-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![steam sensor module](../media/KS6048.jpg) | ![active buzzer module](../media/KS6010.jpg) |
| :---: | :---: |
| Steam sensor module ×1 | Active buzzer module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project uses only two external modules: a steam sensor module and an active buzzer module. Both modules draw power from the power pins on the controller board; no external power supply is needed.

Both external modules have three pins, labeled **S / V / G** on the hardware (some batches have them in the order G / V / S; follow the printed labels): S is the signal wire, V is power, and G is ground. When connecting them, do not rely on pin position alone; be sure to check the printed letters.

Key specifications (refer to the labels on your modules):

| Parameter | Steam sensor (KS6048) | Active buzzer (KS6010) |
| --- | --- | --- |
| Operating voltage | DC 3.3–5V (no heating wire; no preheating required) | 3.3V–5V |
| Operating current | < 20 mA (maximum approximately 1.5 mA at 5V) | — |
| Measured quantity | Amount of moisture and rainwater condensation on the sensing surface | No measurement required; only produces sound |
| Output interface | Analog output (voltage on pin S increases as the sensing surface gets wetter) | Digital input; triggered by HIGH level |
| Pin definitions | S=signal, V=power, G=ground | S=signal, V=power, G=ground |
| Operating temperature | −10 ℃–+70 ℃ | — |

## How it works

When water reaches the steam sensor’s sensing surface, its analog output voltage changes. The more moisture there is, the higher the reading. The program reads GPIO34 and determines that it is “raining” when the reading `÷ 100 > 35` (that is, when the raw reading reaches 3600), prompting the buzzer to sound; when the sensing surface dries and the reading drops, the buzzer becomes quiet.

![Steam sensor principle](../media/KS6048.png)

The active buzzer has a built-in oscillator circuit and sounds when given a HIGH level. The program creates a “beep—beep—” rhythm by sounding it for 300 milliseconds and then stopping it for 200 milliseconds.

> About division: The block generates the C++ expression `analogRead(34) / 100`. Both sides are integers, so it uses **integer division**, truncating toward zero (not rounding to the nearest integer and not using floating-point division). Therefore, `3500 ÷ 100 = 35` does not satisfy `> 35`, while `3600 ÷ 100 = 36` triggers; the condition is equivalent to raw reading `≥ 3600`. A reading of 3599 will not trigger, while 3600 or higher will.
>
> Also, the program first calls `analogRead(34)` once to print the reading, and then calls it again in the `if` condition. These are **two independent readings**. Near the threshold, it is possible to see “printed 3598 but the buzzer sounded” or “printed 3601 but the buzzer did not sound”; this is normal.

The sensing surface consists of two interleaved electrodes. When a film of water condenses on it, conductivity increases and the analog voltage changes accordingly. It is more reliable to first measure the dry baseline and then set the threshold. The active buzzer has a built-in oscillator circuit and only needs to be switched by changing its level; sounding for 300 milliseconds and stopping for 200 milliseconds creates an intermittent alert and avoids an annoying continuous tone. Keep the sensing surface clean to prevent dust from forming a false water film.
## Wiring instructions

With the power off, connect the wires according to the table below: connect the steam sensor S to GPIO34, the active buzzer S to GPIO25, and both G pins to GND.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Steam sensor S | GPIO34 | Analog input; reads the amount of moisture/rainwater |
| Steam sensor V | POWER area 3V3 | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| Steam sensor G | GND | Share a common ground; it must connect to the same GND as the controller board |
| Active buzzer S | GPIO25 | Digital output; sounds at HIGH level and stops at LOW level |
| Active buzzer V | V | Provides power to produce sound (the DIGITAL V pin) |
| Active buzzer G | GND | Share a common ground |

Connect the steam sensor V to 3V3 (3.3V) in the POWER area as shown in the diagram. The maximum wet reading of 3924 corresponds to approximately 3.1V, which is within the limit. Do not let the sensing surface become submerged; GND must share a common ground; do not reverse the S connection; route the analog and buzzer wires separately.

![Wiring diagram](../media/p44_wiring.png)

The figure shows the actual wiring arrangement. When making connections, follow the labels on the modules and the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p44_flowchart.png)

**Flow summary**: On start the buzzer pin 25 is set as output low and Rain Detector Ready is printed; each round of forever first prints the analog reading on pin 34, then tests 'reading / 100 > 35' (raw reading >= 3600): true means rain, print RAIN DETECTED and buzzer high 0.3 s then low 0.2 s; finally it waits 0.05 s.

## Example program

The program blocks are shown below:

![Program blocks](../media/p44_program.png)

## Program explanation

![Program blocks, sectioned](../media/p44_part01.png)

- Startup initialization: Set GPIO25 as an output and drive it LOW (mute the buzzer), set the serial baud rate to 115200, and print `Rain Detector Ready`.

![Program blocks, sectioned](../media/p44_part02.png)

- The main loop first prints the rainwater analog reading from GPIO34 to the serial monitor.

![Program blocks, sectioned](../media/p44_part03.png)

- Check `analogRead(34) ÷ 100 > 35` (the raw reading reaches 3600): if true, print `>>> RAIN DETECTED`, set GPIO25 to HIGH for 0.3 seconds, then LOW for 0.2 seconds; wait 0.05 seconds at the end of each cycle.

- The threshold of 3600 is an initial value. First check the reading when dry in the serial monitor, then adjust it.

## Observed results

![Experimental results](../media/p44_result.gif)

*Figure: Actual results while the program is running (animated)*

After the upload succeeds, you should see the following:

1. When the sensing surface is dry, the serial monitor prints a reading every 0.05 seconds (about 2100–2300 when dry), and the buzzer is silent.
2. Drip water onto the sensing surface or place it in the rain. The reading will rise rapidly and reach above 3600 (the screenshot shows measured values of 3924, 3812, and 3748), satisfying `reading ÷ 100 > 35`. The buzzer will immediately sound “beep—beep—” as an alert, and the serial monitor will print `>>> RAIN DETECTED` on the line below the reading. Each alert sounds for 0.3 seconds and pauses for 0.2 seconds, so printing is noticeably slower when it is raining.
3. Wipe the sensing surface dry. The reading will fall below 2300, the serial monitor will stop printing `>>> RAIN DETECTED`, and the alert will stop.

> About division: The block generates the C++ expression `analogRead(34) / 100`. Both sides are integers, so it uses **integer division**, rounding toward zero (not rounding to the nearest integer and not floating-point division). Therefore, `3500 ÷ 100 = 35` does not satisfy `> 35`, while `3600 ÷ 100 = 36` triggers; the condition is equivalent to the raw reading `≥ 3600`. A reading of 3599 will not trigger it; only readings of 3600 or above will.
>
> Also, the program first calls `analogRead(34)` once on its own to print the reading, and then calls it again in the `if` condition. These are **two independent samples**. Near the threshold, it may “print 3598 but sound” or “print 3601 but not sound”; this is normal. The threshold of 3600 is an initial value. Differences between modules can cause dry/wet readings to vary, so first check the actual reading in the serial monitor, then adjust the 35 in the program.

The output format in the KidsBlock serial monitor (baud rate 115200) is shown below (redrawn based on the current program; readings vary with the environment):

![Serial monitor output](../media/p44_serial.png)

*Figure: KidsBlock serial monitor output (illustration)*

## Troubleshooting and safety tips


**Problem: No output in the serial monitor, or the reading does not change when water is dripped on it**
Cause: The baud rate is incorrect or the wrong serial port is selected; or the steam sensor S is not connected to GPIO34, V is not connected to 3V3 in the POWER section, or G does not share a common ground.
Solution: Set the baud rate to 115200 and select the correct serial port. With the power off, check that steam sensor S→GPIO34, V→3V3 in the POWER section, and G→GND; and that buzzer S→GPIO25, V→5V on the DIGITAL header, and G→GND.

Safety tip: Always disconnect the power before wiring or changing wires. Do not reverse V and G. Keep the controller board and USB port dry; only let the sensor's sensing surface come into contact with rainwater.
