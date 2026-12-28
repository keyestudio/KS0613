# Project 05: Active Buzzer Module

## Overview

Doorbells and microwave oven alerts all rely on buzzers. In this project, we use an active buzzer module (signal pin connected to GPIO25) as a small speaker: the program makes it beep three times, with each beep lasting 0.3 seconds and a 0.3-second interval between beeps. After the three beeps, it stays silent for 2 seconds, then repeats the next round; the serial port prints `Beep 1/2/3` and `Pause 2s` in sequence.

## Required Components

Before you begin, clear your desk and straighten out the jumper wires so they do not get tangled. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used repeatedly in the first four lessons, so this project will not explain their basic use again. The new component you will work with in this project is the active buzzer module. It only uses three wires, making it the simplest to connect, but experiencing the “rhythm” of its sound is the key focus of this project.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![Jumper wires](../media/10220007.jpg) | ![Active buzzer module](../media/KS6010.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×3 | Active buzzer module ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; the main component used in this project is the active buzzer module. For extended operation, it is recommended that you add an external power supply and connect it to the controller board.

One more thing: MicroPython's machine module is built into the firmware. This project does not require installing any additional libraries; you can use it by importing it directly.

## Get to Know the Components

Pick up this little module, and you will notice that it is a little “thicker” than the modules in the previous lessons. There is a black cylinder on the front, with a small hole at the top. The sound comes out of that hole. Three male pins extend from the bottom of the module, with the letters S, V, and G printed beside them—this is the standard labeling method for KEYES modules. The three letters mean:

- **S (Signal)**: Signal pin, connected to a GPIO on the controller board. We use it to decide whether it “beeps” or “does not beep.”
- **V (Voltage)**: Power pin, connected to V to supply power to the module.
- **G (Ground)**: Ground pin, connected to GND. The current must return here to complete the circuit.

![KS6010 pinout diagram](../media/KS6010_pinout.png)

The diagram above shows the module pinout. The positions of S/V/G correspond exactly to the labels printed on the back of the module. Before inserting the wires, check the actual labels on the module rather than relying on memory. There is another key concept to understand: buzzers are divided into two types, “active” and “passive.” Active does not mean that it has its own battery. It means that an oscillator circuit is already built into it. You only need to power it, and the circuit inside will “keep the beat” at a fixed frequency; the diaphragm vibrates along with it, producing sound. So in the program, we only need to do one thing: supply it with a HIGH or LOW level.

### Technical Specifications

| Parameter | Value |
| --- | --- |
## How It Works

![Schematic](../media/p05_schematic.gif)
To understand why it can “beep by itself,” let's take a look inside.

The core of a buzzer is a piezoelectric ceramic disk, or a small electromagnetic coil and a metal diaphragm.

The diagram above shows the internal structure taken apart: externally, you only need to provide “power” and a “signal indicating whether it should operate.” The oscillation and sound generation actually take place inside the module.

Operating voltage 3.3V~5V: The HIGH-level output of the ESP32 PLUS GPIO is 3.3V, which is within this range, so it can be driven directly without additional level shifting.

Triggered by a HIGH level: S pin = 3.3V means it beeps; S pin = 0V means it stops. This means that writing `buzzer.value(1)` in our program makes it beep, and `buzzer.value(0)` makes it stop.

`Pin(25, Pin.OUT)`: Configure GPIO25 as an output. ESP32 pins are not outputs by default; you must “declare” this first so it knows to send voltage out.

`buzzer.value(1)` / `buzzer.value(0)`: Write a HIGH/LOW level to the pin. Note that ESP32 GPIO uses 3.3V logic, not 5V.

Doorbells and microwave oven alerts all rely on buzzers. In this project, we use an active buzzer module (signal pin connected to GPIO25) as a small speaker: the program makes it beep three times, with each beep lasting 0.3 seconds and a 0.3-second interval between beeps. After the three beeps, it stays silent for 2 seconds, then repeats the next round; the serial port prints `Beep 1/2/3` and `Pause 2s` in sequence.

The entire cycle takes about 3.8 seconds: three beeps plus the intervals add up to 1.8 seconds, followed by 2 seconds of silence. The sound should be crisp and steady—not intermittent, and not one continuous long beep.
## Wiring Instructions

The overall process is simple: disconnect the power → use one female-to-female jumper wire to connect the module's S, V, and G to GPIO25, V (5V), and GND on the development board, respectively → check everything → then connect the USB cable to power it on. **Always disconnect the power before wiring**; plugging or unplugging while powered can easily cause a momentary short between the S and V wires.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO25 | Sounds when the program outputs a HIGH level and stops when it outputs a LOW level |
| V (positive power) | V | Use V (5V) for power (the V pin in the DIGITAL area) |
| G (ground) | GND | It must share a ground with the development board; otherwise, the circuit will not work |

GPIO25 is chosen because it is a regular digital pin that can output HIGH and LOW levels and is not a boot configuration pin. GPIO34~GPIO39 can only be used as inputs, not outputs; even if the program is written correctly, the buzzer will not sound if S is connected to one of those pins. Connect V to V; the module works with 3.3V~5V. Be careful not to connect 5V to a GPIO pin.

⚠️ Before powering on, check the table again: **connect S to GPIO25, V to V (5V) in the DIGITAL area, and G to GND**. Do not leave any of the three wires disconnected. After confirming everything is correct, connect the Type-C USB cable.

![Wiring diagram](../media/p05_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the active buzzer beep three times (0.3 seconds per beep, with 0.3-second intervals), then stays silent for 2 seconds, repeating continuously.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: active_buzzer
# Function: Beeps three times, then pauses 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

BUZZER_PIN = 25

buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)

while True:
    for i in range(3):
        buzzer.value(1)
        print("Beep", i + 1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(300)
    print("Pause 2s")
    time.sleep(2)
```

## Code Explanation





This program makes the active buzzer beep three times (0.3 seconds per beep, with 0.3-second intervals), then stays silent for 2 seconds, repeating continuously.

**1. Initialize the buzzer and turn it off first**

```python
from machine import Pin
import time

BUZZER_PIN = 25

buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `BUZZER_PIN = 25`: Connect the buzzer's S pin to GPIO25.
*   `buzzer`: Set GPIO25 as an output to control the active buzzer on and off.
*   At startup, use `buzzer.value(0)` to turn off the buzzer; also use it to mute the buzzer after each beep in the loop.

**2. Main loop: beep three times, then stop for 2 seconds**

```python
while True:
    for i in range(3):
        buzzer.value(1)
        print("Beep", i + 1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(300)
    print("Pause 2s")
    time.sleep(2)
```

*   `for i in range(3)` repeats 3 times: each time, `buzzer.value(1)` turns the buzzer on and prints the `Beep` count, then beeps for 0.3 seconds and stops for 0.3 seconds.
*   `time.sleep_ms(300)`: Beep for 0.3 seconds, then stop for 0.3 seconds to create three short, crisp beeps.
*   After the three beeps, print `Pause 2s`, then `time.sleep(2)` stays silent for 2 seconds before starting the next round.

## Experiment Results
After uploading the program, you should hear the buzzer make three short beeps: “beep—beep—beep—”. Each beep lasts about 0.3 seconds, with a 0.3-second pause between beeps, giving it a steady rhythm. After the three beeps, it stays silent for about 2 seconds, then beeps three times again, repeating continuously.

The entire cycle takes about 3.8 seconds: three beeps plus the intervals add up to 1.8 seconds, followed by 2 seconds of silence. The sound should be crisp and steady—not intermittent, and not one continuous long beep.

If the sound is continuous or there is no sound at all, don't worry. Check each item in the next section on common problems.

The Thonny Shell window will print `Beep 1`, `Beep 2`, `Beep 3`, `Pause 2s` repeatedly in sync with the rhythm.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p05_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The program is running and text is printing on the screen, but the buzzer makes no sound at all.**
Cause: The wires are connected to the wrong pins.
Solution: Disconnect the power first.

**Problem: The sound is a continuous “buzz——”; you can't hear a “beep, beep” rhythm.**
Cause: The program only turns it on and doesn't turn it off.
Solution: Check that each cycle in the loop contains these steps in pairs: `buzzer.value(1)` → `print("Beep ...")` → `time.sleep_ms(300)` → `buzzer.value(0)` → `time.sleep_ms(300)`. After the three rounds, it should also print `Pause 2s` and `time.sleep(2)`.

**Problem: Running the program produces the error `NameError: name 'sleep_ms' isn't defined`.**
Cause: `sleep_ms()` belongs to the `time` module.
Solution: Change all instances of `sleep_ms(...)` to `time.sleep_ms(...)`.

Safety tip: Keep the USB cable unplugged throughout the wiring process; after wiring, check everything before powering on.
