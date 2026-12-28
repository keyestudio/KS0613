# Project 01: White LED Module

## Overview

In this project, we’ll use the white LED module and the ESP32 PLUS controller board to make a small light that turns on and off automatically. Connect the module with jumper wires, then run a simple block-based program: the light will turn on for 1 second and off for 1 second. You can also see the current status in the serial monitor (it prints `LED ON` when the light is on and `LED OFF` when it is off), so you’ll know exactly when it turns on and off.

## Required Components

This project uses only the hardware and wires included in the kit. Disconnect power from the controller board before wiring. After all the wires are connected and checked, power the board with a Type-C USB cable.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | White LED module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses the white LED module. For extended operation, we recommend adding an external power supply and connecting it to the controller board. (Either male-to-female or female-to-female jumper wires can be used.)

This project does not require any libraries. The white LED module uses ordinary digital output control and needs no additional library. If a sensor in a later project requires a library, install it as instructed in that project.

## Get to know the components

The white LED module is a small board with an LED and its peripheral circuit already built in. You don’t need to solder a resistor or calculate the current-limiting resistor value yourself. Just connect its three pins, S, V, and G, and use a program to control the HIGH or LOW level on pin S to turn the light on or off. On the module, S is the signal pin, V is the power pin, and G is the ground pin. The pin labels may be arranged as S/V/G or G/V/S on different batches of modules. Always follow the letters printed on the module itself when wiring; don’t rely on the pin positions alone.

![ Pinout diagram](../media/KS6001_pinout.png)

The ESP32 PLUS is the controller board for this project. It runs the program and sends control signals to the white LED module. Its GPIO uses 3.3 V logic, which is important: connect the module’s S pin to a GPIO on the controller board; do not connect 5 V directly to a GPIO. In this project, we use GPIO25 as the control pin. GPIO25 is used consistently in the wiring table and code below.

Jumper wires connect the module to the controller board. The Type-C USB cable powers the controller board and uploads the program. Do not pull hard on the wires when connecting or disconnecting them. Hold the plug when removing it to avoid bending the header pins.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital / PWM (0–255) |
| Luminous intensity | Maximum 14000 mcd |
## How It Works

![ Schematic](../media/KS6001-1.png)

![ Schematic](../media/KS6001-2.gif)

We don’t need to connect power directly to a bare LED, because the module already has a current-limiting and driver circuit built in. We only need to set the S pin to a HIGH or LOW level.

After configuring GPIO25 on the ESP32 PLUS as an output, the program sets it HIGH to output close to 3.3 V, or LOW to output close to 0 V.

The key here is not simply that “more current means brighter”; instead, we first operate the module in switch mode: HIGH turns the light on, and LOW turns it off.

In the programming logic, we use three basic actions: first, use the `set pin mode` block to set GPIO25 as an output, telling the controller board, “this pin will send out a signal”; second, use the `digital pin output` block and select `HIGH` or `LOW` from its level options to output a HIGH or LOW level; third, use the `set serial baud rate` block and the `serial print` block to print the status to the serial monitor.

Inside the module, the S pin controls the LED through a driver transistor. The controller board provides only a weak control signal, while the LED’s operating current is supplied from V through the onboard current-limiting resistor. Therefore, do not connect a bare LED directly to a GPIO. The driver transistor conducts and the light turns on when the signal is HIGH; it cuts off and the light turns off when the signal is LOW. If the measured logic is reversed, the module is active LOW, so swap the output levels. Using HIGH and LOW levels to control the light also makes it easy to print the current status to the serial monitor at the same time.
## Wiring Instructions

The wiring is simple: first disconnect the power, then connect S on the white LED module to GPIO25 on the ESP32 PLUS, V to V (5V), and G to GND. Connect the three wires one-to-one; don’t add extra connections or swap V and G. After wiring, check everything against the table before plugging in the Type-C USB cable.

| White LED module pin | Controller board GPIO/power | Description |
|---|---|---|
| S | GPIO25 | Control signal pin. The program outputs a HIGH level to turn the light on and a LOW level to turn it off. |
| V | V | Module power. Use V (5V) for power; do not connect 5V to a signal pin (the DIGITAL V pin). |
| G | GND | Ground wire. It must share a common ground with the controller board. |

The image above shows the wiring. Check especially that S is connected to GPIO25, V to V (5V), and G to GND. Header pin locations may vary between development boards, so follow the labels printed on your ESP32 PLUS.

Precautions: Always disconnect power before connecting or removing wires. Push the jumper wires in firmly to avoid poor contact. Do not short GPIO25 directly to 3.3 V or GND. Do not connect the module’s V pin to a GPIO. When checking the connections, gently touch the plugs to make sure they are secure, then plug in the USB cable to power the board.

![Wiring diagram](../media/p01_wiring.png)

The image shows the wiring on the actual hardware. When wiring, follow the labels printed on the module and the wiring table in this document.

## Example Program

The program block screenshot is shown below:

![Program blocks](../media/p01_program.png)

## Program Explanation

The program runs in the order of the blocks, from top to bottom:

![Program blocks, segmented](../media/p01_part01.png)

- Startup initialization: Open serial port 0 (baud rate 115200), print `White LED module ready`, and set GPIO25 as an output.
- `when Arduino begin`: The program's entry point. It runs only once after power-on or reset, and the entire sequence of blocks below starts here.
- `serial 0 begin baudrate 115200`: Set the baud rate of the serial monitor to 115200. The serial monitor must use the same baud rate to display the output.
- `serial 0 print "White LED module ready"`: Print a prompt line at startup to confirm that the program has started running.
- `set pin IO25 mode output`: Set GPIO25 to output mode so it can output HIGH and LOW levels to control the LED.

![Program blocks in sections](../media/p01_part02.png)

- Main loop: Set GPIO25 to HIGH to turn on the LED and print `LED ON`, then wait 1 second; next, set it to LOW to turn off the LED and print `LED OFF`, then wait 1 second.
- `forever`: The blocks inside it will loop continuously in this order—`set digital pin IO25 out high` to turn on the LED, print "LED ON", then `wait 1 seconds`; `set digital pin IO25 out low` to turn off the LED, print "LED OFF", then `wait 1 seconds`. After that, the program returns to the beginning of the loop, and the light turns on and off while the serial monitor output alternates once every 1 second.

## Observed results

![Experimental results](../media/p01_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the code, the white LED on the module will turn on for 1 second and off for 1 second, repeating continuously. If you see the light change at this interval, the experiment was successful. At the same time, the KidsBlock serial monitor will alternately print `LED ON` and `LED OFF` every second, in sync with the LED turning on and off.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p01_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: There is no output at all in the serial monitor, but the white LED still turns on for 1 second and off for 1 second**
Cause: The LED flashing at the expected interval shows that the program is running. The problem is with the serial monitor settings (incorrect baud rate or port selected, or the USB cable cannot transmit data), not a fault in the module's signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: The LED never lights, stays on continuously, or does not turn on and off at the correct interval**
Cause: Module S is not connected to GPIO25, V is not connected to 5V, G does not share a common ground, or a jumper wire is not inserted securely.
Solution: After disconnecting the power, check S→GPIO25, V→controller board V (5V), and G→GND. If the serial monitor still prints `LED ON` and `LED OFF`, the program is working normally, so focus on checking the wiring and power supply.

Safety tip: Always disconnect the power before wiring or changing the wiring. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
