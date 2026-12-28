# Project 01: White LED Module

## Overview

The motion-activated lights in hallways and the small night lights by beds both rely on a white LED. In this project, connect the white LED module to the ESP32 PLUS (connect the signal pin to GPIO25). When the program runs, the LED on the module turns on for 1 second and off for 1 second in a repeating cycle, while the serial port prints `LED ON` and `LED OFF`, so you can tell at a glance whether the program is currently outputting a HIGH or LOW level.

## Required Components

Before you begin, tidy up your desk and straighten out the jumper wires so they do not get tangled. This is the first project in the entire tutorial, so we will spend a little extra time introducing these three “new friends”: the ESP32 PLUS development board, jumper wires, and Type-C USB cable. You will rely on them in the dozens of lessons that follow.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | White LED module ×1 |

**Component notes**: The controller board is the ESP32 PLUS development board; this project mainly uses the white LED module. For extended operation, we recommend adding an external power supply and connecting it to the controller board.

> ⚠️ A quick note: Depending on the production batch, the S pin on the module may turn the LED on with a HIGH level or a LOW level. If the LED lights “the opposite way” when you wire it according to this project, swap `led.value(1)` and `led.value(0)` in the program. This does not affect any of the principles.

## Get to Know the Components

![KS6001 pin diagram](../media/KS6001_pinout.png)

The image above shows the pin diagram for this module. When you get the actual component, do one thing yourself: turn the module over and find the letters S, V, and G printed on the back. S stands for Signal, V for Voltage (positive power), and G for Ground. These three letters are the only basis you should use for wiring later on. Do not rely on color, wire order, or guess based on what “looks about right.” The small, clear, whitish bulb on the front of the module is the white LED. Look closely at its casing: you will see two small metal pieces, one larger and one smaller. These are the LED's anode and cathode.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | White LED module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Digital / PWM (0–255) |
| Luminous intensity | Maximum 14000 mcd |
| Operating temperature | −25 ℃ ~ +85 ℃ |
| Module dimensions | 32 × 24 mm |

The white LED uses a common-anode connection. Set the S pin HIGH to turn it on and LOW to turn it off; use a PWM pin for stepless dimming.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

A white LED is a current-driven component. Once the voltage across it exceeds its forward voltage, the current rises rapidly. If it is connected directly to a 5 V or 3.3 V power supply, it can easily exceed its rated 20 mA, causing the LED to heat up, burn out, or damage the drive pin. Therefore, a current-limiting resistor must be connected in series. The resistor takes up the excess voltage and limits the operating current to a safe range. This is why “a resistor must be used to hold the current in check.” Choose the current-limiting resistor value by dividing the difference between the supply voltage and the LED’s forward voltage by the target current, ensuring the current does not exceed the limit at different supply voltages.

![KS6001 schematic](../media/KS6001-1.png)

![KS6001 schematic](../media/KS6001-2.gif)

The diagram above shows the connections inside the module: V and G supply power to the LED and the drive circuit on the board, while the S terminal receives the control signal from the development board. The driver transistor turns on or off under control, and the current-limiting resistor is connected in series with the LED. The module integrates the driver transistor and current-limiting resistor on the board, so the GPIO only sends a control signal and no external resistor is needed.

After a GPIO is set as an output, it has only two states: HIGH (about 3.3 V) and LOW (about 0 V). When GPIO25 outputs HIGH, the S terminal receives a HIGH level, the driver transistor turns on, and the LED lights up. When it outputs LOW, the driver transistor turns off and the LED goes out. The program alternates between the two levels at 1-second intervals, so the LED lights for 1 second and goes out for 1 second in a loop. If the measured polarity is reversed, swap the HIGH and LOW levels; this does not affect the current-limiting principle.

## Wiring Instructions

The wiring is simple: first disconnect the power, then connect S on the white LED module to GPIO25 on the ESP32 PLUS, V to V (5V), and G to GND. Connect the three wires one-to-one; do not connect any extras or swap V and G. After wiring, check it against the table first, then plug in the Type-C USB cable.

| White LED module pin | Development board GPIO/power | Description |
|---|---|---|
| S | GPIO25 | Control signal pin. The LED lights when the program outputs HIGH and goes out when it outputs LOW. |
| V | V | Module power supply; use V (5V). Do not connect 5V to a signal pin (the DIGITAL V pin). |
| G | GND | Ground; it must share a common ground with the development board. |

The diagram above shows the wiring. Check carefully that S is connected to GPIO25, V to V (5V), and G to GND. The pin-header positions may differ between development boards, so follow the labels printed on your ESP32 PLUS.

Important: Always disconnect the power before connecting or removing wires. Push the jumper wires in firmly to avoid poor contact. Do not short GPIO25 directly to 3.3V or GND. Do not connect the module’s V to a GPIO. When checking, gently touch the plugs by hand to make sure they are not loose, then plug in the USB cable to power the board.

![Wiring diagram](../media/p01_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the white LED module (GPIO25) light for 1 second and go out for 1 second in a loop, while printing LED ON / LED OFF at the same time.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: white_led
# Function: White LED blinks 1s on / 1s off
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

LED_PIN = 25

led = Pin(LED_PIN, Pin.OUT)
print("White LED module ready")

while True:
    led.value(1)
    print("LED ON")
    time.sleep_ms(1000)
    led.value(0)
    print("LED OFF")
    time.sleep_ms(1000)
```

## Code Explanation





This program makes the white LED module (GPIO25) light for 1 second and go out for 1 second in a loop, while printing LED ON / LED OFF at the same time.

**1. Importing modules and initializing the pin**

```python
from machine import Pin
import time

LED_PIN = 25

led = Pin(LED_PIN, Pin.OUT)
print("White LED module ready")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `LED_PIN = 25`: Connect S on the white LED module to GPIO25; store it as a constant, so you only need to change this line if you change the wiring.
*   `led = Pin(LED_PIN, Pin.OUT)`: Set GPIO25 as an output to drive the white LED module.
*   `print("White LED module ready")`: Print a ready message in the Shell when the board starts up.

**2. Main loop: turn the LED on and off for 1 second each and print the status**

```python
while True:
    led.value(1)
    print("LED ON")
    time.sleep_ms(1000)
    led.value(0)
    print("LED OFF")
    time.sleep_ms(1000)
```

*   `led.value(1)`: Output HIGH to turn the LED on, then immediately print `LED ON`.
*   `print("LED ON")`: Print a message in the Shell below Thonny to make it easier to check the program’s progress.
*   `time.sleep_ms(1000)`: Keep the current on or off state for 1 second, then switch to the other state.
*   `led.value(0)`: Output LOW to turn the LED off, then immediately print `LED OFF`.
*   `print("LED OFF")`: Print a message in the Shell below Thonny to make it easier to check the program’s progress.

## Experiment Results
![Experiment Results](../media/p01_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the code, the white LED on the module will turn on for 1 second and off for 1 second, repeating continuously. If you see the light changing at this pace, the experiment was successful. At the same time, the Thonny Shell window will print `LED ON` and `LED OFF` alternately every second, in sync with the light turning on and off.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell Output](../media/p01_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The light does not turn on at all, and there is no serial output**
Cause: The development board is not running the program properly.
Solution: First, make sure the USB cable is plugged in firmly and the power indicator on the development board is lit.

**Problem: Data is printed over the serial port, but the light does not turn on**
Cause: The wiring is incorrect.
Solution: Disconnect the power, then check the three wires again: S must be connected to GPIO25.

**Problem: The light stays on and does not blink**
Cause: There is no wait in the loop, or the code only turns the light on and does not turn it off.
Solution: Make sure `led.value(1)`, `print("LED ON")`, `time.sleep_ms(1000)`, `led.value(0)`, `print("LED OFF")`, and `time.sleep_ms(1000)` are all in `while True:`.

Safety tip: Always unplug the USB cable before wiring or changing the wiring; when connecting or disconnecting while powered, your fingers or metal tweezers can easily touch V and GND at the same time, causing a short circuit.
