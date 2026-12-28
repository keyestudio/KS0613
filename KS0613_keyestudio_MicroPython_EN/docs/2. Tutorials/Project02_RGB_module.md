# Project 02: RGB Module

## Overview

The ambient lights at home change colors with the help of a small light that can change color. In this project, we use an RGB module (the R, G, and B signals are connected to GPIO17, 25, and 26, respectively). After the program runs, the lights turn on in the order red → green → blue, with each color staying on for 1 second. The program also prints colors and values such as `RED R=255 G=0 B=0`, so you can compare them with the PWM output of the three channels.

## Required Components

Before you start, tidy up your desk and straighten out the jumper wires so they do not get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable were already used in Lesson 1, so this project will not repeat how to use them. The focus is on connecting the new **RGB module** to the board and making it change color.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Type-C USB Cable](../media/12600028.jpg) | ![Jumper Wires](../media/10220007.jpg) | ![RGB Module](../media/KS6074.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×4 | RGB module ×1 |

**Component description**: The controller is an ESP32 PLUS development board; this project mainly uses the RGB module. For long periods of operation, we recommend adding an external power supply and connecting it to the controller.

⚠️ Note: The silkscreen positions on modules from different batches may vary slightly. Before wiring, check the labels on the back of the module and follow the markings on the actual component.

## Get to Know the Components

There is just one new component in this project: the **RGB module**. The white LED module in Lesson 1 can only emit one color, while the RGB module contains **three light-emitting chips**—one red, one green, and one blue—packaged inside the same small transparent LED. Each has its own control pin (R, G, or B), as well as a shared negative GND pin.

![KS6074 Pin Diagram](../media/KS6074_pinout.png)

The image above shows the RGB module's pin locations and names. You can see that the R, G, and B signal pins are next to one another, with GND as the last pin. Because the three channels are separate, we can turn on whichever color we want by activating that channel. If we turn on two channels together, their light will “mix” inside the LED to produce a new color.

The transparent cover over the small LED at the bottom of the module scatters light. It blends the light from the three chips together, so from the outside it looks like one LED changing color, rather than three small dots flashing.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | 3 PWM channels (R / G / B) |
| Color mixing method | Additive color mixing with three primary colors using PWM, each channel 0–255 |

The three signals must be connected to pins that support PWM (UNO: D3/D5/D6/D9/D10/D11).
## How It Works

![KS6074 Schematic](../media/KS6074.png)

The image above shows the module's equivalent internal circuit: the negative terminals of the three LEDs are connected together and wired to GND, while their positive terminals are connected separately to the R, G, and B pins.

This is what “common cathode” means—the shared terminal is connected to the negative side.

The key is PWM (Pulse Width Modulation).

The ESP32 pins do not output a voltage that is “half high and half low.” Instead, they switch back and forth between 3.3V and 0V at an extremely high speed.

In MicroPython, we use `duty()` to set the duty cycle. The range used in this project is 0–1023:
Write 0 → duty cycle 0%, the light is completely off
Write 512 → duty cycle about 50%, the light is half as bright
Write 1023 → duty cycle 100%, the light is at its brightest

In the program, we will write `r * 1023 // 255` to convert the usual brightness range of 0–255 to 0–1023. `//` means integer division, which gives an integer result and is exactly what `duty()` requires.

The ambient lights at home change colors with the help of a small light that can change color. In this project, we use an RGB module (the R, G, and B signals are connected to GPIO17, 25, and 26, respectively). After the program runs, the lights turn on in the order red → green → blue, with each color staying on for 1 second. The program also prints colors and values such as `RED R=255 G=0 B=0`, so you can compare them with the PWM output of the three channels.

If all three colors—red, green, and blue—light up with pure colors, this means all three PWM channels and the color-mixing logic are working properly. If one color does not light up, first check its corresponding signal wire. If the color looks off (for example, it looks orange when it should be red), the other two channels still have some brightness. Check whether their values in the program are 0.
## Wiring Instructions

The overall idea is simple: connect the R, G, and B wires to three pins on the development board that can output PWM, and connect GND to the board’s ground. **Disconnect the power before wiring**. Check everything after wiring, then plug in the USB cable.

| Module Pin | Development Board GPIO | Description |
| --- | --- | --- |
| R | GPIO17 | Red channel; write 0~255 in the program to control brightness |
| G | GPIO25 | Green channel; write 0~255 in the program to control brightness |
| B | GPIO26 | Blue channel; write 0~255 in the program to control brightness |
| GND (or “-”) | GND | Common ground; it must be connected, or none of the three channels will light up |

Why choose GPIO17, GPIO25, and GPIO26? These are all ordinary output pins that can be freely assigned to LEDC channels. They are not involved in boot configuration and will not affect program downloads. They are neither analog-input-only pins nor pins used by the built-in Flash, so they are a convenient choice for PWM output.

Wiring notes: GND must be connected. Do not connect to the 5V or 3.3V pin. Both ends of the jumper wires should be female connectors. Check your wiring after connecting it.

![Wiring diagram](../media/p02_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the RGB module light up red→green→blue in sequence, with each color on for 1 second, and prints the current color and the R/G/B values.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: rgb_led
# Function: RGB module lights red, green, blue in turn, 1s each
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

RED_PIN, GREEN_PIN, BLUE_PIN = 17, 25, 26

red = PWM(Pin(RED_PIN), freq=1000)
green = PWM(Pin(GREEN_PIN), freq=1000)
blue = PWM(Pin(BLUE_PIN), freq=1000)


def set_color(r, g, b):          # 0~255 -> 0~1023 duty
    red.duty(r * 1023 // 255)
    green.duty(g * 1023 // 255)
    blue.duty(b * 1023 // 255)


set_color(0, 0, 0)
while True:
    set_color(255, 0, 0)
    print("RED R=255 G=0 B=0")
    time.sleep_ms(1000)

    set_color(0, 255, 0)
    print("GREEN R=0 G=255 B=0")
    time.sleep_ms(1000)

    set_color(0, 0, 255)
    print("BLUE R=0 G=0 B=255")
    time.sleep_ms(1000)
```

## Code Explanation





This program makes the RGB module light up red→green→blue in sequence, with each color on for 1 second, and prints the current color and the R/G/B values.

**1. Import modules and initialize the three PWM channels**

```python
from machine import Pin, PWM
import time

RED_PIN, GREEN_PIN, BLUE_PIN = 17, 25, 26

red = PWM(Pin(RED_PIN), freq=1000)
green = PWM(Pin(GREEN_PIN), freq=1000)
blue = PWM(Pin(BLUE_PIN), freq=1000)
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the time module for delays and timing.
*   `RED_PIN, GREEN_PIN, BLUE_PIN = 17, 25, 26`: The RGB module’s R/G/B pins are connected to GPIO17, 25, and 26, respectively.
*   Three `PWM(..., freq=1000)`: Output PWM at 1000Hz and use the duty cycle to adjust the brightness of each channel.

**2. `set_color()`: Convert brightness from 0~255 to a duty cycle**

```python
def set_color(r, g, b):          # 0~255 -> 0~1023 duty
    red.duty(r * 1023 // 255)
    green.duty(g * 1023 // 255)
    blue.duty(b * 1023 // 255)


set_color(0, 0, 0)
```

*   `def set_color(r, g, b)`: Define the color adjustment function, with a parameter range of 0~255.
*   The three lines `duty(value * 1023 // 255)`: convert 0~255 to the ESP32’s 0~1023 duty-cycle range, setting the R, G, and B brightness in one go.
*   `set_color(0, 0, 0)`: Turn off the RGB light first to prevent it from lighting up accidentally when powered on.

**3. Main loop: red, green, and blue light up for 1 second each**

```python
while True:
    set_color(255, 0, 0)
    print("RED R=255 G=0 B=0")
    time.sleep_ms(1000)

    set_color(0, 255, 0)
    print("GREEN R=0 G=255 B=0")
    time.sleep_ms(1000)

    set_color(0, 0, 255)
    print("BLUE R=0 G=0 B=255")
    time.sleep_ms(1000)
```

*   `set_color(255, 0, 0)`: Light only the red channel. The following sections do the same for green `(0, 255, 0)` and blue `(0, 0, 255)`; each color stays on for 1 second, and the corresponding string is printed.

## Experiment Results
![Experiment results](../media/p02_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the code, the module lights up red, green, and blue in sequence, staying on each color for 1 second. After showing all three colors, it starts the cycle again. The Shell window prints `RED R=255 G=0 B=0`, `GREEN R=0 G=255 B=0`, and `BLUE R=0 G=0 B=255` at the same time, printing one line each time the color changes.

If all three colors—red, green, and blue—light up with pure colors, this means all three PWM channels and the color-mixing logic are working properly. If one color does not light up, first check its corresponding signal wire. If the color looks off (for example, it looks orange when it should be red), the other two channels still have some brightness. Check whether their values in the program are 0.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p02_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The module does not light up at all, but the serial port keeps printing normally**
Cause: Most often, the GND wire is not connected properly or is not pushed all the way in.
Solution: Disconnect the power and reconnect the GND wire.

**Problem: Only red lights up; green and blue never light up**
Cause: The signal wire for G or B is plugged into the wrong position.
Solution: Check each wire one by one against the wiring table.

**Problem: The color does not match what is printed—for example, the program says “red,” but the LED is blue**
Cause: The three signal wires are plugged in in the wrong order at the module end (R and B being swapped is most common).
Solution: Swap the R and B wires back.

Safety tip: Always unplug the Type-C cable to cut the power before connecting or changing any wires.
