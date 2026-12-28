# Project 30: Relay Module

## Overview

In this project, we connect the relay module to the ESP32 PLUS controller board and let the program “press the switch” for us. After wiring everything up and running the program, you’ll hear the relay click on and then click off every two seconds, see the small light on the module turn on and off accordingly, and see each ON and OFF state printed on the computer screen at the same time.

## Required Components

Before we get started, one thing: **do not plug in the Type-C USB cable yet**. Connect all the wires, check them one by one against the table below, and only power on the controller board after confirming everything is correct. The relay contains a coil and mechanical contacts. Connecting or disconnecting jumper wires while powered can cause a momentary high voltage in the coil, which can damage the controller board's pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![relay module](../media/KS6062.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | Relay module ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board; this project mainly uses the relay module. The module is powered directly from V (5V) on the controller board's DIGITAL header and does not require an external power supply.

## Get to Know the Components

The relay module looks like a small square block. It has a semi-transparent plastic cover (the relay itself), a row of three metal pins beside it, and three screw terminals on one side.

The three header pins are the part we connect to the controller board:

- **S (signal)**: Receives ON/OFF commands from the controller board. When the ESP32 PLUS outputs a 3.3V HIGH level, the relay activates (tested to activate normally when V is connected to 5V).
- **V (positive power)**: Connect to 5V to power the relay coil.
- **G (ground)**: Connect to GND to share a common ground with the controller board. The signal needs a common “zero reference”; otherwise, the module may not understand when the controller board says “HIGH.”

The three screw terminals are for external devices:

- **COM**: Common terminal, like the “common blade” of a switch.
- **NO**: Normally Open. It is disconnected from COM when the relay is inactive and connects when the relay activates.
- **NC**: Normally Closed. It is connected to COM when the relay is inactive and disconnects when the relay activates.

![ Pinout diagram](../media/KS6062_pinout.png)

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Relay model | SONGLE SRD-05VDC-SL-C (5V coil) |
| Operating voltage | DC 5 V (coil) |
| Control signal | Digital (triggered by HIGH/LOW level) |
| Contact configuration | 1 set of changeover contacts (COM / NO / NC) |
| Contact rating (AC) | 10 A 30 VAC / 10 A 125 VAC (marked on relay housing) |
| Contact rating (DC) | 10 A 30 VDC / 10 A 28 VDC (marked on relay housing) |
## How It Works

This is what a relay does—it uses a small electrical signal to control a much larger current path.

An ESP32 pin can output only a maximum of a few dozen milliamps of current. It cannot keep even a small bulb lit for long, let alone power devices such as fans and water pumps.

![ Schematic](../media/KS6062-2.gif)

![ Schematic](../media/KS6062-1.gif)

When the S terminal receives a HIGH level, the module's driver transistor turns on, and 5V is applied across the coil.

Use the markings on the relay housing (SONGLE SRD-05VDC-SL-C) as the reference for its contact ratings. The markings are printed on two lines, and AC and DC ratings must be read separately: **AC** 10 A 30 VAC, 10 A 125 VAC; **DC** 10 A 30 VDC, 10 A 28 VDC. This means the contacts may switch loads as long as the corresponding voltage and current do not exceed their limits. Exceeding these limits may cause arcing, sparking, burning, or contact welding and failure. AC and DC have different arc-extinguishing requirements, so do not apply AC ratings to DC. **As required for this lesson, do not connect any external load**: leave COM/NO/NC completely unconnected. This is only a control-side experiment to “hear the relay click, watch the indicator light, and check the serial monitor.” Do not connect any load such as mains power, a power supply, or a motor; these ratings are provided only to help you get to know the component.

`digital pin output` block: Output HIGH level (3.3V), and the relay activates.

> The image above is the pinout diagram for the relay module. Note that the header-pin side has S/V/G, while the screw-terminal side has COM/NO/NC. Their functions are completely different, so do not mix them up.

In this project, we connect the relay module to the ESP32 PLUS controller board and let the program “press the switch” for us.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Module pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The controller board outputs a HIGH/LOW level here to control the relay's activation and release |
| V (positive power) | V | The relay coil needs 5V. Connect to V (5V) on the DIGITAL header for power (tested to activate normally) |
| G (ground) | GND | Must share a common ground with the controller board; otherwise, the signal has no reference level |

![Wiring diagram](../media/p30_wiring.png)

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p30_program.png)

## Program Explanation

![Program block sections](../media/p30_part01.png)

- Startup initialization: Set GPIO25 as an output and set it LOW (relay disconnected), set the serial baud rate to 115200, and print `Relay ready!`.

![Program block sections](../media/p30_part02.png)

- Main loop: GPIO25 outputs a HIGH level to activate the relay for 2 seconds and prints `Relay ON`, then outputs a LOW level to disconnect it for 2 seconds and prints `Relay OFF`.

## Observed Results

After the upload succeeds, focus your ears and eyes on the following:

1. **Hear the sound**: The relay makes a crisp “click” every 2 seconds, in a very regular rhythm: “click…… (pause for 2 seconds) ……click……” It clicks again about 2 seconds after the first click; that second sound is the contacts releasing. The two sounds are slightly different in tone, and you can tell them apart if you listen carefully.
2. **See the indicator light**: The small light on the module cycles on for 2 seconds and off for 2 seconds. The 2 seconds when the light is on are exactly when the relay is energized.
3. **Feel it (optional)**: Lightly rest a finger on the blue relay casing. At the instant it energizes, you can feel an extremely slight “twitch”; this is the internal armature moving.
4. **Serial monitor**: Open the KidsBlock serial monitor. You will see lines of text scrolling by, in this order: `Relay ON`, `Relay OFF`, `Relay ON`, `Relay OFF`…… Each line appears at an interval of about 2 seconds.

The sound, light, and serial text should all match up in sync. If the light turns on and the serial monitor prints `Relay ON` at the same time as you hear a “click,” the entire chain from the code to the hardware is working.

If the serial output looks normal, but the relay makes no sound and the indicator light does not turn on, the problem must be with the wiring or trigger level. Turn to the next chapter and check each item one by one.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p30_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: No output at all in the serial monitor, but the relay still “clicks” once every 2 seconds and the indicator light turns on and off**
Cause: Hearing the relay energize/release and seeing the indicator light cycle on for 2 seconds and off for 2 seconds means the program is running. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not with the relay signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: No “click” sound, the indicator light does not turn on, or the relay stays energized and does not release**
Cause: If it does not actuate, the most likely causes are that S is not connected to GPIO25, V is not connected to the 5V pin on the DIGITAL header (or is mistakenly connected to 3V3, so the coil does not receive 5V), or G does not share a common ground. If it stays energized, the most likely causes are that S is shorted to 5V/3V3 or the program is not outputting a LOW level.
Solution: After disconnecting the power, check S→GPIO25, V→the DIGITAL header V pin (5V), and G→GND. When V is connected to 5V, a 3.3 V HIGH-level output from the GPIO is sufficient to trigger the relay to energize normally (verified in this lesson). Keep the COM/NO/NC terminals unconnected in this lesson. Normal behavior is: one “click” every 2 seconds, the module indicator light on for 2 seconds and off for 2 seconds, and the serial monitor alternating between `Relay ON` / `Relay OFF`. If the serial messages change but the relay makes no sound and the light does not turn on, check the power supply and S/G wires; if the sound and light are normal but there is no serial text, check only the serial monitor settings.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse the V and G connections, and do not connect the signal wire to the positive power supply.
