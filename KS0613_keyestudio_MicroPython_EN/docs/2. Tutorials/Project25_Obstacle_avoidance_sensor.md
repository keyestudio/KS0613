# Project 25: Obstacle Avoidance Sensor

## Overview

The obstacle avoidance sensor can detect whether anything is blocking the way ahead. In this project, connect the signal pin of the obstacle avoidance sensor to GPIO33 and the white LED module to GPIO2. The program reads the sensor every 0.2 seconds and prints `S = value -> ...`; a LOW level of 0 means an obstacle has been detected, so the white LED module lights up and `Obstacle detected` is printed. When the reading is 1, the light turns off and `clear` is printed.

## Required Components

Before you get started, clear a space on your desk and lay out the items below in a row. We have used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in the previous twenty-odd lessons, so we will not go over them again here. There is just one newcomer in this project: the obstacle avoidance sensor. Like the buttons and touch modules we used before, it is an “input” device—it does not emit light or sound itself, but simply tells us what is happening around it.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Obstacle avoidance sensor](../media/KS6019.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Obstacle avoidance sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; this project mainly uses an obstacle avoidance sensor. For long-term operation, it is recommended that you add an external power supply and connect it to the development board. This project also uses the white LED module from Lesson 1 (connect the module's LED S pin to GPIO2).

(Identify the letters, not the positions)

## Get to Know the Components

![KS6019 pin diagram](../media/KS6019_pinout.png)

The picture above shows the pin diagram of the obstacle avoidance module used in this project. When you hold it in your hand, you will see three vertical male pins, usually labeled S, V, and G. S is the “speaking” pin: it tells the development board whether there is an object by using a HIGH or LOW level. V is the power input. G is the return ground wire. All three pins are essential: if you connect only S and not ground, the module will not work at all. Now look at the front of the module. There are two black components that look like little eyes: one is an infrared transmitter, and the other is an infrared receiver.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module Model | Obstacle Avoidance Sensor |
| Operating voltage | DC 3.3–5 V |
| Operating Current | 50 mA |
| Maximum Power | 0.3 W |
| Control signal | Digital quantity |
| Detection Distance | 2 – 40 cm (adjustable using the potentiometer on the board) |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

Infrared reflective type. The detection distance is significantly shorter for black/light-absorbing objects; readjust the threshold in strong light.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6019 Schematic](../media/KS6019.gif)

The schematic above shows the signal flow inside the module: infrared emission → reflection off an obstacle → infrared reception → comparator decision → output level.

The comparator chip on the module is like a referee: it compares this voltage with the threshold set by the potentiometer. As soon as the reflected light exceeds the threshold, it determines that there is an “obstacle” and the output immediately switches to the corresponding level; if the light falls below the threshold, it switches back.

This is why the same module can be used both for short-range obstacle avoidance and as a proximity switch at a greater distance.

A few physical limitations you need to know: First, infrared light is affected by strong light. Direct sunlight or an incandescent lamp pointed at the sensor can easily cause false triggers. Second, most infrared light passes straight through transparent objects (glass, mineral water bottles), so very little is reflected and they often cannot be detected. Third, black foam and black velvet absorb a lot of light, greatly reducing the detection distance.

Programming logic: What we need to do is very simple—read the HIGH/LOW level of the S pin every 200 milliseconds (`Pin.value()` returns 0 or 1): if the reading is 0, turn on the white LED module connected to GPIO2 and print `S = 0 -> Obstacle detected`; if the reading is 1, turn it off and print `S = 1 -> clear`, and use `print()` to send it to the serial monitor.

The obstacle avoidance sensor can detect whether anything is blocking the way ahead.

`sensor` (GPIO33) is set as an input to read the S pin of the obstacle avoidance module; `led` (GPIO2) is set as an output.
## Wiring Instructions

The overall idea is simple: S carries the signal, V supplies power, and G is ground, for a total of three wires. **Make the connections with the power off**, then plug in the USB cable when you are done.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (Signal) | GPIO33 | Digital input; use `sensor.value()` in the program to read it (a reading of 0 means there is an obstacle) |
| V (Positive Power) | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| G (Ground) | GND | A common ground is required; otherwise, the signal has no reference and the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Note: Following the wiring diagram, connect V to 5V in the POWER area, G to GND, and S directly to the GPIO; do not connect the signal pin to the power supply.

Refer to the wiring diagram below. Starting at the module end, count the wires one by one to the development board end and make sure all three wires match up before connecting USB.

![Wiring diagram](../media/p25_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the obstacle avoidance sensor (GPIO33): a LOW level (0) means an obstacle has been detected, so it turns on the white LED module (GPIO2) and prints Obstacle detected; otherwise, it turns it off and prints clear.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: obstacle_avoid
# Function: Obstacle detected lights the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Obstacle avoidance sensor ready!")
while True:
    state = sensor.value()
    if state == 0:                 # LOW = obstacle detected
        led.value(1)
        print("S = {} -> Obstacle detected".format(state))
    else:
        led.value(0)
        print("S = {} -> clear".format(state))
    time.sleep_ms(200)
```

## Code Explanation





This program reads the obstacle avoidance sensor (GPIO33): a LOW level (0) means an obstacle has been detected, so it turns on the white LED module (GPIO2) and prints Obstacle detected; otherwise, it turns it off and prints clear.

**1. Initialize the obstacle sensor input and LED**

```python
from machine import Pin
import time

sensor = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("Obstacle avoidance sensor ready!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `sensor` (GPIO33) is set as an input to read the obstacle avoidance module’s S pin; `led` (GPIO2) is set as an output.

**2. Main loop: LOW level means an obstacle is present**

```python
while True:
    state = sensor.value()
    if state == 0:                 # LOW = obstacle detected
        led.value(1)
        print("S = {} -> Obstacle detected".format(state))
    else:
        led.value(0)
        print("S = {} -> clear".format(state))
    time.sleep_ms(200)
```

*   `state = sensor.value()` reads the current level and checks every 0.2 seconds.
*   When the obstacle avoidance module detects an obstacle, it outputs 0: `led.value(1)` turns on and prints `Obstacle detected`; otherwise, `led.value(0)` turns off and prints `clear`.
*   `time.sleep_ms(200)`: refreshes every 0.2 seconds.

## Experiment Results
After the upload succeeds and the serial window is open (baud rate 115200), you should see the following:

1. **When the area ahead is clear**: The serial window prints one line of `S = 1 -> clear` every 0.2 seconds, and the white LED module connected to GPIO2 stays off.
2. **Slowly move your palm closer**: Point your palm directly at the pair of small black tubes on the module. Slowly move it closer from 20–30 centimeters away. At a certain distance, the reading suddenly changes to `S = 0 -> Obstacle detected`, and the small light **turns on**.
3. **Hold your palm still**: The light stays on, and the serial window continues to print `S = 0 -> Obstacle detected`.
4. **Move your palm away**: The light turns off immediately, and the serial window returns to `S = 1 -> clear`.

Tip: Light-colored objects with smooth surfaces are easier to “see,” while dark, fluffy, or rough-surfaced objects need to be closer to trigger a response.

> Check the obstacle status `S = 1 -> clear` / `S = 0 -> Obstacle detected` in the Shell at the bottom of Thonny.

![Thonny serial output](../media/p25_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: Nothing is in front of the sensor, but the serial monitor keeps printing `S = 0 -> Obstacle detected` and the indicator stays lit**
Cause: The sensitivity potentiometer is turned too far toward high sensitivity (the threshold is too low), or the sensor is pointed directly at a reflective desktop.
Solution: First tilt the sensor slightly upward. If it still gives false readings, use a small screwdriver to adjust the potentiometer slightly toward the less-sensitive direction.

**Problem: My palm is almost touching the sensor, but the indicator still does not light up, and there is no response in the serial monitor**
Cause: A wiring problem—the S pin is not connected to GPIO33, V is connected to a pin with no power, or G is loose and not sharing a common ground.
Solution: Disconnect the power first.

**Problem: The serial monitor window is blank, or it is full of unreadable garbled text**
Cause: The baud rate for serial monitoring is not set to 115200.
Solution: In Thonny, confirm that the bottom-right corner shows that it is connected and that the correct serial port is selected.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
