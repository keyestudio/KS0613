# Project 13: Joystick Module

## Overview

The small joystick on a game controller can output analog values for the left/right and up/down directions. In this project, connect the joystick’s X axis to GPIO35, Y axis to GPIO34, and button to GPIO14; connect the white LED module to GPIO2. The program prints one line every 0.2 seconds in the format `X: raw value  Y: raw value  Button: PRESSED/RELEASED` (raw values 0–4095), and lights up the white LED module when the joystick is pressed.

## Required Components

Before you begin, arrange the items on your desk neatly. The module in this project has 5 pins, and a single incorrect connection may prevent readings, so check the labels carefully before inserting the wires.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×8 | Type-C USB cable ×1 |

| ![Joystick module](../media/KS6050.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Joystick module ×1 | White LED module (Lesson 1) ×1 |

**Component Description**: The controller is an ESP32 PLUS development board. This project mainly uses a joystick module. For long-term operation, it is recommended to add an external power supply yourself and connect it to the development board. The white LED module from Lesson 1 is also used (module LED S connects to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

### Joystick Module Technical Specifications Table

| Item | Parameter |
|---|---|
| Operating voltage | 3.3V–5V (connect to 3V3 in the POWER area) |
| Output signal | X and Y axes are analog voltages (change continuously with the direction of movement); the button outputs a digital level |
| Measurement range | Approximately 0–3.3V for each of the X and Y axes, corresponding to full-range left/right and up/down movement |
| Resolution | Depends on the development board ADC; using the ESP32's 12-bit ADC, 0–4095 |
| Accuracy | The module potentiometers are ordinary carbon-film potentiometers. The center position varies by approximately ±5% between units, so they are not suitable for precision measurement |
| Interface type | 5-pin header; connect directly using jumper wires |
| Pin definitions | Module G: ground; module V: power positive (3.3V); module B: button signal, outputs a LOW level when pressed; module X: X-axis voltage output; module Y: Y-axis voltage output |

> Tip: The silkscreen on the module used in this project reads G / V / B / X / Y: G is ground, V is power, B is the button, and X and Y are the two directional axes. Before wiring, check the silkscreen on the physical module you have. 

## Get to Know the Components

This is the only new component in this project. Let's take two minutes to get to know it.

![KS6050 pin diagram](../media/KS6050_pinout.png)

The image above shows the pin positions on the joystick module. On the front is a small joystick with a cap. It can be pushed forward, backward, left, and right, and pressed straight down. On the back is a small circuit board with 5 male pins extending from its edge. When you move the joystick, it turns the potentiometer shafts, changing the output voltage. So this module is essentially not “a sensor,” but a combination of “two potentiometers + one button.” It has no chip of its own and requires no library; the development board can use it simply by reading two analog voltages and one HIGH/LOW level.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Joystick module |
| Operating voltage | DC 3.3–5 V |
| Control signals | 2 × analog (X / Y) + 1 × digital (press) |
| Joystick type | PS2 dual-axis potentiometer joystick |
| Mounting holes | φ3 mm |
| Module dimensions | 44 × 26 × 35 mm |

X/Y are approximately at the midpoint when stationary (around 2048, output as raw values from 0~4095), and shift toward either end when moved; pressing the joystick triggers an independent digital signal.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6050 schematic](../media/KS6050.gif)

The image above shows how the two potentiometers inside the joystick module are connected: when the joystick moves, the sliding contacts move, and the voltage at the voltage-divider points changes accordingly.

Specifically, in the circuit, each potentiometer inside the module is a fixed resistor, with its two ends connected to 3V3 and G (0V) in the POWER area, respectively, and a sliding contact in the middle that moves with the joystick.

This is “why it can measure” — the module does not calculate the direction; the physical position directly determines the voltage level.

These two pins belong to the ESP32's ADC1 channels. They can only be used as inputs, not outputs, making them ideal for reading analog values. ADC1 is also unaffected by Wi-Fi, so readings are more stable.

When the module is not pressed, the switch is open. When pressed, the switch closes and the signal pin is pulled directly to G, which is 0V.

What level is the signal pin when it is not pressed?

The small joystick on a game controller can output analog values for the left/right and up/down directions. In this project, connect the joystick’s X axis to GPIO35, Y axis to GPIO34, and button to GPIO14; connect the white LED module to GPIO2. The program prints one line every 0.2 seconds in the format `X: raw value  Y: raw value  Button: PRESSED/RELEASED` (raw values 0–4095), and lights up the white LED module when the joystick is pressed.

In the program, read the raw values from joystick X (GPIO35) and Y (GPIO34), and the state of the button (GPIO14). When the joystick is pressed, turn on the white LED module (GPIO2).

Import ADC, Pin: read analog values; control pin levels.

`x_adc` and `y_adc` connect to GPIO35 and 34, respectively. The two `atten()` extend the range to approximately 0~3.3V.

`button` uses a pull-up input; pressing the joystick reads 0. `led` (GPIO2) is set as an output.
## Wiring Instructions

The general idea is: supply 3.3V power and ground to the joystick module (connect V to 3V3 in the POWER area), then connect the X and Y signal wires to the ESP32 analog pins that are input-only, and connect B to a regular digital pin. Why use GPIO35 and GPIO34? These pins belong to the ESP32's ADC1 channels and are intended for analog reading. They are input-only, so they will not conflict with other functions. B connects to GPIO14, a regular digital pin with an internal pull-up.

| Joystick module pin | Development board GPIO | Description |
| --- | --- | --- |
| G | GND | Power ground; it must share a common ground with the development board, or the readings will jump around |
| V | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| X | GPIO35 | X-axis analog input, ADC1 channel, input only |
| Y | GPIO34 | Y-axis analog input, ADC1 channel, input only |
| B | GPIO14 | Button input, internal pull-up enabled in the code |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Note: As shown in the wiring diagram, connect V to 3V3 in the POWER section and G to GND, and connect S directly to GPIO. Do not connect to 5V.

Refer to the table above. Count the wires one by one and confirm all 5 wires match, then connect the Type-C cable to power the board.

![Wiring diagram](../media/p13_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the raw values of joystick X (GPIO35) and Y (GPIO34), and the state of the button (GPIO14). When the joystick is pressed, it lights the white LED module (GPIO2).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: joystick
# Function: Read raw joystick X/Y and button state; press the stick to light the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import ADC, Pin
import time

x_adc = ADC(Pin(35))
y_adc = ADC(Pin(34))
x_adc.atten(ADC.ATTN_11DB)
y_adc.atten(ADC.ATTN_11DB)

button = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Joystick ready!")
while True:
    x = x_adc.read()          # 0~4095
    y = y_adc.read()          # 0~4095
    if button.value() == 0:
        led.value(1)
        state = "PRESSED"
    else:
        led.value(0)
        state = "RELEASED"
    print("X: {}  Y: {}  Button: {}".format(x, y, state))
    time.sleep_ms(200)
```

## Code Explanation





This program reads the raw values of joystick X (GPIO35) and Y (GPIO34), and the state of the button (GPIO14). When the joystick is pressed, it lights the white LED module (GPIO2).

**1. Initialize the joystick’s two ADC channels, the button, and the LED**

```python
from machine import ADC, Pin
import time

x_adc = ADC(Pin(35))
y_adc = ADC(Pin(34))
x_adc.atten(ADC.ATTN_11DB)
y_adc.atten(ADC.ATTN_11DB)

button = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Joystick ready!")
```

*   Import ADC and Pin: read analog values and control pin levels.
*   Import the time module for delays and timing.
*   `x_adc` and `y_adc` are connected to GPIO35 and 34, respectively. The two `atten()` expand the range to about 0~3.3V.
*   `button` uses a pull-up input; pressing the joystick reads 0. `led` (GPIO2) is set as an output.

**2. Main loop: read X/Y and the button, then print the status**

```python
while True:
    x = x_adc.read()          # 0~4095
    y = y_adc.read()          # 0~4095
    if button.value() == 0:
        led.value(1)
        state = "PRESSED"
    else:
        led.value(0)
        state = "RELEASED"
    print("X: {}  Y: {}  Button: {}".format(x, y, state))
    time.sleep_ms(200)
```

*   Read the raw values of `x` and `y`, each ranging from 0~4095, indicating the joystick’s position along the two axes.
*   When pressed (reads 0), `led.value(1)` lights up and the status string is set to `PRESSED`; when released, `led.value(0)` turns off and the status is set to `RELEASED`.
*   Use `format()` to combine the X, Y, and button status into one line and print it to the Shell.
*   `time.sleep_ms(200)`: refresh the readings every 0.2 seconds.

## Experiment Results
After the program uploads successfully, first check the controller board: if the power indicator stays lit, the board is working. Open the **Shell** window at the bottom of Thonny. You will first see a ready message `Joystick ready!`.

Then one line of readings will be printed every 0.2 seconds, for example `X: 2048  Y: 2010  Button: RELEASED`:

1. **Push the joystick left and right**: Push the joystick cap all the way to the right, and the X value will rise toward 4095; push it all the way to the left, and the value will drop toward 0. When you push it forward or backward, the Y value changes. Release it, and both values will fluctuate around 2000 (about halfway). This is normal mechanical variation.
2. **Press the joystick cap** (push down as you would press a game controller button): The end of this line changes from `RELEASED` to `PRESSED`, and the white LED module connected to GPIO2 lights up. Release it, and it changes back to `RELEASED` and the small light turns off.
3. The values are only for reference: the center position is about 2048, and the two ends are close to 0 and 4095, respectively. Different modules may vary slightly.

![Thonny serial output](../media/p13_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: X and Y in the serial output stay at 0 and do not change when the joystick is moved**
Cause: The module’s V is not connected to 3V3 in the POWER area.
Solution: Disconnect the power and check each wire against the wiring table.

**Problem: The values stay stuck at 4095, or only change within a small range**
Cause: The `atten(ADC.ATTN_11DB)` line is missing from the code, so the input range has not been enabled.
Solution: First check that `atten` is set for both axes in the code.

**Problem: The button is always shown as “pressed” even though it is not being pressed**
Cause: The button’s B is connected to the wrong pin.
Solution: Confirm that the module’s B is plugged into GPIO14 and pushed all the way in.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
