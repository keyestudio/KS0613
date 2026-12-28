# Project 07: Button Module

## Overview

A button is the most common input device. In this project, connect S on the button module to GPIO33 (enable the internal pull-up) and the white LED module to GPIO2: **each time you press the button, the LED state toggles and latches—press once to turn it on, then press again to turn it off; after you release the button, the state remains unchanged**; the serial port prints `LED ON` / `LED OFF`, `Press times:`, and the cumulative number of button presses each time a valid button press occurs.

## Required Components

Before you begin, clear your desk and straighten out the jumper wires so they don’t get tangled. In previous lessons, we have already used the ESP32 PLUS development board, jumper wires, and a Type-C USB cable, so we won’t repeat those basic instructions. There is only one real “new face” in this project: the button module. It turns the movement of your finger into an electrical signal that the development board can understand, making it the star of this project.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×6 |

| ![Button module](../media/KS6012.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Button module ×1 | White LED module (Lesson 1) ×1 |

**Component Description**: The development board is the ESP32 PLUS development board. This project mainly uses a button module and the white LED module from Lesson 1 (connect the module’s LED S pin to GPIO2). For long-term operation, we recommend adding an external power supply yourself and connecting it to the development board.

About library files: This project **does not require installing any additional libraries**. `machine` (for controlling pins) and `time` (for timing and delays), which are used in the code, are modules included with the MicroPython firmware. As long as MicroPython has been flashed to your ESP32 PLUS, you can write the code and run it directly. There is no library installation step at all in this project.

## Get to Know the Components

Pick up this button module, and you'll see a small blue-and-black circuit board with a square pushbutton soldered to it. The top of the button has a metal casing with a small round cap. Three pins extend from the edge of the board, labeled S, V, and G. Though it looks simple, it is actually made up of three parts:

- **A tactile pushbutton**: Press it and you'll hear a “click”; release it and it springs back automatically. That sound is the internal metal spring in action.
- **A pull-up resistor**: About 10kΩ, which gently “pulls” the S pin toward the power supply V, keeping it at a definite level when no one is pressing it.
- **A small circuit board with pin headers**: It holds the two components above in place and brings out the signal so you can connect jumper wires.

![KS6012 Pinout Diagram](../media/KS6012_pinout.png)

The image above shows the positions and names of the module’s three pins. Check them against the actual module before wiring: S is the signal line—do not connect it to the power supply; V is the power supply—do not connect it to GND.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital quantity |
| Trigger method | Conducts when pressed, disconnects when released |

The button has no hardware pull-up. It is recommended to use INPUT_PULLUP in the program or an external pull-up to avoid false triggering from a floating input.
## How It Works

Inside the module, one end of the button is connected to G (ground), and the other end is connected to S. S is also connected to V (3.3V) through a 10kΩ resistor.

Not pressed: S is connected only to 3.3V through the 10kΩ resistor. No current is drawn away, so S is at 3.3V, and the value read by the program is 1 (HIGH level).

Pressed: S is connected directly to G (0V) by a wire. Current flows from V through the 10kΩ resistor into G, pulling S down to 0V. The value read by the program is 0 (LOW level).

![KS6012 schematic](../media/KS6012.gif)

The image above shows a schematic of the button module’s internal circuitry: the button controls the connection, and the resistor sets the default level. Working together, they ensure that S has clean HIGH and LOW states.

In MicroPython, we use `Pin(33, Pin.IN, Pin.PULL_UP)` to set GPIO33 as a digital input and enable the internal pull-up, so we can read the HIGH or LOW level output by the module. This means “this pin is listening now, not shouting.”

The input pin has a very high internal resistance and draws almost no current from the outside, so it does not affect the module’s voltage.

Why is that pull-up resistor needed? Here’s an analogy: if nothing is connected to the S pin, it is like an antenna hanging in the air. When a hand gets close or the air becomes humid, the level can drift unpredictably. The program will read HIGH one moment and LOW the next, making it impossible to detect a “press.” The pull-up resistor gives the S pin a “default answer”: when nobody presses the button, it stays at a HIGH level.
## Wiring Instructions

The overall idea is simple: power the button module (connect V to 3V3 in the POWER section and G to GND), then connect signal pin S to a regular GPIO on the development board. We’ll use **GPIO33**. It is a general-purpose pin with no special startup function, making it easy to use as a digital input. Connect the white LED module (Course 1) as instructed in Course 1: connect S to GPIO2, V to 3V3, and G to GND. Before wiring, unplug the Type-C cable. It is safer to work with the development board powered off.

| Module Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO33 | The level changes with the button; the program reads the state here |
| V (power) | POWER section 3V3 | Connect to 3V3 (3.3V) in the POWER section as shown in the wiring diagram; this matches the GPIO level |
| G (ground) | GND | A common ground is required; otherwise, the level has no reference |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Note: As shown in the wiring diagram, connect V to 3V3 in the POWER section and G to GND, and connect S directly to GPIO. Do not connect to 5V.

Once you have finished checking the connections, plug in the Type-C USB cable. When the power indicator on the development board lights up, you can continue.

![Wiring diagram](../media/p07_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program detects the button (GPIO33, INPUT_PULLUP; reads 0 when pressed): each press toggles the state of the white LED module (GPIO2) and prints the LED state and cumulative number of button presses.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: button
# Function: Toggle the module LED on each press (press once ON, press again OFF)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

BUTTON_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
led = Pin(LED_PIN, Pin.OUT)

last_state = 1          # last button level: 1 = released, 0 = pressed
press_count = 0         # total presses
print("Button test start")
while True:
    state = button.value()
    if state == 0 and last_state == 1:       # pressed this round, released last round
        press_count += 1
        if press_count % 2 == 1:             # odd press -> ON, even press -> OFF
            led.value(1)
            print("LED ON")
        else:
            led.value(0)
            print("LED OFF")
        print("Press times:")
        print(press_count)
    last_state = state
    time.sleep_ms(20)
```

## Code Explanation





This program detects the button (GPIO33, internal pull-up; reads 0 when pressed): each press toggles the white LED module (GPIO2) and prints the LED state and cumulative count.

**1. Initialize the button, LED, and counter variables**

```python
from machine import Pin
import time

BUTTON_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2

button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
led = Pin(LED_PIN, Pin.OUT)

last_state = 1          # last button level: 1 = released, 0 = pressed
press_count = 0         # total presses
print("Button test start")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `BUTTON_PIN = 33` connects to the button; `LED_PIN = 2` connects to the white LED module.
*   `button` is set as an input with a pull-up: it reads 1 when not pressed and 0 when pressed and connected to ground.
*   `led` is set as an output to drive the white LED module.
*   `last_state = 1` stores the previous level (1 = released); `press_count = 0` counts the number of button presses.

**2. Main loop: detect the falling edge and toggle the LED**

```python
while True:
    state = button.value()
    if state == 0 and last_state == 1:       # pressed this round, released last round
        press_count += 1
        if press_count % 2 == 1:             # odd press -> ON, even press -> OFF
            led.value(1)
            print("LED ON")
        else:
            led.value(0)
            print("LED OFF")
        print("Press times:")
        print(press_count)
    last_state = state
    time.sleep_ms(20)
```

*   Read `state = button.value()` every 20 milliseconds to reduce the effect of bouncing.
*   Only when “the current reading is 0 and the previous reading was 1”—that is, at the moment the button is pressed—does `press_count += 1`; releasing the button does not count again.
*   On odd-numbered presses, `led.value(1)` turns the light on and prints `LED ON`; on even-numbered presses, `led.value(0)` turns the light off and prints `LED OFF`. Then it prints the cumulative count.
*   `last_state = state` updates the level record for comparison in the next loop.
*   `time.sleep_ms(20)`: a 20-millisecond sampling interval that also serves as simple debouncing.

## Experiment Results
![Experiment results](../media/p07_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the program, observe the results in the following order:

1. Right after powering on, before your finger touches the button, the LED on the white LED module connected to GPIO2 is **off**.
2. **Press the button once and release it**: the LED **turns on and stays on**. The Shell prints `Press times:`, the count `1`, and `LED ON` (in the actual photo, the 4th press corresponds to `Press times: 4` and `LED ON`).
3. **Press the button once more**: the LED **turns off and stays off**. The Shell prints `Press times:`, the count `2`, and `LED OFF` (in the actual photo, the 5th press corresponds to `Press times: 5` and `LED OFF`).
4. After that, the LED changes state once with each press, and the count increases by 1; holding the button down does not make it keep changing state.

The LED switches state once with each press and stays in that state after release. If the LED only flashes once and then turns off when you press the button, check whether `led.value(1)` / `led.value(0)` were placed inside the edge-detection check `if state == 0 and last_state == 1:`—the state must be updated in response to a button event.

![Thonny serial output](../media/p07_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: `Press times:` keeps appearing in the serial output, and the LED behaves erratically even though I haven't touched it**
Cause: The S wire has a poor connection, or a jumper wire is loose, causing the level to fluctuate between HIGH and LOW.
Solution: Disconnect the power, then firmly reconnect the three jumper wires. Make sure the module's V is connected to V and G is connected to GND.

**Problem: I press the button, but nothing at all happens on the screen**
Cause: Most commonly, S is connected to 3.3V or GND on the development board, or the module and board do not share a common ground.
Solution: Check the wiring table—the module's S must be connected to GPIO33, and G must be connected to GND.

**Problem: `Press times:` increases by several counts with a single button press**
Cause: The button's mechanical contacts may bounce at the moment of pressing or releasing. A poor connection may cause several falling edges to be detected.
Solution: Disconnect the power and firmly reconnect the S wire. The program already uses `time.sleep_ms(20)` each cycle for simple debouncing. If the count still jumps repeatedly, increase that delay to `time.sleep_ms(50)` and try again.

Safety note: Always unplug the Type-C USB cable before wiring or changing wires. Work with the power disconnected.
