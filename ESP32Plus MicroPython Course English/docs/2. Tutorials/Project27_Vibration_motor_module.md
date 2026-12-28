# Project 27: Vibration Motor Module

## Overview

A small vibration motor is used for phone vibrations and controller feedback. In this project, connect the vibration motor module to GPIO25: The program makes it vibrate for 0.5 seconds (prints `Vibration ON`), stop for 1 second (prints `Vibration OFF`), and repeat continuously.

## Required Components

Before you begin, tidy up your desktop and leave out only the items needed for this project. You have already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in earlier lessons, so they will not be introduced again here. There is only one new face in this project: the vibration motor module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Vibration motor module](../media/KS6044.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | Vibration motor module ×1 |

**Component description**: See the table above. The controller board is an ESP32 PLUS development board. If you plan to run it for a long time, we recommend adding an external power supply and connecting it to the controller board.

The silkscreen on the module may read S/V/G, or the pins may be in the order G/V/S. When wiring, **read the letters, not the positions**, and follow the silkscreen on your actual module.

This project does not require installing any third-party libraries. `machine` (for controlling pins and PWM) and `time` (for controlling time) are both included in the MicroPython firmware, so you can open the editor and use `import` directly.

## Get to Know the Components

The  you hold in your hand is a small, narrow board: one end has 3 pins, and the other has a small silver cylindrical motor soldered to it. A semicircular metal piece is fitted onto the motor shaft.

![KS6044 pin diagram](../media/KS6044_pinout.png)

The diagram above shows the positions of the three pins. Here’s an easy way to remember them: **S is the “talking” pin** (it tells the motor when to turn), **V is the “eating” pin** (it supplies power), and **G is the “going home” pin** (it returns to the negative power terminal, closing the circuit). All three wires are necessary for it to work— even if S receives a signal, without the G return path, current cannot flow back.

There are also several surface-mount components on the board. The most important are a transistor and a diode. We’ll take a closer look at what they do in the next lesson.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Vibration motor module |
| Operating voltage | DC 5 V |
| Operating Current | 100 mA |
| Control signal | Digital / PWM |
| Actuator | Eccentric-rotor DC motor |

The motor is a 5 V device; a 3.3 V supply can only produce weak vibration. PWM can adjust the strength, and frequent starting and stopping is best protected with a flyback circuit.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

An ordinary motor spins smoothly. If you attach a metal weight whose center of gravity is not at the center of the shaft (an eccentric wheel), things change: with every rotation, the center of gravity swings around the shaft once, repeatedly pushing the whole motor back and forth. This is vibration.

![KS6044 schematic](../media/KS6044.gif)

The image above is a schematic diagram of the module's circuit: the S pin for signal input is on the left, a transistor is in the middle, and the motor is on the right.

The ESP32's GPIO can output only a small amount of current (it is recommended that each pin not exceed about 12mA), while a motor needs tens of milliamps to run.

So the module has a transistor that acts as an “electronic switch”: the GPIO outputs just a tiny bit of current to “press the switch,” while the large current that actually flows through the motor is supplied by the V pin (power supply).

This method of “using a switch to control the strength proportionally” is called PWM (pulse-width modulation).

This project uses only two states, “vibrate / stop,” so digital output is sufficient: set the control pin to `Pin.OUT`; write `motor.value(1)` to vibrate and `motor.value(0)` to stop. PWM speed control is not needed.

A small vibration motor is used for phone vibrations and controller feedback. In this project, connect the vibration motor module to GPIO25: The program makes it vibrate for 0.5 seconds (prints `Vibration ON`), stop for 1 second (prints `Vibration OFF`), and repeat continuously.

Open the **Shell** window at the bottom of Thonny. You will first see a line, `Vibration motor ready!`, and afterward, each time vibration starts or stops, a status message will be printed at the same time:

In the program, make the vibration motor (GPIO25) vibrate for 0.5 seconds, stop for 1 second, and repeat, printing Vibration ON / Vibration OFF.
## Wiring Instructions

With the power off, connect the wires as shown in the table below: S to GPIO25, V to V (5V), and G to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | The development board outputs a HIGH/LOW level from here to control the module's vibration and stopping |
| V (power) | V | Powered by V (5V), exactly matching the development board's logic level for the safest operation (DIGITAL V pin) |
| G (ground) | GND | It must share a common ground with the development board; otherwise, there is no current path and the module will not work |

Be sure not to mix up S, V, and G, especially since reversing V and S can damage the pins; make sure they share a common ground; push the jumper wires all the way in.

![Wiring diagram](../media/p27_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the vibration motor (GPIO25) vibrate for 0.5 seconds, stop for 1 second, and repeat, printing Vibration ON / Vibration OFF.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: vibration_motor
# Function: Vibrates 0.5s, rests 1s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

motor = Pin(25, Pin.OUT)

print("Vibration motor ready!")
while True:
    motor.value(1)
    print("Vibration ON")
    time.sleep_ms(500)
    motor.value(0)
    print("Vibration OFF")
    time.sleep_ms(1000)
```

## Code Explanation





This program makes the vibration motor (GPIO25) vibrate for 0.5 seconds, stop for 1 second, and repeat, printing Vibration ON / Vibration OFF.

**1. Initialize the vibration motor pin**

```python
from machine import Pin
import time

motor = Pin(25, Pin.OUT)

print("Vibration motor ready!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `motor`: Set GPIO25 as an output to drive the vibration motor.

**2. Main loop: vibrate for 0.5 seconds, stop for 1 second**

```python
while True:
    motor.value(1)
    print("Vibration ON")
    time.sleep_ms(500)
    motor.value(0)
    print("Vibration OFF")
    time.sleep_ms(1000)
```

*   `motor.value(1)` outputs a HIGH level to start the motor, prints `Vibration ON`, and remains on for 0.5 seconds.
*   `motor.value(0)` stops the motor, prints `Vibration OFF`, and waits for 1 second before repeating.

## Experiment Results
After uploading the program, plug in the USB cable. You will see the following: the vibration motor first vibrates with a “buzz” for about 0.5 seconds, then goes quiet for about 1 second, and then vibrates again for 0.5 seconds, repeating this cycle. Gently touch the module casing with your hand, and you can clearly feel short bursts of vibration; if you lay it flat on a desk, you will hear a faint buzzing sound, and the module may move slightly across the desk. This is normal.

Open the **Shell** window at the bottom of Thonny. You will first see a line, `Vibration motor ready!`, and afterward, each time vibration starts or stops, a status message will be printed at the same time:

Each time `Vibration ON` appears (lasting about 0.5 seconds), the motor vibrates once; then `Vibration OFF` appears (quiet for about 1 second), and the motor stops. If you can see this rhythm and feel the vibration, the experiment is successful.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p27_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The program is running and the serial port is printing, but the motor does not move at all**
Cause: Most commonly, the S/V/G wires are connected to the wrong places.
Solution: Disconnect the power first.

**Problem: The motor only makes a “click” and does not keep running**
Cause: The S wire has a poor connection, or V is not connected to 5V, or the power supply is insufficient.
Solution: This project directly applies a HIGH level for full-speed vibration for 0.5 seconds, then stops for 1 second; it does not use PWM. First turn off the power and check S→GPIO25, V→V, and G→GND, then push all three wires in firmly.

**Problem: The motor vibrates continuously as soon as USB is plugged in, and the program cannot make it stop**
Cause: The S pin has been accidentally connected to V.
Solution: Check whether S has been plugged into V or the 5V column.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
