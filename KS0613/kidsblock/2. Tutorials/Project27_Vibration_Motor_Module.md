# Project 27: Vibration Motor Module

## Overview

In this project, we'll also make a little device that “shakes” and connect it to the ESP32 PLUS controller board, making it vibrate in rhythmic bursts. After wiring it up and running the program, lightly press your finger against the motor and you'll feel it vibrate with a “bzz” for about half a second, stay quiet for about one second, then shake rhythmically in bursts. The serial monitor on your computer screen will print the vibration and stop status of each interval at the same time.

## Required Components

Before we get started, one thing: **do not plug in the Type-C USB cable yet**. Connect all the wires, check them one by one against the table below, and only power the controller board after confirming everything is correct. Don't skip this step just because it seems troublesome; the thing we want to avoid most when doing experiments is wiring while the circuit is powered.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![vibration motor module](../media/KS6044.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | Vibration motor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board; this project mainly uses the vibration motor module. The module is powered directly from V (5V) on the controller board's DIGITAL header, so no external power supply is needed. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

We are already familiar with the sensors, LEDs, and buzzer used in the previous lessons. The only new component in this project is the **vibration motor module**, so let's take two minutes to get to know it.

When you hold it, you'll see a small blue (or black) circuit board with three pins standing upright at one end. The letters **S, V, G** are printed beside them. A small silver cylinder is soldered in the middle of the board, with its top protruding slightly—that is the miniature motor and its eccentric weight. There are usually also one or two small black components on the back of the board: the transistor and flyback diode used for driving the motor.

Let's look at these three pins one by one:

![Vibration motor module pinout](../media/KS6044_pinout.png)

- S (Signal): This is the “command input.” It only receives signals and does not need a large current.
- V (VCC, power): This is the “power source.”
- G (GND, ground): This is the “return path.”

⚠️ Important: Connect the module pins according to the S / V / G labels printed on the actual component. Do not guess based on “positive” and “negative.” S is the signal pin; if you connect the power supply to S, you could burn out a controller board pin immediately.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Vibration motor module |
| Operating voltage | DC 5 V |
| Operating current | 100 mA |
## How It Works

![Vibration motor module drive schematic](../media/KS6044.gif)

The diagram above shows the schematic of the module's driver section: the small signal from the controller board first enters the driver transistor, which “amplifies” it and then drives the motor. A protection component (flyback diode) is also connected in parallel across the motor. The flyback diode conducts only at the moment the motor is switched off and the coil generates a reverse electromotive force, dissipating the current to protect the driver transistor. It is already soldered onto this module board, so no additional one is needed during normal use.

Each GPIO pin on the ESP32 can provide only a very limited amount of current, in the tens of milliamps, while the current required by a small motor at startup is far greater than that.

In this project's program, we'll first control it in the simplest way: set the pin HIGH to make it vibrate, and set it LOW to stop.

The module's S pin is connected to GPIO25. The program uses the `digital pin output` block: setting GPIO25 HIGH (3.3V) starts the module vibrating; writing `LOW` sets it LOW to stop.

This type of **ready-made vibration motor module** already has the driver and flyback protection built onto the board (onboard drive transistor + flyback diode). Just connect S/V/G according to the wiring table; there is no need to add a flyback diode or protection circuit.

## Wiring Instructions

**The controller board sends control commands to the vibration motor module through S, V draws power from the controller board, and G shares a common ground with the controller board**. Connect the three wires one-to-one; do not cross them.

Before wiring, unplug the controller board from the computer (leave the USB cable unplugged), then get started.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The controller board outputs HIGH/LOW levels from here to control the module's vibration and stop it |
| V (power) | V (DIGITAL header 5V) | For this lesson, always use V (5V) on the DIGITAL header for power; S is a 3.3V logic input, so do not connect it to 5V |
| G (ground) | GND | It must share a common ground with the controller board; otherwise, there is no current return path and the module will not move |

Three points to note:

1. **Do not mix up S, V, and G.** V is the 5V power supply, while S is a 3.3V logic input. Reversing V and S will apply 5V directly to GPIO25, which may damage the pin or even the controller board. After connecting the wires, trace them with your finger and check them again, saying aloud: “S to 25, V to V (5V), G to GND.”
2. **They must share a common ground.** If you forget to connect G, you'll encounter a very confusing situation: the program is running and the serial monitor is printing, but the motor does not move at all.
3. **Push the jumper wires all the way in.** The female connectors should fit snugly over the header pins, with a distinct “click”; if they're only barely attached, vibration may shake them loose, causing intermittent operation.

After wiring, don't power it up just yet. Review the table below in your mind, then check your actual setup against the wiring diagram once more.

![Wiring diagram](../media/p27_wiring.png)

The image shows the wiring arrangement of the actual components. When wiring, follow the labels printed on the module and the wiring table in this article.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p27_program.png)

## Program Explanation

![Program block sections](../media/p27_part01.png)

- Startup initialization: Set the serial monitor to 115200, configure GPIO25 as an output (vibration motor), and print `Vibration motor ready!`.

![Program block sections](../media/p27_part02.png)

- Main loop: GPIO25 outputs a HIGH level to vibrate for 0.5 seconds and prints `Vibration ON`; then outputs a LOW level, stops for 1 second, and prints `Vibration OFF`, repeating continuously.

## Observed results

After the program upload is complete, you will see the following: the vibration motor first vibrates with a “buzz” for about 0.5 seconds, then stays quiet for about 1 second, and then vibrates for another 0.5 seconds, repeating this cycle. Lightly touch the module casing with your hand, and you can clearly feel a series of short vibrations; place it flat on a table, and you will hear a faint buzzing sound. The module may also move slightly on the table; this is normal.

Open the KidsBlock serial monitor and select a baud rate of 115200. A status message will be printed each time the motor vibrates and stops:

Each time `Vibration ON` appears (lasting about 0.5 seconds), the motor vibrates once; then `Vibration OFF` appears (the motor stays quiet for about 1 second) and the motor stops. If you can see this pattern and feel the vibration with your hand, the experiment is successful.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p27_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting

**Problem: There is no output at all in the serial monitor, but the motor still repeats the cycle of “vibrating for about 0.5 seconds, stopping for about 1 second”**
Cause: If you can feel the vibration, the program is running. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transfer data), not a fault with the motor signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transfer data.

**Problem: The motor does not vibrate at all, or vibrates continuously**
Cause: If it does not vibrate, check whether S is connected to GPIO25, V is connected to the 5V pin on the DIGITAL header, and G shares a common ground (if G is not connected, the program may be running and the serial monitor printing, but the motor will not move); if it vibrates continuously, check whether S is shorted to the 5V/3V3 HIGH level or whether the program is stuck outputting a HIGH level.
Solution: With the power off, check S→GPIO25, V→V (5V) on the DIGITAL header, and G→GND. Under normal operation, the serial monitor alternately prints `Vibration ON` (about 0.5 seconds) and `Vibration OFF` (about 1 second), in sync with the vibration pattern: if the serial monitor is printing but the motor does not move, check the motor power supply and the S/G wires; if the motor works normally but there is no text in the serial monitor, check only the serial monitor settings.
