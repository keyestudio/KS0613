# Project 08: Capacitive Touch Module

## Overview

The capacitive touch module works by sensing the change in capacitance caused by a finger. In this project, connect the touch module to GPIO33 and the white LED module to GPIO2: the LED turns on while a finger touches the sensing area and turns off immediately when the finger is released. The serial output prints one line of `Touched - LED ON` or `Released - LED OFF` only when the state changes between “touched” and “released,” so it will not flood the screen.

## Required Components

Before you start, clear your desk and straighten out the jumper wires so they don't get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used many times in earlier lessons, so this project will not repeat their basic usage. The focus is on getting to know the new component  the capacitive touch module. It has only three wires and is simple to connect, but we will go through all three steps: “read, convert, and print.”

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Capacitive touch module](../media/KS6013.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Capacitive touch module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS development board. This project mainly uses a capacitive touch module and the white LED module from Lesson 1 (the module's LED S pin is connected to GPIO2). For long periods of operation, we recommend adding an external power supply and connecting it to the controller board.

## Get to Know the Components

Only  is a new component in this project. The ESP32 PLUS, jumper wires, and USB cable have already been used repeatedly, so we will not cover them again here.  is a small capacitive touch module. It has a sensing surface on the front that you can touch with a finger, and three header pins extending from the side or back, usually labeled S, V, and G. It does not have a mechanical button structure that “clicks” when pressed; instead, it is triggered by a change in capacitance when a finger comes close.

![KS6013 pin diagram](../media/KS6013_pinout.png)

Figure: Illustration of the S/V/G pin locations on . Use the silkscreen on the actual module as your guide when wiring.

When wiring, follow the labels on the actual module: S is the signal output, V is the positive power pin, and G is ground. Do not treat S as a power pin, and do not reverse V and G. The module has male pins, while the development board has female headers, so female-to-female jumper wires are the best choice. First check the colors of the three wires. We recommend using a consistent color for each function; this will make troubleshooting much easier later.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital quantity |
| Sensing method | Capacitive; touching or bringing a finger or metal object close toggles the output |

It can sense through a thin layer of cloth or paper. The thicker the insulating layer, the lower the sensitivity. A brief self-calibration process occurs after power-on.
## How It Works

When the touch-detection chip inside the module detects that this change exceeds a certain threshold, it switches the output pin from one logic level to the other.

![KS6013 schematic](../media/KS6013.gif)

Figure: Bringing a finger close to the sensing surface changes the capacitance. The module detects this change internally and switches the output level.

The S pin of  does not output a continuously changing voltage; it has two states: HIGH or LOW.

A common module outputs a HIGH level when touched and a LOW level when not touched; however, different batches may behave oppositely.

In MicroPython, use `machine.Pin` to set GPIO33 as an input, then use `touch_pin.value()` to read the raw level and get 0 or 1.

The capacitive touch module works by sensing the change in capacitance caused by a finger. In this project, connect the touch module to GPIO33 and the white LED module to GPIO2: the LED turns on while a finger touches the sensing area and turns off immediately when the finger is released. The serial output prints one line of `Touched - LED ON` or `Released - LED OFF` only when the state changes between “touched” and “released,” so it will not flood the screen.

Now gently place the pad of your finger on the module's sensing area (don't press; just touch it), and you will see:

If the serial window is open, each touch and release will print a prompt at the same time; because the program prints only when the state changes, the screen will not fill with repeated messages.

> Prompts for touching and releasing are printed in the Shell at the bottom of Thonny (`Touched - LED ON` / `Released - LED OFF`); no separate baud rate setting is needed.
## Wiring Instructions

The wiring is simple: the touch module has three wires—power, ground, and signal. Connect V to 3V3 in the development board's POWER area, ground to GND, and signal to an ordinary GPIO (this project uses GPIO33). The white LED module (Lesson 1) has three wires: S to GPIO2, V to 3V3, and G to GND. Disconnect the power before wiring, then plug in the USB cable after everything is connected. This way, even if you plug something in incorrectly, nothing will burn out.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
|  Its S | GPIO33 | Signal wire; the program reads the HIGH/LOW level from here |
| Its V | POWER area 3V3 | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| Its G | GND | Ground wire; it must share a common ground, or the readings may fluctuate |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Wiring note: Be sure to identify the S, V, and G labels printed on the module. Do not blindly plug it in based on the assumption that "the middle pin is power." Reversing V and G may cause the module to heat up and become damaged; the development board's 3V3 and 5V are two different pin headers, so don't connect to the wrong one. The ESP32's GPIO can only withstand 3.3V, so sending 5V to a signal pin is dangerous. Push the jumper wires all the way in. A loose female connector can cause an intermittent connection, making the touch occasionally fail to respond.

Check the wiring diagram above once more: S to GPIO33, V to 3V3, and G to GND. Make sure none of the six wires is in the wrong position, and only then plug in the Type-C USB cable.

![Wiring diagram](../media/p08_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program detects the capacitive touch module (GPIO33): while you hold your finger on it, the white LED module (GPIO2) lights up; it turns off as soon as you release. One line is printed each time the touch/release state changes.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: touch_sensor
# Function: Touch the pad to light the LED, release to turn it off
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

TOUCH_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

touch = Pin(TOUCH_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

last_state = 0
print("ready, touch the pad...")
while True:
    if touch.value() == 1:
        led.value(1)
        if last_state == 0:
            print("Touched - LED ON")
            last_state = 1
    else:
        led.value(0)
        if last_state == 1:
            print("Released - LED OFF")
            last_state = 0
    time.sleep_ms(20)
```

## Code Explanation





This program detects the capacitive touch module (GPIO33): while you hold your finger on it, the white LED module (GPIO2) lights up; it turns off as soon as you release. One line is printed each time the touch/release state changes.

**1. Initialize the touch input and LED output**

```python
from machine import Pin
import time

TOUCH_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

touch = Pin(TOUCH_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

last_state = 0
print("ready, touch the pad...")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `TOUCH_PIN = 33` connects to the touch module, and `LED_PIN = 2` connects to the white LED module.
*   `touch` is set as an input. It reads 1 when touched and 0 when released.
*   `led` is set as an output to drive the white LED module.

**2. Main loop: lights up while held, turns off when released, and prints state changes**

```python
while True:
    if touch.value() == 1:
        led.value(1)
        if last_state == 0:
            print("Touched - LED ON")
            last_state = 1
    else:
        led.value(0)
        if last_state == 1:
            print("Released - LED OFF")
            last_state = 0
    time.sleep_ms(20)
```

*   When 1 is read, `led.value(1)` turns on the LED; it prints `Touched - LED ON` only the first time the value changes from 0 to 1, then updates `last_state`.
*   When 0 is read, `led.value(0)` turns off the LED; it prints `Released - LED OFF` only when the value changes from 1 to 0.
*   `time.sleep_ms(20)`: Check every 20 milliseconds to avoid flooding the screen with printouts.

## Experiment Results
![Experiment results](../media/p08_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the program, first look at the white LED module: the LED on the module should be **off**, because your hand is not touching the touch module.

Now gently place the pad of your finger on the module's sensing area (don't press; just touch it), and you will see:

1. When your finger touches the sensing area, the LED on the white LED module connected to GPIO2 **lights up immediately**; when your finger leaves the sensing area, the LED **turns off immediately**.
2. Keep your finger on the sensing area, and the LED **stays lit**; it turns off when you release. You do not need to "touch it again to turn it off."
3. The serial output prints one line, `Touched - LED ON` or `Released - LED OFF`, only when switching between "touch/release" states; it will not flood the screen with repeated messages.
4. Touch and release repeatedly; the LED turns on and off in sync with your finger, and the serial output prints one prompt for each state change.

If the serial window is open, each touch and release will print a prompt at the same time; because the program prints only when the state changes, the screen will not fill with repeated messages.

Try one more small experiment: touch it through this piece of paper or a thin layer of plastic; it can usually still be triggered. But if your finger is held in the air more than 1 centimeter away from the sensing area, it generally cannot be triggered. This shows that it detects a change in capacitance, not pressure.

> Prompts for touching and releasing are printed in the Shell at the bottom of Thonny (`Touched - LED ON` / `Released - LED OFF`); no separate baud rate setting is needed.

![Thonny serial output](../media/p08_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: There is no output at all in the serial window, and the program seems not to be running.**
Cause: The USB cable is not plugged in securely, or the development board is not receiving power properly.
Solution: First check that both ends of the Type-C USB cable are plugged in securely.

**Problem: When your finger touches the module, the "touch state" stays at 0 all the time, or stays at 1 all the time.**
Cause: S is not connected to GPIO33, or V and G are reversed.
Solution: First check whether the "raw level" changes when touched.

**Problem: No one is touching it, but `Touched - LED ON` occasionally appears in the serial output.**
Cause: The jumper wires are too long, or there is metal or water droplets near the module.
Solution: Shorten the jumper wires and secure them in place.

Safety tip: Unplug the USB cable and disconnect the power before wiring or changing connections. This prevents the power and ground pins from accidentally touching and causing a short circuit.
