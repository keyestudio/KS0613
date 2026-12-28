# Project 38: Clap Music Box

## Overview

In this project, we’ll use a sound sensor, a passive buzzer, and a 6812 RGB LED module to make our own clap music box. You’ll hear four notes that gradually rise in pitch, while the LED changes to red, green, blue, and yellow in sequence with each note. The serial monitor prints only the prompt text `clap down hand try !` and `clap ! play music`; it does not display sound readings or count claps.

## Required Components
Before you begin, a quick reminder: **Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected and you have checked them against the table below; only then power it on. When connecting or disconnecting jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Sound sensor](../media/KS6027.jpg) | ![Jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Sound sensor ×1 | Jumper wires ×9 |
| ![Type-C USB cable](../media/12600028.jpg) | ![Passive buzzer module](../media/KS6011.jpg) | ![6812 RGB module](../media/KS6009.jpg) |
| Type-C USB cable ×1 | Passive buzzer module ×1 | 6812 RGB module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses a sound sensor, a passive buzzer module, and a 6812 RGB module. According to the wiring diagram, all three modules use 5V power, but **connect to different points**: connect the sound sensor V to 5V in the POWER section, and connect the V pins of the passive buzzer and 6812 RGB module to V (5V) on the DIGITAL header. Do not connect any of them to 3V3, and no external power supply is needed. Before powering the sound sensor with 5V, verify as described in the wiring instructions that its S output voltage does not exceed 3.3V.

| Component | Operating voltage | Measurement/output range | Accuracy or resolution | Interface type | Pin definitions |
| --- | --- | --- | --- | --- | --- |
| Sound sensor  | 3.3V～5V; in this lesson, V connects to 5V in the POWER section | Analog output varies with the loudness of ambient sound, approximately 0～3.3V | Determined by the controller board ADC: 12-bit on ESP32, readings 0～4095 | 3P header | S=analog signal output, V=power, G=ground |
| Passive buzzer module | 3.3V～5V; in this lesson, V connects to V (5V) on the DIGITAL header | Pitch is determined by the square-wave frequency; in this lesson: 523, 659, 784, 1047 Hz | Each note is 150 ms (set in the program) | 3P header | S=square-wave input, V=power, G=ground |
| 6812 RGB module  | 3.3V～5V; in this lesson, V connects to V (5V) on the DIGITAL header | 256 brightness levels per channel, allowing approximately 16.77 million colors | Single-bus data, encoded by the duration of HIGH and LOW levels | 3P header | S=data input, V=power, G=ground |

## How It Works

How does the sound sensor “hear”? A small electret microphone on the module has a diaphragm that vibrates in response to sound waves, and the circuit converts the strength of the vibrations into voltage.

The louder the sound, the higher the analog voltage output from the S pin, and the larger the number read by the `read analog pin` block.

![Sound sensor principle](../media/KS6027.gif)

![Passive buzzer principle](../media/KS6011.gif)

How does the 6812 LED “jump”? It is a single-bus LED, with a control chip hidden inside each LED.

Clap your hands once → a melody plays and the LED flashes. This can be reproduced reliably in the real-world environment under the threshold described above. If clapping produces no response, first check whether the serial monitor has printed `clap down hand try !` (confirming that the program is running), then check the sound sensor wiring, power supply, and sensitivity knob. The program uses a fixed threshold of 700 (approximately equivalent to `reading ÷ 10 > 70`); the serial monitor does not print analog readings, so you cannot directly check value changes there.

A clap is brief, and the microphone converts it into a voltage spike. When it exceeds the threshold, the program enters the playback branch. A passive buzzer has no built-in oscillator, so the controller board must send a square wave at the corresponding frequency to produce a pitch; changing the frequency plays a melody. The 6812 LED receives color data over a single bus, and latches the data after an entire frame has been sent. Chaining the three components together in the same loop enables clap-triggered operation.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Sound sensor S | GPIO35 | Analog input pin. ESP32 GPIO35 can only be used for input, not output, making it suitable for connecting a signal |
| Sound sensor V | 5V in the POWER section | Connect to 5V in the POWER section (5V) as shown in the wiring diagram |
| Sound sensor G | GND | Must share a common ground; otherwise, readings will fluctuate erratically |
| Passive buzzer S | GPIO25 | Outputs a square wave; the program uses tone() to change the frequency |
| Passive buzzer V | V (DIGITAL section, 5V) | Connect to V (5V) in the DIGITAL section as shown in the wiring diagram |
| Passive buzzer G | GND | Share a common ground |
| 6812 RGB module S | GPIO26 | Single-bus data pin; one wire carries the color data |
| 6812 RGB module V | V (DIGITAL section, 5V) | Connect to V (5V) in the DIGITAL section as shown in the wiring diagram |
| 6812 RGB module G | GND | Share a common ground |

![Wiring diagram](../media/p38_wiring.png)

Second, connect the sound sensor V to 5V in the POWER section as shown in the wiring diagram. When powered with 5V, first measure the S output voltage and verify that it does not exceed 3.3V before connecting it to GPIO35, then check the program’s 700 threshold again.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p38_flowchart.png)

**Flow summary**: The on-start block runs once: sets Serial, pin 35 as input, initialises the 4 x 6812 LEDs on pin 26 with brightness 60; then forever runs: each round tests 'reading / 10 > 70' and '(millis - lastClap) / 10 > 50' (equivalent to reading > 700 and gap > 500 ms); if true it records the time, prints a prompt and plays 4 notes in turn with 4 matching LED colors.

## Example Program

The program blocks are shown below:

![Program blocks](../media/p38_program.png)

## Program Explanation

![Program block section](../media/p38_part01.png)

- Startup initialization: Set the serial port to 115200, set GPIO35 as an input, initialize the 4 6812 LEDs on GPIO26 and set their brightness to 60, print `clap down hand try !`, `lastClap = 0`.

![Program block section](../media/p38_part02.png)

- Main loop condition: When `(analogRead(35) ÷ 10) > 70` and `(milliseconds − lastClap) ÷ 10 > 50` (the reading exceeds 700 and more than 500 ms have passed since the last clap), perform the actions on the right.

- **The fixed threshold of 700 is only an example threshold under the conditions in which this lesson was filmed; it is not a stable guarantee for all modules and all environments.** In the filming environment for this lesson, the reading was about 100–300 when quiet and could jump above 700 at the instant of a clap; the program has no calibration step to automatically record ambient noise, and directly checks `(read analog pin 35 ÷ 10) > 70` (approximately equivalent to a raw reading > 700). If you change rooms or modules, adjust the blue sensitivity potentiometer, or change the power supply, the quiet baseline and clap peak will both shift: if the quiet baseline approaches or exceeds 700, false triggers will occur continuously; if the clap peak does not reach 700, clapping will never trigger a response. **How to adjust for the ambient baseline**: ① The existing serial output only prints prompts such as `clap ! play music` and does not print analog readings, so first temporarily add a “read analog pin 35 → print to serial” block to observe readings (or create a separate test program); ② Record the maximum reading B over 10–20 seconds in a quiet environment and the peak W during a normal clap; ③ Choose a threshold T such that B < T < W, leaving a margin on both sides (for example, if B≈250 and W≈900, choose T≈600); ④ Change `70` in the block to `T ÷ 10` (for example, if T=600, enter `60`), then remove the temporary print block. The `buzzer play tone` block has a built-in duration of 150 milliseconds and stops automatically when the time is up, so there is no need to write a separate “stop buzzer” block.

![Program block section](../media/p38_part03.png)

- Start the action: Record `lastClap = millis`, print `clap ! play music`; light the red LED and have the GPIO25 buzzer play the first note (523 Hz, 150 ms).

![Program block section](../media/p38_part04.png)

- Second note: The LEDs turn green and light up; the buzzer plays the second note (659 Hz, 150 ms).

![Program block section](../media/p38_part05.png)

- Third note: The LEDs turn blue and light up; the buzzer plays the third note (784 Hz, 150 ms).

![Program block section](../media/p38_part06.png)

- Fourth note: The LEDs turn yellow and light up; the buzzer plays the fourth note (1047 Hz, 150 ms); after the conditional branch ends, wait 0.03 seconds before proceeding to the next loop iteration.

## Observed Results

![Observed results](../media/p38_result.gif)

*Figure: Actual results while the program is running (animated image)*

After a successful upload, you should see the following sequence:

1. When it is quiet, the LEDs are off (the LEDs are unlit when power is first turned on; they only turn red/green/blue/yellow after a clap), and the buzzer is silent.
2. Clap once toward the sound sensor, and the serial monitor prints a line: `clap ! play music`.
3. At the same time, the buzzer plays four progressively higher notes (523, 659, 784, 1047 Hz), and the LEDs turn red, green, blue, and yellow in sequence with each note.
4. When the melody finishes, the buzzer stops sounding and the LEDs stay yellow, waiting for the next clap (when triggered again, the sequence starts over from red; consecutive claps within 0.5 seconds will not trigger it again).

Clap once → a melody plays and the LEDs light up; this occurs reliably under the filming conditions and with the threshold above. If clapping produces no response, first check whether `clap down hand try !` has appeared in the serial monitor (to confirm that the program is running), then check the sound sensor wiring, power supply, and sensitivity knob. The program uses a fixed threshold of 700 for detection (approximately equivalent to `reading ÷ 10 > 70`), and the serial monitor does not print analog readings, so you cannot directly view changes in the readings there. A threshold of 700 is not guaranteed to work reliably in all environments: if it triggers by itself while quiet or does not trigger when you clap, use the ambient-baseline adjustment method in “Program Explanation” to measure the quiet maximum B and clap peak W, then adjust `70` in the block to a value between them, leaving a margin.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p38_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and Safety Tips

**Problem: No prompt text appears in the serial monitor**
Cause: The baud rate is incorrect, the wrong serial port is selected, or the program did not run successfully.
Solution: Set the baud rate to 115200 and select the correct serial port; power off, then check the module wiring and make sure they share a common ground.

**Problem: It plays by itself when no one claps, or it never triggers no matter how much you clap**
Cause: The fixed threshold of 700 does not match the current ambient baseline. If the quiet background noise is close to or above 700, false triggers will occur; if the clap peak is below 700, it will not trigger.
Solution: Temporarily add “read analog pin 35 → print to serial” to observe the readings, measure the quiet maximum B and clap peak W, and change `70` in the condition block to a value between `B÷10` and `W÷10`, leaving a margin (for example, if T=600, enter `60`); the fixed threshold of 700 only applies under the filming conditions for this lesson.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse-connect V and G, and do not connect the signal wire to the positive power terminal.
