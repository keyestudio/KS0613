# Project 06: Passive Buzzer Module

## Overview

These little sounds of different pitches are all made by the buzzer. In this project, we connect a passive buzzer module to the ESP32 PLUS controller board and have it play the eight notes Do, Re, Mi, Fa, Sol, La, Si, Do in order, sounding like a simple musical scale. Just connect the wires and run the program, and you’ll hear it play one note at a time; the serial monitor will print a start message and a message at the end of each round.

## Required components

First, power off the controller board, connect all the wires, and check them against the wiring table. Then use a Type-C USB cable to power the controller board. The list below includes only the hardware and wires in the kit.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Jumper Wires](../media/10220007.jpg) | ![Type-C USB Cable](../media/12600028.jpg) | ![Passive Buzzer Module](../media/KS6011.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×3 | Type-C USB cable ×1 | Passive buzzer module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board; this project mainly uses a passive buzzer module. The module is powered directly from V (5V) in the DIGITAL pin header area of the controller board, so no external power supply is needed.

> Note: The module itself does not require any library files. It can be driven using the tone function built into the controller board.

## Get to know the components

An active buzzer module sounds with a “beep” as soon as you apply a HIGH level to its signal pin. “Active” means the module has an oscillator circuit inside, so it sounds when powered, and its tone is fixed.

This project uses a **passive** buzzer module. The name differs by just one word, but the way it works is completely different: inside it is only a piezoelectric ceramic disc, with no oscillator circuit. If you apply a constant HIGH level, it will only make a “click” and then fall silent. To make a passive buzzer sing, the controller board must continuously send it a “HIGH–LOW–HIGH–LOW” square wave, which makes it vibrate and produce sound. This is a little more complicated, but the advantage is that **we have complete control over the pitch**: send a 262 Hz square wave to play Do, or 440 Hz to play La. You can play any song you like, which is why musical greeting cards use passive buzzers.

![Passive buzzer module pin diagram](../media/KS6011_pinout.png)

The image above shows the pin positions on the module: the three pins are labeled S, V, and G. When wiring, align them with the corresponding pins on the controller board in this order. Don’t insert them based on memory.

### Technical specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Square-wave drive (center frequency 2 kHz) |
## How it works

![Passive buzzer module schematic](../media/KS6011.gif)

The animation above shows how the passive buzzer produces sound: the square wave switches back and forth between HIGH and LOW levels, repeatedly “pushing and pulling” the buzzer disc and making the air vibrate, which is what we hear.

At the core of the module is a piezoelectric ceramic disc. This material has a particular property: when voltage is applied across its two ends, it deforms slightly; when the voltage is removed, it springs back to its original shape.

That is the whole secret behind “frequency determines pitch.”

The controller board firmware already includes a function `buzzer play tone` block: when called, the hardware automatically generates a square wave at the corresponding frequency and with a 50% duty cycle on that pin. We don’t need to write a loop to toggle the level ourselves, so the main program can continue doing other things.

Here’s a quick explanation of “duty cycle”: it is the proportion of one period during which the signal is at a HIGH level.

50% means that the HIGH and LOW levels each occupy half the period. The pushing and pulling forces on the ceramic disc are balanced, producing the clearest and loudest sound. If the duty cycle is too small, the disc can be pushed but not pulled back, making the sound quieter and duller.

These little sounds of different pitches are all made by the buzzer. In this project, we connect a passive buzzer module to the ESP32 PLUS controller board and have it play the eight notes Do, Re, Mi, Fa, Sol, La, Si, Do in order, sounding like a simple musical scale.
## Wiring instructions

With the power off, connect the wires as shown in the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The controller board outputs a square wave to determine the pitch |
| V (power) | V (DIGITAL pin header area, 5V) | Use V (5V) for power; do not connect to 3V3 |
| G (ground) | GND | Must share a common ground with the controller board, or the circuit will not work and the buzzer will not sound |

![Wiring diagram](../media/p06_wiring.png)

Never connect the S pin to 5V. The ESP32 GPIO uses 3.3V logic, and connecting it to 5V will damage the pin. Be sure to connect the wires with the power off, then power on after everything is connected.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p06_program.png)

## Program explanation

![Program blocks, segmented](../media/p06_part01.png)

- Startup initialization: Set GPIO25 as an output, open the serial port at 115200, and print `passive buzzer scale test start`.

![Program blocks, segmented](../media/p06_part02.png)

- Main loop: The buzzer plays C4, D4, E4, F4, G4, A4, B4, and 523 Hz in sequence (400 milliseconds per note, with a 0.4-second pause after each note). After playing, it stops sounding, prints `one round scale end, rest 1 s`, and waits 1 second.

## Observed results

After the program uploads successfully, you should hear the passive buzzer play 8 notes in sequence: starting with a low Do, each note higher than the last, and ending with a high Do. Each note lasts about 0.4 seconds, with a pause of about 0.4 seconds between notes. After playing all 8 notes, the module stays silent for about 1 second, then automatically starts playing them again from the beginning.

The pitch changes instead of staying on one “buzzing” note; the pattern repeats regularly, with a short pause at the end of each sequence. You can feel a slight vibration by bringing your hand close to the buzzer. If the sound is very quiet, first move your ear closer, then check whether the jumper wires are firmly connected.

In the KidsBlock serial monitor, one line `one round scale end, rest 1 s` is printed after each round, and then the next round starts automatically.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p06_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: The serial monitor shows no output at all (not even `passive buzzer scale test start` at startup), but the buzzer still plays 8 notes in a loop**
Cause: Hearing the scale loop means the program is running and the power and signal wires are working. The problem is only with the serial monitor settings (baud rate, incorrect port selected, or a USB cable that cannot transfer data), not a fault with the buzzer signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transfer data.

**Problem: The buzzer makes no sound at all**
Cause: The power or signal branch is not connected. First check whether the program uploaded successfully and whether the serial monitor prints the startup line `passive buzzer scale test start`. Then disconnect the power and check that S is connected to GPIO25 in the DIGITAL header area, V is connected to V (5V) in the DIGITAL header area, and G is connected to GND, and that the jumper wires are fully inserted.
Solution: Disconnect the power and check each wire individually: S→GPIO25, V→DIGITAL header V (5V; do not connect to 3V3), and G→GND. Confirm they share a common ground, then reconnect the power.

**Problem: You hear only one “click,” then no further sound, or the pitch of the 8 notes sounds unchanged**
Cause: A passive buzzer requires a continuous square wave to keep sounding and change pitch. Hearing only one “click” means it received only a constant level or a very short pulse (for example, S was mistakenly connected to a fixed level or the wrong pin, or the module is an active type). If the pitch of the 8 notes does not change, the most likely cause is that an active buzzer is being used as a passive buzzer, or the active module’s internal oscillator is overriding the input frequency.
Solution: Check that the module is a KS6011 passive buzzer module, that S is connected to GPIO25, and that the program uses the “Buzzer Sound” block (with a frequency parameter). Normally, you should hear 8 notes rising from low to high, each lasting about 0.4 seconds, with a pause of about 0.4 seconds between notes, followed by about 1 second of silence. The serial monitor prints `passive buzzer scale test start` once at startup, then prints one line `one round scale end, rest 1 s` at the end of each loop. If the serial monitor is printing but the buzzer makes no sound, check the power, S wire, and module type. If the sound is normal but the serial monitor is blank, check only the serial monitor settings.

Safety tip: Always disconnect the power before wiring or changing wires. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
