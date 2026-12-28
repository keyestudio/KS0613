# Project 31: PIR Motion Sensor

## Overview

Automatic doors in shopping malls use PIR motion sensors to detect people approaching. In this project, connect the signal pin of the PIR sensor module to GPIO33 and the white LED module to GPIO2: after power-up, allow a 30-second warm-up period (print `PIR warming up 30s...`), then print `Warm-up done. Start monitoring.`. After that, check every 0.1 seconds. When motion is detected (HIGH level), turn on the white LED module and print `>>> Motion detected!`; otherwise, turn it off and print `No motion`.

## Required Components

Before you begin, clear your desk, leaving only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used many times in previous lessons, so we won’t introduce them again here. There’s only one new item for this project: a PIR motion sensor module. It has a small white hemispherical “cap” on the front, a small circuit board underneath, and three pins extending from the edge of the board.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![PIR motion sensor module](../media/KS6018.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| PIR motion sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The main control board is an ESP32 PLUS development board; this project mainly uses a PIR motion sensor module. For extended operation, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Lesson 1 (connect the module LED’s S pin to GPIO2).

## Get to Know the Components

![KS6018 Pinout Diagram](../media/KS6018_pinout.png)

When you get the module, don't rush to power it up. Take a close look at the silkscreen next to these three pins: G is ground and connects to GND on the development board. V is power; for this project, connect it to V on the development board. S is the signal and connects to GPIO33 on the development board. The lens surface is divided into many small segments. As a person walks around, their arms and legs move between the segments, and the sensor continuously detects changes in brightness. This is the key to how it can tell that “someone is moving.” The control marked Sx adjusts sensitivity, which is the detection distance; turn it fully clockwise for the greatest distance. L means non-retriggerable: after one trigger, it waits for a fixed delay.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | PIR human body infrared sensor |
| Operating voltage | DC 5 – 15 V |
| Quiescent current | < 50 µA |
| Control signal | Digital quantity |
| Maximum detection distance | 7 m |
| Sensing angle | < 100° |
| Trigger mode | L non-retriggerable / H retriggerable (selectable with jumper) |
| Operating Temperature | −10 ℃ ~ +50 ℃ |

**A supply voltage of ≥4.5 V is required for stable operation**. 3.3 V mainboards (micro:bit / Foxbit) may not trigger; a separate 5 V power supply is required. Initialization takes about 30–60 s after power-up.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

The module's core is a pyroelectric ceramic element, commonly lithium tantalate.

![KS6018 Schematic](../media/KS6018.gif)

The schematic above shows this signal path: human infrared radiation → focused by the Fresnel lens → temperature change in the pyroelectric element → a weak electrical charge is generated → the onboard processing chip amplifies and evaluates it → HIGH output.

So this sensor detects “a person moving,” not “a person being present.”

So there is also a dedicated processing chip on the module (a common model is BISS0001). It is responsible for three things: amplifying the weak signal several thousand times, filtering out interference caused by power supply fluctuations and temperature drift, and outputting clean HIGH/LOW levels according to the set delay.

So the signal we read from the S pin is already the “conclusion” processed for us by the chip: HIGH means “I determine that someone is moving,” and LOW means “no one is.”

`pir.value()` returning 1 means the pin is at a HIGH level (about 3.3V), and returning 0 means it is at a LOW level (about 0V).

When powered on, the program first prints `PIR warming up 30s...` and waits 30 seconds (corresponding to the module’s warm-up time), then prints `Warm-up done. Start monitoring.`. After that, it reads the S pin every 100 milliseconds: if it reads 1, it lights the white LED module connected to GPIO2 and prints `>>> Motion detected!`; if it reads 0, it turns the LED off and prints `No motion`.

Automatic doors in shopping malls use human infrared sensors to detect when someone approaches.

`pir` (GPIO33) reads the S pin of the human infrared module; `led` (GPIO2) is set as an output.

`time.sleep_ms(100)`: Poll once every 0.1 seconds.
## Wiring Instructions

With the power off, make the connections according to the table below. Check each wire carefully before powering on.

| PIR Sensor Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO33 | Digital input; reads HIGH/LOW levels; the code also uses 32 |
| V (Positive Power) | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram |
| G (ground) | GND | Must share a common ground; otherwise, the signal has no reference and readings will be erratic |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

![Wiring diagram](../media/p31_wiring.png)

The output level on the module's S pin depends on its supply voltage. ESP32 GPIO pins use 3.3V logic, so measure the voltage before connecting it to a GPIO and make sure it does not exceed 3.3V. Add a voltage divider if necessary. After wiring, first say this to yourself: signal to pin 32, power to 5V, ground to GND.

## Example Program
This program lets the PIR sensor (GPIO33) warm up for 30 seconds. After that, when it detects a person (HIGH level), it turns on the white LED module (GPIO2) and prints >>> Motion detected!; otherwise, it turns the LED off and prints No motion.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: pir
# Function: PIR warm-up 30s, then LED on when motion detected
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

pir = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("PIR warming up 30s...")
time.sleep(30)
print("Warm-up done. Start monitoring.")

while True:
    if pir.value() == 1:
        led.value(1)
        print(">>> Motion detected!")
    else:
        led.value(0)
        print("No motion")
    time.sleep_ms(100)
```

## Code Explanation





This program lets the PIR sensor (GPIO33) warm up for 30 seconds. After that, when it detects a person (HIGH level), it turns on the white LED module (GPIO2) and prints >>> Motion detected!; otherwise, it turns the LED off and prints No motion.

**1. Initialize the PIR sensor and LED, then warm up for 30 seconds**

```python
from machine import Pin
import time

pir = Pin(33, Pin.IN)
led = Pin(2, Pin.OUT)  # course 1 white LED module (module LED), S -> GPIO2

print("PIR warming up 30s...")
time.sleep(30)
print("Warm-up done. Start monitoring.")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `pir` (GPIO33) reads the S pin of the PIR module; `led` (GPIO2) is set as an output.
*   Print the warm-up prompts in sequence, then `time.sleep(30)` wait for 30 seconds so the PIR can complete its internal calibration, and then print `Warm-up done. Start monitoring.`.

**2. Main loop: Turn on the light when a person is detected**

```python
while True:
    if pir.value() == 1:
        led.value(1)
        print(">>> Motion detected!")
    else:
        led.value(0)
        print("No motion")
    time.sleep_ms(100)
```

*   When a person is detected, the PIR outputs 1: `led.value(1)` turns on and prints `>>> Motion detected!`; otherwise, `led.value(0)` turns off and prints `No motion`.
*   `print(">>> Motion detected!")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `print("No motion")`: Print a prompt in the Shell at the bottom of Thonny to make it easy to check the program's progress.
*   `time.sleep_ms(100)`: Poll once every 0.1 seconds.

## Experiment Results
![Experiment Results](../media/p31_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After uploading the program, open the **Shell** window at the bottom of Thonny and set the baud rate in the lower-right corner to **115200**.

1. **First, you will see `PIR warming up 30s...`**, followed by about 30 seconds with no new serial output—this is the module warming up. False triggers may occur during this time; this is normal, so do not test it yet.
2. **After warm-up**, the serial output prints `Warm-up done. Start monitoring.`, then prints one line of `No motion` every 0.1 seconds (in the actual recording, `>>> Motion detected!` and `No motion` appear alternately), while the white LED module on GPIO2 stays off.
3. **Hold your hand 20–30 cm in front of the sensor and wave it once**: the small light on the module turns on first, the white LED module on GPIO2 also lights up, and the serial output changes to `>>> Motion detected!`.
4. **Stop moving your hand**: because of the delay knob setting on the module, the signal will remain active for a few seconds to a few dozen seconds, and only then return to `No motion`, at which point the small light turns off.
5. Wave your hand repeatedly, and this group of text will appear repeatedly on the screen as the small light turns on and off. The serial output, the white LED module, and the small light on the module all respond in sync.

![Thonny Serial Output](../media/p31_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The program keeps printing `No motion`, and waving your hand in front of the module has no effect**
Cause: The wires are connected to the wrong positions.
Solution: Disconnect the power first.

**Problem: `>>> Motion detected!` prints as soon as the power is turned on, even though there is no one nearby**
Cause: This is a typical warm-up-period behavior (the output is unstable just after the module is powered on).
Solution: The program already waits 30 seconds for warm-up at the beginning. When first powering it on, move out of the sensor's field of view and test after `Warm-up done. Start monitoring.` is printed.

**Problem: Someone has been gone for a long time, but `>>> Motion detected!` keeps printing**
Cause: The Tx delay potentiometer has been turned close to the maximum setting.
Solution: Use a small screwdriver to turn the Tx potentiometer counterclockwise a little.

Safety tip: Before changing any wiring, unplug the USB cable to cut the power.
