# Project 36: Knock Sensor

## Overview

A knock sensor can detect vibrations caused by tapping a table or bumping the module. In this project, connect the knock sensor to GPIO33 and the white LED module to GPIO2. The program captures the falling edge of the signal, from HIGH to LOW. Each time you knock, the white LED module lights up for 0.2 seconds and prints one line `Knock detected!`; when there is no knock, the serial monitor stays quiet and the small light remains off.

## Required Components

Before you begin, clear the tabletop and leave out only the items needed for this project so the wires do not get tangled with each other. We have used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in previous lessons, so we will not introduce them again here. There is only one new item in this project: the knock sensor module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Knock sensor](../media/KS6021.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Knock Sensor ×1 | White LED Module (Lesson 1) ×1 |

**Component description**: The development board is an ESP32 PLUS development board; this project mainly uses a knock sensor. If you plan to run it for a long time, we recommend adding an external power supply yourself and connecting it to the development board. This project also uses the White LED Module from Lesson 1 (the module's LED S pin connects to GPIO2).

**About library files**: This project does not require installing any libraries. The MicroPython firmware already includes the `machine` and `time` modules, and these are all we need.

## Get to Know the Components

![KS6021 Pinout Diagram](../media/KS6021_pinout.png)

Pick up the knock sensor and take a look: it is a very small circuit board with a round metal piece (a piezoelectric ceramic disc) attached to it. Three pins extend from the edge, labeled S, V, and G. - S (Signal): The module converts a “knock” into a HIGH/LOW signal and sends it from this pin. In this project, it connects to GPIO33 on the development board, which reads the level changes. - V (VCC, positive power): Supplies power to the module. In this project, it connects to 5V in the POWER area. - G (GND, ground): The negative power terminal. It must be connected; otherwise, the circuit is incomplete and the voltage on the signal pin has no reference point.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Knock sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Digital quantity |
| Sensing element | Piezoelectric disc / vibration switch |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The knock output is a momentary pulse. The program must latch it or capture it with an interrupt; otherwise, polling can easily miss it.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6021 Schematic](../media/KS6021.png)

The key component is the round metal disc, called a piezoelectric ceramic disc.

Piezoelectric ceramics have an interesting property: when you deform them, they produce a voltage across their two surfaces; conversely, applying a voltage causes them to deform.

When we knock on the module, its casing transfers the force to the ceramic disc. The disc bends momentarily, producing a small amount of charge on its two surfaces. The circuit on the module turns this tiny amount of charge into a voltage pulse and sends it out through the S pin.

A harder knock causes greater deformation and a higher voltage; a gentler knock causes less deformation and a lower voltage.

After the knock, the ceramic disc springs back to its original shape, and the voltage quickly returns to close to 0.

The program uses it as a digital input: `knock = Pin(33, Pin.IN)` reads the S pin every 20 milliseconds. When the level changes from 1 to 0 (a falling edge), it detects a knock—prints `Knock detected!` and turns on the White LED Module connected to GPIO2 for 200 milliseconds, then turns it off. The serial output stays quiet when there is no knock.

A knock sensor can detect vibrations caused by tapping a table or bumping the module. In this project, connect the knock sensor to GPIO33 and the white LED module to GPIO2. The program captures the falling edge of the signal, from HIGH to LOW. Each time you knock, the white LED module lights up for 0.2 seconds and prints one line `Knock detected!`; when there is no knock, the serial monitor stays quiet and the small light remains off.

**3. When there is no knock**: The serial output stays quiet, with no continuous messages, and the small light stays off—this is normal; the program prints only when it detects a knock.
## Wiring Instructions

The wiring is simple: the module needs just three wires—the signal wire goes to GPIO33, power goes to 5V in the POWER area, and ground goes to GND. **First unplug the development board from USB to disconnect the power**, then connect the wires and check them before powering it on.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Knock sensor S (signal) | GPIO33 | Digital signal input; the program reads the HIGH/LOW level here |
| Knock sensor V (power) | 5V in the POWER area | Connect to 5V in the POWER area (5V), as shown in the wiring diagram |
| Knock sensor G (ground) | GND | A common ground is required; otherwise, the level has no reference and the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ Wiring notes:

1. Be sure to check the labels on the module: connect S to GPIO33, V to V, and G to GND. Do not mix up the three wires. If you connect V to GND and G to V, the module will not work and may be damaged in severe cases.
Note: Following the wiring diagram, connect V to 5V in the POWER area, G to GND, and S directly to the GPIO; do not connect the signal pin to the power supply.
3. Push the jumper wires all the way in until you feel a slight “click.” Do not insert them only halfway; poor contact can make the readings intermittent.
4. Do not bend or press the metal component on the module directly by hand. It works through vibration, not pressure.

After connecting the wires, check them against the wiring diagram below. Make sure the S/V/G wires are in the correct holes and not connected to adjacent pins. Only then connect the USB cable.

![Wiring Diagram](../media/p36_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program detects the falling edge from the knock sensor (GPIO33): each knock turns on the White LED Module (GPIO2) for 0.2 seconds and prints one line, Knock detected! The program stays quiet when there is no knock.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: knock_sensor
# Function: Falling edge triggers LED flash 0.2s and one print
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

knock = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Knock sensor ready!")
last_state = knock.value()
while True:
    state = knock.value()
    if last_state == 1 and state == 0:      # falling edge = knocked
        led.value(1)
        print("Knock detected!")
        time.sleep_ms(200)
        led.value(0)
    last_state = state
    time.sleep_ms(20)
```

## Code Explanation





This program detects the falling edge from the knock sensor (GPIO33): each knock turns on the White LED Module (GPIO2) for 0.2 seconds and prints one line, Knock detected! The program stays quiet when there is no knock.

**1. Initialize the knock input, LED, and previous level**

```python
from machine import Pin
import time

knock = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Knock sensor ready!")
last_state = knock.value()
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `knock` (GPIO33) reads the knock sensor's S pin; `led` (GPIO2) is set as an output; `last_state = knock.value()` stores the initial level.

**2. Main loop: detect a falling edge and flash the LED**

```python
while True:
    state = knock.value()
    if last_state == 1 and state == 0:      # falling edge = knocked
        led.value(1)
        print("Knock detected!")
        time.sleep_ms(200)
        led.value(0)
    last_state = state
    time.sleep_ms(20)
```

*   Read `state = knock.value()` every 20 milliseconds.
*   “Previous value 1, current value 0” is a falling edge, indicating a knock: `led.value(1)` turns on for 0.2 seconds, prints `Knock detected!`, then `led.value(0)` turns off.
*   `time.sleep_ms(200)`: Keeps the current flash on for 0.2 seconds and also allows subsequent vibrations to settle.
*   `last_state = state` updates the recorded level; `time.sleep_ms(20)` controls the sampling interval.

## Experiment Results
After the code uploads successfully, you will see the following results. Check them one by one:

**1. At the moment of powering on**: The white LED module connected to GPIO2 will flash once (this is a normal trace left over from uploading the program), then turn off; the serial monitor will first display one line, `Knock sensor ready!`.

**2. Gently tap the module with your finger** (tap the module itself, or the tabletop 2–3 centimeters beside it): The LED on the white LED module will light up for about 0.2 seconds, then turn off automatically, while the serial monitor prints one line, `Knock detected!`. Tap it again, and it will print another line and the little light will flash again—one record for each tap.

**3. When there is no knock**: The serial output stays quiet, with no continuous messages, and the small light stays off—this is normal; the program prints only when it detects a knock.

**4. How to tell when it hasn't worked**: If the light never turns on no matter how much you tap, and the serial monitor only shows the `Knock sensor ready!` line, it means the program has not detected a “tap.” Don't suspect that the component is broken yet; follow the troubleshooting steps below in order.

**5. Normal but slightly annoying behavior**: Tapping a table leg, or setting the module down on the table, may also trigger it once. This is not a fault; the module is simply very sensitive to vibrations in its surroundings.

> The tap notification `Knock detected!` is printed in the Shell below Thonny; when there is no tapping, only the startup line remains.

![Thonny serial output ](../media/p36_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: It keeps printing very large values, whether or not you tap, or the value stays at 0**
Cause: The signal wire is connected incorrectly.
Solution: Disconnect the power, then check the three wires again: S to GPIO33, V to V, and G to GND.

**Problem: After one tap, the serial monitor prints `Knock detected!` twice**
Cause: At the moment of impact, the piezoelectric element oscillates back and forth, producing multiple falling edges.
Solution: The program takes a sample every 20 milliseconds and lights the LED for 200 milliseconds after each trigger. If it still triggers repeatedly, tap more gently and wait until it has settled before tapping again.

**Problem: Gentle taps do nothing; it only responds when tapped hard**
Cause: When the tap is too gentle, the module's output pulse is too narrow and falls exactly between two 20-millisecond samples.
Solution: Tap a little harder or tap at regular intervals. Some batches of modules have a blue potentiometer for fine-tuning the sensitivity; if yours does not, do not modify the hardware.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
