# Project 30: Relay Module

## Overview

A relay is an “automatic switch” that uses a small current to control a large current. In this project, connect the relay module’s signal pin to GPIO25: the program energizes the relay for 2 seconds (prints `Relay ON`), releases it for 2 seconds (prints `Relay OFF`), and repeats this cycle. You will hear a regular “click.”

## Required Components

First, clear off your desk and lay out the following items in a row. We have used the ESP32 PLUS development board, jumper wires, and Type-C USB cable many times in previous lessons, so we will not introduce them again here. There is only one new item in this project: the relay module. Before powering it up, first check the markings next to the three pins, then look at the three screw terminals at the other end of the module. This step determines whether you will connect the wires correctly later.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Relay module](../media/KS6062.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | Relay module ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; this project mainly uses a relay module. For extended operation, we recommend adding an external power supply and connecting it to the controller board.

Choose **female-to-female** jumper wires: the relay module has male pins, and the ESP32 PLUS development board has female headers, so both ends must be female to fit.

## Get to Know the Components

![KS6062 pinout diagram](../media/KS6062_pinout.png)

- S: Signal, control signal input. This is the pin we use to “give commands” to the module. The program outputs a high or low level, and the module acts or resets accordingly.- V: The positive power supply for the module; connect it to 5V. This pin supplies power to the relay coil, not the signal.- G: Ground; it must share a common ground with the development board. Otherwise, the signal has no reference point, and the module will not respond.- COM: Common, the common terminal, equivalent to the “blade” in the middle of a single-pole double-throw switch. Wait until you have a safe, low-voltage load before doing actual load experiments. Never connect anything using 220V to the terminals yourself.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | 5V single-channel relay module |
| Operating voltage | DC 5 V (coil) |
| Control signal | Digital (triggered by high/low level) |
| Contact type | 1 set of changeover contacts (COM / NO / NC) |
| Contact rating | 10 A (NO) / 5 A (NC) |
| Maximum switching voltage | 150 VAC / 24 VDC |

The coil is a 5 V device. A 3.3 V drive may not energize it properly or may fail to energize it, so it needs a 5 V supply. The relay coil is an inductive load and generates a back EMF when it energizes; **always disconnect power to the high-voltage side before wiring**, and keep low-voltage and high-voltage wiring separate.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

An ESP32 pin can provide only up to a few dozen milliamps of current, and its voltage is only 3.3V.

It completely separates “giving commands” from “doing the heavy work”: the development board supplies only a signal that consumes almost no power at the S pin, while the actual switching is done by the relay’s internal mechanical contacts.

![KS6062 schematic](../media/KS6062-1.gif)

![KS6062 schematic](../media/KS6062-2.gif)

Trigger mode: The module’s internal circuit determines whether a low or high level at the S pin triggers it. High-level trigger is common on the market, and the program in this project is written for high-level triggering: `relay.value(1)` energizes the relay, and `relay.value(0)` releases it.

The program logic is very simple: set GPIO25 as an output, first output a low level to release the relay, then enter a loop—output a high level to energize it, print `Relay ON`, and wait 2 seconds; output a low level to release it, print `Relay OFF`, then wait another 2 seconds.

Three things are used here: `Pin(25, Pin.OUT)` configures the pin as an output; `relay.value(0)` or `relay.value(1)` outputs a level, and calling it without a parameter reads back the current level; `time.sleep(2)` pauses the program for 2 seconds.

A relay is an “automatic switch” that uses a small current to control a large current. In this project, connect the relay module’s signal pin to GPIO25: the program energizes the relay for 2 seconds (prints `Relay ON`), releases it for 2 seconds (prints `Relay OFF`), and repeats this cycle. You will hear a regular “click.”

The sound, light, and serial text should all match up. If you hear a “click” as the light turns on and the serial output also prints `Relay ON`, the entire chain from code to hardware is working.
## Wiring Instructions

With the power off, make the connections according to the table below. Check each wire carefully before powering on.

| Module Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The controller board outputs a high/low level here to control the relay’s energizing and release |
| V (positive power) | V | The relay coil needs 5V; connect it to 5V for reliable operation (the DIGITAL V pin) |
| G (ground) | GND | It must share a common ground with the controller board, or the signal will have no reference level |

![Wiring diagram](../media/p30_wiring.png)

## Example Program
This program energizes the relay (GPIO25) for 2 seconds and releases it for 2 seconds in a loop, printing Relay ON / Relay OFF.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: relay
# Function: Toggles every 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

relay = Pin(25, Pin.OUT)
relay.value(0)

print("Relay ready!")
while True:
    relay.value(1)
    print("Relay ON")
    time.sleep(2)
    relay.value(0)
    print("Relay OFF")
    time.sleep(2)
```

## Code Explanation





This program energizes the relay (GPIO25) for 2 seconds and releases it for 2 seconds in a loop, printing Relay ON / Relay OFF.

**1. Initialize the relay and release it first**

```python
from machine import Pin
import time

relay = Pin(25, Pin.OUT)
relay.value(0)

print("Relay ready!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `relay`: Set GPIO25 as an output to drive the relay; on power-up, first use `relay.value(0)` to release it and prevent it from energizing immediately when powered on.
*   The loop also uses `relay.value(0)` to release the relay; `relay.value(1)` energizes it and prints `Relay ON`, then keeps it energized for 2 seconds.

**2. Main loop: Energize for 2 seconds, release for 2 seconds**

```python
while True:
    relay.value(1)
    print("Relay ON")
    time.sleep(2)
    relay.value(0)
    print("Relay OFF")
    time.sleep(2)
```

*   `time.sleep(2)`: Keep both the energized and released states for 2 seconds each.

## Experiment Results
After uploading successfully, pay attention to your ears and eyes:

1. **Listen for the sound**: The relay makes a crisp “click” every 2 seconds, in a very regular rhythm: “click… (wait 2 seconds)… click…” About 2 seconds after the first click, you’ll hear another one. That sound is the contacts releasing. The two sounds have slightly different tones, which you can distinguish if you listen carefully.
2. **Look at the indicator light**: The small light on the module cycles between “on for 2 seconds, off for 2 seconds.” The 2 seconds when the light is on are exactly when the relay is energized.
3. **Touch it (optional)**: Rest a finger lightly on the blue relay casing. At the moment it is energized, you may feel an extremely slight “bump.” This is the internal armature moving.
4. **Serial window**: Open the **Shell** window at the bottom of Thonny. You’ll first see a line `Relay ready!`, followed by lines `Relay ON`, `Relay OFF`, `Relay ON`, `Relay OFF`……with about 2 seconds between each line.

The sound, light, and serial text should all match up. If you hear a “click” as the light turns on and the serial output also prints `Relay ON`, the entire chain from code to hardware is working.

If the serial output looks normal but the relay makes no sound and the indicator light does not turn on, the problem must be with the wiring or trigger level. Turn to the next chapter and check each item one by one.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p30_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The program is running, but the module does nothing. You can’t hear a “click,” and the small light doesn’t flash**
Cause: The G pin is not connected or is not plugged in firmly.
Solution: Check the S, V, and G wires against the wiring table again.

**Problem: As soon as power is connected, the relay stays energized, or it starts making a rapid series of “click-click-click” sounds as soon as the program runs**
Cause: Your module may be triggered by a LOW level, while the program is written for HIGH-level triggering. The G pin may also not share a common ground, causing the level to fluctuate.
Solution: First disconnect the power and make sure G is connected to GND. If you confirm that the module is triggered by a LOW level, swap `relay.value(1)` and `relay.value(0)` in the loop (also swap the print positions of `Relay ON` / `Relay OFF`).

**Problem: The numbers in the serial window are changing, but you can’t hear any sound at all, and no lights flash**
Cause: There is nothing wrong with the program itself.
Solution: Set the multimeter to the DC voltage range.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
