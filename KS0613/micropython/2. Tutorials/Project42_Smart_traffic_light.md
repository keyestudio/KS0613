# Project 42: Smart Traffic Light

## Overview

The smart traffic light at an intersection switches automatically with a countdown. This project uses a traffic light module (red GPIO26, yellow GPIO25, green GPIO17), a button (GPIO33), and a 4-digit seven-segment display (CLK GPIO22, DIO GPIO21): cycle through red for 5 seconds → green for 5 seconds → yellow for 2 seconds. The seven-segment display and serial port update the remaining seconds every second; pressing the button at any time immediately switches to the next state and prints `Button -> next state`.

## Required Components

Before you start, clear your desk and leave out only the items needed for this project. Straighten the jumper wires so they don’t get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in the previous dozens of lessons. This project **combines three components into a small system**: the traffic light module provides the “lights,” the button module is “pressed,” and the 4-digit seven-segment display “reports the count.” The equipment list is as follows:

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×12 | Type-C USB cable ×1 |
| ![Traffic light module](../media/KS6008.jpg) | ![Button module](../media/KS6012.jpg) | ![4-digit seven-segment display module](../media/KS6060.jpg) |
| Traffic light module ×1 | Button module ×1 | 4-digit seven-segment display module ×1 |

**Component description**: The main controller board is an ESP32 PLUS development board. This project mainly uses the traffic light module, button module, and 4-digit seven-segment display module. For long-term operation, we recommend adding an external power supply and connecting it to the main controller board. (Either male-to-female or female-to-female jumper wires will work.)

The key specifications of the three components are listed together below. Take two minutes to look them over before wiring; if you run into problems later, you’ll be able to check them yourself:

| Parameter | Traffic light module | Button module | 4-digit seven-segment display |
|---|---|---|---|
| Operating voltage | 3.3V ~ 5V | 3.3V ~ 5V | 3.3V ~ 5V (it will be slightly dimmer at 3.3V) |
| Interface type | 3 digital level inputs | 1 digital level output | Two-wire serial (CLK + DIO) |
| Pin definitions | V, G, R, Y, G (the second G is the green light signal) | S signal, V power, G ground | V power, G ground, CLK clock, DIO data |
| Measurement/display range | Three light colors: red, yellow, and green | Two states: pressed/released | 4-digit numbers 0000 ~ 9999 |
| Resolution/accuracy | None (on/off) | None (on/off) | 1 second (used for the countdown) |
| Additional notes | Some batches are labeled G/V/R/Y/G; the first pin is ground and the second pin is power | The board has a built-in pull-up resistor; the default level is high, and it goes low when pressed | The chip has 8 built-in brightness levels |

## How It Works

![Traffic light module schematic](../media/KS6008.gif)

![Button Module Principle](../media/KS6012.gif)

The program uses three variables to remember “which light is on now and how many seconds are left”: `state` (0 red, 1 green, 2 yellow), `remaining` (countdown seconds), and `last_tick` (the time of the last second decrement).

- Every 1 second (`time.ticks_diff(time.ticks_ms(), last_tick) >= 1000`, or 1000 milliseconds), the countdown decreases by 1, and the remaining seconds are printed to the serial port and displayed on the 4-digit seven-segment display.
- When the countdown reaches 0, switch to the next state (red light → green light → yellow light → red light): the red and green lights each stay on for 5 seconds, and the yellow light for 2 seconds.
- Pressing the button (GPIO33 reads 0) also immediately switches to the next state, prints `Button -> next state`, and then pauses for 300 milliseconds to prevent repeated presses.
- At the start of each cycle, all three lights are set LOW on GPIO26 / 25 / 17, and then the light corresponding to the current state is turned on.

Note that the order is **red → green → yellow**, unlike the common “red-yellow-green” order: in this program, the state order is state 0=red, 1=green, 2=yellow.

The seven-segment display uses TM1650 two-wire serial control (the same module as in Project 09), with CLK connected to GPIO22 and DIO connected to GPIO21. In the program, first upload `lib/tm1650.py` to the development board, then use the `display.show(value)` function from the `tm1650` library to display the remaining seconds directly.

The smart traffic light at an intersection switches automatically with a countdown. This project uses a traffic light module (red GPIO26, yellow GPIO25, green GPIO17), a button (GPIO33), and a 4-digit seven-segment display (CLK GPIO22, DIO GPIO21): cycle through red for 5 seconds → green for 5 seconds → yellow for 2 seconds. The seven-segment display and serial port update the remaining seconds every second; pressing the button at any time immediately switches to the next state and prints `Button -> next state`.

The three lights cycle in sequence, the seven-segment display counts down in sync, and the button can switch them manually.
## Wiring Instructions

With the power off, connect the wires according to the table below. Do not connect signal pins to the power supply.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Traffic light module V (power) | V | Connect to V (5V) (the DIGITAL V pin) |
| Traffic light module R (red light signal) | GPIO26 | Red light turns on when output is HIGH |
| Traffic light module Y (yellow light signal) | GPIO25 | Yellow light turns on when output is HIGH |
| Traffic light module G (green light signal) | GPIO17 | Green light turns on when output is HIGH |
| Traffic light module GND (common ground) | GND | The circuits for all three lights use this ground; it must be connected |
| Button module S (signal) | GPIO33 | Digital input; the program enables the internal pull-up |
| Button module V (power) | 5V in the POWER section | Connect to 5V (5V) in the POWER section as shown in the wiring diagram |
| Button module G (ground) | GND | Must share a common ground with the development board |
| Seven-segment display module V (power) | V | Connect to V (5V) (the BUS I2C V pin) |
| Seven-segment display module G (ground) | GND | Must share a common ground with the development board |
| Seven-segment display module DIO (data) | GPIO21 | Connect to BUS I2C SDA; the TM1650 extension uses the default I2C pins |
| Seven-segment display module CLK (clock) | GPIO22 | Connect to BUS I2C SCL; the TM1650 extension uses the default I2C pins |

Do not connect the three traffic light signal wires to GPIO34/35/36/39; do not reverse the seven-segment display CLK and DIO connections.

![Wiring Diagram](../media/p42_wiring.png)

The figure shows an example of the actual wiring. When connecting the wires, follow the labels on the modules and the wiring table in this article. In the figure, the seven-segment display DIO is connected to BUS I2C SDA (GPIO21), and CLK is connected to SCL (GPIO22); the traffic light V is connected to 5V, and the button V is connected to 5V, matching the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p42_flowchart.png)

**Flow summary**: The infinite loop handles three jobs at once: (1) every full second it decrements the countdown and at 0 switches to the next state automatically (yellow lasts only 2 s); (2) a button press switches state at once and waits 300 ms to debounce; (3) every round it lights the LED for the current state and refreshes the countdown display.

## Example Program
This program implements intelligent traffic lights (red GPIO26, yellow GPIO25, green GPIO17): red for 5 seconds → green for 5 seconds → yellow for 2 seconds, repeating. The 4-digit seven-segment display (CLK GPIO22, DIO GPIO21) counts down, and the remaining seconds are printed to the serial port every second; pressing the button (GPIO33) immediately switches to the next state.

> Before running, upload `lib/tm1650.py` to the development board’s root directory. If you don’t know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: smart_traffic
# Function: Traffic light state machine with countdown display and next-state button
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
from tm1650 import TM1650
import time

RED_PIN, YELLOW_PIN, GREEN_PIN = 26, 25, 17
KEY_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

red = Pin(RED_PIN, Pin.OUT)
yellow = Pin(YELLOW_PIN, Pin.OUT)
green = Pin(GREEN_PIN, Pin.OUT)
key = Pin(KEY_PIN, Pin.IN, Pin.PULL_UP)
display = TM1650(CLK_PIN, DIO_PIN)

# state: 0 = red, 1 = green, 2 = yellow
state = 0
remaining = 5
last_tick = time.ticks_ms()

def next_state():
    global state, remaining, last_tick
    state = (state + 1) % 3
    remaining = 5
    if state == 2:
        remaining = 2
    last_tick = time.ticks_ms()

print("Smart traffic light ready")
while True:
    if time.ticks_diff(time.ticks_ms(), last_tick) >= 1000:
        last_tick = time.ticks_ms()
        remaining -= 1
        if remaining < 1:
            state = (state + 1) % 3
            remaining = 5
            if state == 2:
                remaining = 2
        print(remaining)

    if key.value() == 0:
        next_state()
        print("Button -> next state")
        time.sleep_ms(300)

    red.value(0)
    yellow.value(0)
    green.value(0)
    if state == 0:
        red.value(1)
    elif state == 1:
        green.value(1)
    else:
        yellow.value(1)
    display.show(remaining)
    time.sleep_ms(20)
```

## Code Explanation





This program implements intelligent traffic lights (red GPIO26, yellow GPIO25, green GPIO17): red for 5 seconds → green for 5 seconds → yellow for 2 seconds, repeating. The 4-digit seven-segment display (CLK GPIO22, DIO GPIO21) counts down, and the remaining seconds are printed to the serial interface every second; the button (GPIO33) immediately switches to the next state.

**1. Initialize the three-color lights, button, and seven-segment display**

```python
from machine import Pin
from tm1650 import TM1650
import time

RED_PIN, YELLOW_PIN, GREEN_PIN = 26, 25, 17
KEY_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

red = Pin(RED_PIN, Pin.OUT)
yellow = Pin(YELLOW_PIN, Pin.OUT)
green = Pin(GREEN_PIN, Pin.OUT)
key = Pin(KEY_PIN, Pin.IN, Pin.PULL_UP)
display = TM1650(CLK_PIN, DIO_PIN)

# state: 0 = red, 1 = green, 2 = yellow
state = 0
remaining = 5
last_tick = time.ticks_ms()
```

*   Import Pin: controls the pin level.
*   Import the TM1650 driver to control the 4-digit seven-segment display.
*   Import the time module for delays and timing.
*   Red/yellow/green lights are connected to GPIO26, 25, and 17, respectively; `KEY_PIN = 33` is connected to the button; `CLK_PIN, DIO_PIN = 22, 21` is connected to the seven-segment display (BUS I2C SCL/SDA).
*   Set the three lights as outputs; `key` is a pull-up input (reads 0 when pressed); `display` is a TM1650 object.
*   `state`: 0=red, 1=green, 2=yellow; the initial state is red for 5 seconds. `last_tick` records the time of the last second tick.

**2. `next_state()`: Switch to the next light color and reset the timer**

```python
def next_state():
    global state, remaining, last_tick
    state = (state + 1) % 3
    remaining = 5
    if state == 2:
        remaining = 2
    last_tick = time.ticks_ms()

print("Smart traffic light ready")
```

*   `next_state()` increments `state` cyclically by 1 and resets the countdown (2 seconds for the yellow light, 5 seconds for the others), then refreshes the timer start time.

**3. Main loop: countdown, button state change, and light refresh**

```python
while True:
    if time.ticks_diff(time.ticks_ms(), last_tick) >= 1000:
        last_tick = time.ticks_ms()
        remaining -= 1
        if remaining < 1:
            state = (state + 1) % 3
            remaining = 5
            if state == 2:
                remaining = 2
        print(remaining)

    if key.value() == 0:
        next_state()
        print("Button -> next state")
        time.sleep_ms(300)

    red.value(0)
    yellow.value(0)
    green.value(0)
    if state == 0:
        red.value(1)
    elif state == 1:
        green.value(1)
    else:
        yellow.value(1)
    display.show(remaining)
    time.sleep_ms(20)
```

*   Every time 1 second has elapsed, `remaining -= 1`; when the countdown reaches 0, automatically switch to the next state and print the remaining seconds.
*   When the button is pressed (reads 0), immediately `next_state()` and print a prompt, then delay 300ms for debouncing.
*   First turn off all three lights, then press `state` to light only the corresponding light, and `display.show(remaining)` display the countdown.
*   `red.value(1)`: Output HIGH, start/light the red light
*   `green.value(1)`: Output HIGH, start/light the green light
*   `yellow.value(1)`: Output HIGH, start/light the yellow light
*   `time.sleep_ms(20)`: Refresh the lights and display every 20 milliseconds.

## Experiment Results
![Experiment Results](../media/p42_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. After power-on, the red light turns on, and the seven-segment display shows `5`, decreasing by 1 each second.
2. After 5 seconds, it switches to the green light, and the seven-segment display starts counting down from `5` again.
3. After the green light ends, the yellow light turns on for 2 seconds, and the seven-segment display shows `2`, `1`.
4. After the yellow light ends, it returns to the red light and repeats the cycle.
5. Press the button at any time to immediately switch to the next light and restart the countdown. The serial port prints the current remaining seconds once per second; when the button switches the light, it prints `Button -> next state`.

The three lights cycle in sequence, the seven-segment display counts down in sync, and the button can switch them manually.

> The remaining seconds and button prompt `Button -> next state` are printed in the Shell below Thonny.

![Thonny Serial Output](../media/p42_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The seven-segment display does not light up at all, or shows garbled characters, or only some digits light up**
Cause: CLK and DIO are connected in reverse.
Solution: Unplug and reconnect each of the four wires to the seven-segment display.

**Problem: Pressing the button has no effect, or the numbers on the display keep counting down and cannot be stopped by pressing the button**
Cause: The button module's S pin is not connected to GPIO33, or the button's V/G pins are not connected properly.
Solution: With the power off, check the button connections: S→GPIO33, V→V, G→GND. When the button is pressed, the program should immediately print `Button -> next state`, and the seven-segment display should show 5 again (the yellow light displays 2).

**Problem: As soon as the board is connected to USB, it keeps restarting, or one of the lights becomes hot to the touch**
Cause: The power supply is connected incorrectly.
Solution: **Unplug the USB immediately**.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
