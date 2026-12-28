# Project 06: Passive Buzzer Module

## Overview

The music chips in greeting cards drive a small speaker at different frequencies to produce sound. In this project, we use a passive buzzer module (signal pin connected to GPIO25) and use PWM frequencies to play 8 notes in sequence, from low to high (Do to high Do). Each note lasts 0.4 seconds, with a 0.4-second interval between notes. After playing all the notes once, it pauses for 1 second and then starts again. The serial port prints a start message and a message at the end of each round.

## Required Components

Before you get started, tidy up your workspace and straighten out the jumper wires so they don't get tangled. We've already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable many times in earlier lessons, so this project won't repeat their basic usage. The star of this project is the **passive buzzer module**. It looks almost exactly like an active buzzer, but its “temperament” is completely different. We'll explain this in detail in the next section.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![Jumper wires](../media/10220007.jpg) | ![Passive buzzer module](../media/KS6011.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×3 | Passive buzzer module ×1 |

**Component description**: See the table above. The controller board is an ESP32 PLUS development board. If you plan to run it for a long time, we recommend adding an external power supply and connecting it to the controller board.

A quick note about library files: This project is written in MicroPython. The `machine` module (which includes `Pin` and `PWM`) comes with the development board firmware, so **you don't need to install any libraries**. Just open Thonny and write your code to run it.

## Get to Know the Components

We use an active buzzer, but in this project we switch to a passive buzzer. The two look almost exactly alike and both have three pins, but their internal structures are very different:

- **Active buzzer**: It has a built-in oscillator circuit. Apply power, and it will beep on its own, but its tone is fixed, so you can't make it sing do re mi.
- **Passive buzzer**: It contains only a coil, a magnet, and a vibrating membrane, with no oscillator circuit. If you supply it with steady DC power, it won't move or make any sound. It only vibrates and produces sound when you keep “pushing and pulling” it.

So “passive” doesn't mean “doesn't need power”; it means “doesn't oscillate on its own and needs to be driven by an external signal.” Because the external signal determines the tone, we can use it to play melodies.

![KS6011 pinout diagram](../media/KS6011_pinout.png)

The image above shows the module's pin definitions: S is the signal pin and connects to a GPIO on the development board; V is the positive power pin and connects to V; G is ground and connects to GND. When wiring, be sure to check the labels printed on the module. The order of the labels may be reversed on different batches.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Square-wave drive (center frequency 2 kHz) |
| Output tone | Changes with the drive frequency and can play melodies |
## How It Works

The coil inside a passive buzzer works the same way: Current flowing through the coil creates a magnetic field that attracts the vibrating membrane. When the current stops, the magnetic field disappears and the membrane springs back.

So we must supply it with a square-wave signal that alternates between “HIGH and LOW.”

The proportion of the entire period during which a square wave is at the “HIGH level” is called the duty cycle.

In MicroPython, the PWM duty cycle is represented by a value from 0 to 1023. A 50% duty cycle is 512.

The ESP32 has a PWM peripheral built in. Just tell it “what frequency” and “what duty cycle” to use, and it automatically outputs the corresponding square wave on the specified GPIO. The CPU doesn't need to repeatedly operate the pin.

![KS6011 schematic](../media/KS6011.gif)

The image above shows the relationship between the square wave and the buzzer's vibrating membrane: At the HIGH level, the membrane is attracted; at the LOW level, it springs back. Continuous alternation creates sound waves.

The music chips in greeting cards drive a small speaker at different frequencies to produce sound. In this project, we use a passive buzzer module (signal pin connected to GPIO25) and use PWM frequencies to play 8 notes in sequence, from low to high (Do to high Do). Each note lasts 0.4 seconds, with a 0.4-second interval between notes. After playing all the notes once, it pauses for 1 second and then starts again. The serial port prints a start message and a message at the end of each round.

The sound changes in pitch instead of humming the same note continuously. The notes play in a regular pattern, with a short pause after each phrase. If you hold your hand near the buzzer, you can feel a slight vibration. If the sound is very quiet, move your ear closer, then check that the jumper wires are firmly inserted.
## Wiring Instructions

The overall idea is simple: Connect a wire to each of the module's three pins. Connect S to an ordinary GPIO on the controller board, V to V, and G to GND. The buzzer is an “output” module, so data flows only from the controller board to the module. This means you don't need to worry about the input direction.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The controller board outputs a square wave to determine the pitch |
| V (power) | V | Use V (5V) for power (the V pin in the DIGITAL area) |
| G (ground) | GND | It must share a common ground with the controller board, or the circuit won't work and the buzzer won't sound |

Notes:

⚠️ Be sure to **disconnect the power before wiring**, then power it on after everything is connected. The S, V, and G pins are very close together. Reversing V and G will cause a direct short circuit, and the controller board may heat up or even restart as a protective measure.

⚠️ Never connect the S pin to 5V. The ESP32 GPIO uses 3.3V logic, and connecting it to 5V will damage the pin.

⚠️ Push the jumper wires all the way in. A slight “click” means they are making good contact. Loose wires can cause the strange “sometimes it works, sometimes it doesn't” behavior. Many students think it's a program problem, when the real cause is poor contact.

After connecting everything, read through the wiring table once more from beginning to end: S to GPIO25, V to V in the DIGITAL area (5V), and G to GND. Confirm that everything is correct before plugging in the Type-C cable.

![Wiring diagram](../media/p06_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program uses PWM to play 8 notes in sequence on a passive buzzer, from Do to high Do. Each note lasts 0.4 seconds, with a 0.4-second interval between notes. After playing them all, it pauses for 1 second.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: passive_buzzer
# Function: Plays the C major scale (8 notes), then rests 1s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

BUZZER_PIN = 25

buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)

NOTES = (262, 294, 330, 349, 392, 440, 494, 523)

print("passive buzzer scale test start")
while True:
    for freq in NOTES:
        buzzer.freq(freq)
        buzzer.duty(512)
        time.sleep_ms(400)
        buzzer.duty(0)
        time.sleep_ms(400)
    print("one round scale end, rest 1 s")
    time.sleep(1)
```

## Code Explanation





This program uses PWM to play 8 notes in sequence on a passive buzzer, from Do to high Do. Each note lasts 0.4 seconds, with a 0.4-second interval between notes. After playing them all, it pauses for 1 second.

**1. Initialize PWM and the scale table**

```python
from machine import Pin, PWM
import time

BUZZER_PIN = 25

buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)

NOTES = (262, 294, 330, 349, 392, 440, 494, 523)

print("passive buzzer scale test start")
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the time module for delays and timing.
*   `BUZZER_PIN = 25`: The passive buzzer's S pin connects to GPIO25.
*   `buzzer`: Use PWM to drive the passive buzzer, changing the pitch with `freq()`; `duty(0)` mutes it first.
*   `NOTES` stores the frequencies (Hz) of the 8 notes in C major: 262 is Do, and 523 is high Do.
*   `print("passive buzzer scale test start")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.

**2. Main loop: Play the notes one frequency at a time**

```python
while True:
    for freq in NOTES:
        buzzer.freq(freq)
        buzzer.duty(512)
        time.sleep_ms(400)
        buzzer.duty(0)
        time.sleep_ms(400)
    print("one round scale end, rest 1 s")
    time.sleep(1)
```

*   `for freq in NOTES` takes each frequency in turn: `buzzer.freq(freq)` sets the pitch, `duty(512)` sounds the buzzer at about a 50% duty cycle for 0.4 seconds, then `duty(0)` mutes it for 0.4 seconds.
*   After playing one round, print a prompt, `time.sleep(1)` pauses for 1 second before playing again.

## Experiment Results
After the program uploads successfully, you should hear the passive buzzer play 8 notes in order: starting with a low Do, each note higher than the last, and ending with high Do. Each note lasts about 0.4 seconds, with a pause of about 0.4 seconds between notes. After all 8 notes have played, the module will be silent for about 1 second, then automatically play them again from the beginning.

The sound changes in pitch instead of humming the same note continuously. The notes play in a regular pattern, with a short pause after each phrase. If you hold your hand near the buzzer, you can feel a slight vibration. If the sound is very quiet, move your ear closer, then check that the jumper wires are firmly inserted.

The Thonny Shell window will first print `passive buzzer scale test start`, then, after a pause of `time.sleep_ms(400)` following each note, print `one round scale end, rest 1 s` after all 8 notes have played, and then start the next round.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output ](../media/p06_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The program is running, but the buzzer makes no sound at all**
Cause: The most common cause is that the S, V, and G wires are connected to the wrong positions.
Solution: First unplug the USB cable to cut the power.

**Problem: There is sound, but it stays at one pitch and cannot play a melody**
Cause: The buzzer in your hands may be an active buzzer.
Solution: Check the model number on the back of the module or on the packaging.

**Problem: The sound is very quiet, intermittent, or just a “click”**
Cause: One possibility is that the frequency is set too low or too high.
Solution: Change `buzzer.duty(512)` back to around 512.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
