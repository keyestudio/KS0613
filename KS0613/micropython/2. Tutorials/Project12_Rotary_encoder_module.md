# Project 12: Rotary Encoder Module

## Overview

A rotary encoder can detect both “how far it has turned” and “which direction it is turning.” In this project, connect encoder Phase A (CLK) to GPIO25 and Phase B (DT) to GPIO13 (enable internal pull-ups on both): turn clockwise one detent to increase the count by 1, and counterclockwise one detent to decrease it by 1. Each time the count changes, the serial monitor prints `Count = current value`; this program does not use the knob’s push button or clear the count.

## Required Components

First, arrange the items you need for this project neatly on your desk. Several pins on the module are close together, so check the silkscreen labels before you begin wiring to greatly reduce the chance of connecting them incorrectly.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Jumper Wires](../media/10220007.jpg) | ![Type-C USB Cable](../media/12600028.jpg) | ![Rotary Encoder Module](../media/KS6049.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS Development Board ×1 | Jumper wires ×5 | Type-C USB cable ×1 | Rotary encoder module ×1 |

**Component description**: The controller board is an ESP32 PLUS development board. The main component used in this project is the rotary encoder module. For long-term operation, we recommend adding an external power supply and connecting it to the controller board. (Either male-to-female or female-to-female jumper wires can be used.)

> The silkscreen on the actual module reads GND, VCC, CLK, DT, and SW, corresponding in order to ground, positive power, Phase A, Phase B, and the button: **Phase A is CLK, Phase B is DT, and the button is SW**. Before wiring, refer to the silkscreen on the module you have.

## Get to Know the Components

We have already used the development board and jumper wires in previous lessons. Here, we’ll introduce only the new component in this project—the rotary encoder module.

![KS6049 Pin Diagram](../media/KS6049_pinout.png)

The image above shows the module’s pin layout. A small circuit board is on the back of the module, with pull-up resistors and a small push button soldered to it. So this small module actually provides two functions: turning (two pulse signals, CLK and DT) and pressing (one switching signal, SW). This project uses only the turning function: connect CLK and DT to the controller board, and leave SW unconnected. Before using it, do a quick check: look at the silkscreen next to the pins and confirm that all five labels—VCC, GND, CLK, DT, and SW—are present. Make sure you don’t confuse VCC and GND. This takes only ten seconds but can save you from the most troublesome troubleshooting later.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Rotary encoder module (EC11) |
| Operating voltage | DC 5 V |
| Control signals | Digital (Phase A / Phase B + button) |
| Encoder type | EC11 incremental type, with push switch |
| Output method | Quadrature pulses; direction and count can be determined |

It is recommended to connect the A/B phases to interrupt-capable pins; otherwise, steps may be missed when the encoder rotates quickly. The button is a separate third digital input.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6049 Schematic](../media/KS6049.gif)

The image above is a schematic illustration of the encoder’s internal structure. Inside is a circular code disc with many metal contacts evenly spaced around its edge. Two metal brushes (the A brush and B brush) stay pressed against the disc, and another common brush is connected to the G pin.

When we turn the knob, the disc turns with it. The A and B brushes then alternately “touch” the metal contacts and “step over” the insulating areas, causing the A and B pins to alternate between HIGH and LOW.

B phase is HIGH → this means A leads, so the direction is clockwise and the count increases by one;

B phase is LOW → this means B leads, so the direction is counterclockwise and the count decreases by one.

`pin.value()`: Read the current level and return 0 or 1. This is what we mean by “reading data.”

`print(...)`: Send the result to the program window on the computer through the USB cable. This is “serial printing,” the only window through which we can observe the result.

A rotary encoder can detect both “how far it has turned” and “which direction it is turning.” In this project, connect encoder Phase A (CLK) to GPIO25 and Phase B (DT) to GPIO13 (enable internal pull-ups on both): turn clockwise one detent to increase the count by 1, and counterclockwise one detent to decrease it by 1. Each time the count changes, the serial monitor prints `Count = current value`; this program does not use the knob’s push button or clear the count.

One detent adds (or subtracts) **1**: the number increases when turning clockwise and decreases when turning counterclockwise.

If the count increases by several numbers when you turn one detent, the wire is usually not plugged in securely or the module contacts are bouncing. Check the common problems below first.
## Wiring Instructions

With the power off, make the connections according to the table below. Check each wire carefully before powering on.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| GND (ground) | GND | Must share a common ground; otherwise, the signal has no reference zero point |
| VCC (power) | 5V | Connect to the controller board’s 5V pin (V header on the board); note that the signal HIGH level may exceed the GPIO’s tolerance (DIGITAL V pin) |
| CLK (Phase A) | D25 (digital pin 25) | Phase A signal; pinCLK in the code (program pin 25) |
| DT (Phase B) | D13 (digital pin 13) | Phase B signal; pinDT in the code (program pin 13) |
| SW (button) | D5 (digital pin 5) | LOW when the knob is pressed; pinSW in the code (program pin 5) |

![Wiring Diagram](../media/p12_wiring.png)

ESP32 GPIOs still use 3.3 V logic. Do not connect 5 V to signal pins. For the module in this project, connect V/VCC to 5 V on the development board (the board’s V pin header is 5 V); the wiring table labels it as 5V.

## Example Program
This program reads the rotary encoder’s CLK (GPIO25) and DT (GPIO13): turning clockwise increases the count by 1, turning counterclockwise decreases it by 1, and it prints Count = current value; the knob button is not part of the logic.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: rotary_encoder
# Function: Turn clockwise to count up, counterclockwise to count down
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

CLK_PIN, DT_PIN = 25, 13   # CLK (A) -> GPIO25, DT (B) -> GPIO13

clk = Pin(CLK_PIN, Pin.IN, Pin.PULL_UP)
dt = Pin(DT_PIN, Pin.IN, Pin.PULL_UP)

count = 0
last_clk = clk.value()

print("Rotary encoder ready! Turn the knob.")
while True:
    c = clk.value()
    if c == 0 and last_clk == 1:                 # one falling edge
        count += 1 if dt.value() == 1 else -1
        print("Count =", count)
    last_clk = c
    time.sleep_ms(10)
```

## Code Explanation





This program reads the rotary encoder’s CLK (GPIO25) and DT (GPIO13): turning clockwise increases the count by 1, turning counterclockwise decreases it by 1, and it prints Count = current value.

**1. Initialize the encoder pins and count variable**

```python
from machine import Pin
import time

CLK_PIN, DT_PIN = 25, 13   # CLK (A) -> GPIO25, DT (B) -> GPIO13

clk = Pin(CLK_PIN, Pin.IN, Pin.PULL_UP)
dt = Pin(DT_PIN, Pin.IN, Pin.PULL_UP)

count = 0
last_clk = clk.value()

print("Rotary encoder ready! Turn the knob.")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `CLK_PIN, DT_PIN = 25, 13`: Connect encoder phase A (CLK) to GPIO25 and phase B (DT) to GPIO13.
*   Set both pins as inputs with pull-ups; they are HIGH when idle. `count = 0` stores the count value, and `last_clk` records the previous CLK level.

**2. Main loop: detect the CLK falling edge and determine the direction**

```python
while True:
    c = clk.value()
    if c == 0 and last_clk == 1:                 # one falling edge
        count += 1 if dt.value() == 1 else -1
        print("Count =", count)
    last_clk = c
    time.sleep_ms(10)
```

*   `c = clk.value()` reads the current CLK level and checks it every 10 milliseconds.
*   “Previous value 1, current value 0” is a falling edge on CLK, indicating that the knob has turned one step.
*   At the falling edge, check the DT level: 1 means clockwise, `count += 1`; 0 means counterclockwise, `count -= 1`, and then print the new `Count`.
*   `last_clk = c` updates the previous level for detecting the edge in the next loop.
*   `time.sleep_ms(10)`: A 10-millisecond sampling interval helps avoid missing fast turns.

## Experiment Results
After the upload succeeds and you set the serial window’s baud rate to 115200, you should see the following:

1. **When powered on**, the serial output first displays `Rotary encoder ready! Turn the knob.`, indicating that the development board is ready.
2. **When you do not turn anything**, the serial output remains quiet and no numbers are refreshed.
3. **Turn clockwise slowly by one step** (you will hear a “click”), and one line containing `Count = 1` appears on the screen. Turn one more step and `Count = 2` appears. After five consecutive steps, the values are 3, 4, and 5, in order.
4. **Turn counterclockwise to go back**, and the numbers decrease: `Count = 4`, `Count = 3`… They can keep decreasing into negative numbers (such as `Count = -1`), which is normal.
5. When you stop, the number stays unchanged. Turn again and it continues increasing or decreasing from the previous value.

One detent adds (or subtracts) **1**: the number increases when turning clockwise and decreases when turning counterclockwise.

If the count increases by several numbers when you turn one detent, the wire is usually not plugged in securely or the module contacts are bouncing. Check the common problems below first.

> The programs on this platform are written in MicroPython, and serial output goes through the USB virtual serial port. View it directly in the Shell at the bottom of Thonny; the threshold values and timing intervals follow the program on this page.

![Thonny serial output](../media/p12_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The number does not change at all when turning the knob, and the window shows no output**
Cause: In most cases, V or G is not connected properly.
Solution: Disconnect the power, then check that VCC is connected to V and GND is connected to GND.

**Problem: Upload fails with the message `Failed to communicate with the flash chip` / `Packet content transfer stopped`**
Cause: The encoder’s CLK is connected to GPIO12 (D12). GPIO12 is a boot configuration pin. If the module pulls it HIGH, the development board selects the wrong Flash voltage, cannot communicate with Flash, and cannot upload.
Solution: Disconnect the power, then move CLK from D12 to GPIO25 (the program in this project has been changed to use GPIO25). Check that DT→GPIO13, then upload again (the program in this project reads only CLK and DT; do not connect SW).

**Problem: The number jumps by 2 for each step, or it decreases when turning clockwise**
Cause: Some encoder batches output multiple sets of pulses for each step, or the CLK and DT wires have been swapped.
Solution: First disconnect the power and check that CLK→GPIO25 and DT→GPIO13. The program increases or decreases the count by 1 at each CLK falling edge, based on the DT level. With the wires connected correctly, the number increases clockwise and decreases counterclockwise.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
