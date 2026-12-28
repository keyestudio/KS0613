# Project 44: Rain Detector

## Overview

Before going out, you can ask the ESP32 PLUS to check whether you need to bring an umbrella. In this project, connect the steam sensor to GPIO34 and the active buzzer to GPIO25. The program continuously prints the steam sensor's raw value. When the raw value is ≥ 610 (that is, `raw // 10 > 60`), rain is detected, `>>> RAIN DETECTED` is printed, and the buzzer sounds for 0.3 seconds and pauses for 0.2 seconds. Without an alarm, each loop has a 50 ms delay; during an alarm, each loop has a 550 ms delay (300 + 200 + 50 ms). The continuous-alarm stop interval is 250 ms. All these times exclude the time taken to read and print. The buzzer remains silent when the sensing surface is dry.

## Required Components

Before you begin, tidy up your desk and move aside anything you do not need. You have already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable many times in the previous few dozen lessons. This project focuses on combining two components “into a small system”: the steam sensor “senses rain,” and the active buzzer module “calls out to people.”

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×6 |

| ![Steam sensor](../media/KS6048.jpg) | ![Active buzzer module](../media/KS6010.jpg) |
| :---: | :---: |
| Steam sensor ×1 | Active buzzer module ×1 |

**Component notes**: The controller board is the ESP32 PLUS development board. This project mainly uses a steam sensor and an active buzzer module. For long-term operation, we recommend adding an external power supply connected to the controller board.

Key parameters (refer to the markings on your actual components):

| Parameter | Steam Sensor | Active Buzzer |
|---|---|---|
| Operating voltage | 3.3V～5V (connect to 3V3 in the POWER area) | 3.3V～5V (connect to 3V3 in the POWER area) |
| Output type | Analog voltage, varies continuously with the amount of moisture condensation | Digital input, sounds at a HIGH level |
| Measurement range | Detects moisture condensation on the probe surface; falling raindrops can trigger it | Does not measure; only produces sound, approximately 80～90 decibels |
| Accuracy | Analog readings have no fixed accuracy; use software to set a threshold for detection | None |
| Response speed | On the order of seconds; takes 1～3 seconds to change after contact with water | Immediate |
| Interface type | 3-pin header, S/V/G | 3-pin header, S/V/G |
| Pin definitions | S=analog signal output, V=positive power, G=power ground | S=signal input, V=positive power, G=power ground |

## How It Works

![Steam sensor principle](../media/KS6048.png)

At the start of each program loop, the raw value from the steam sensor (GPIO34) is read once, and the reading is printed to the serial port.

The condition is `raw // 10 > 60`, meaning the raw value is ≥ 610: as soon as it rains or moisture lands on the sensing surface, the program immediately prints `>>> RAIN DETECTED` and makes the active buzzer sound for 300 milliseconds, then pause for 200 milliseconds, forming a “beep—beep—” alert. The buzzer stops sounding when the reading falls below 610. There is also a 50 ms delay at the end of the loop, so each loop takes 50 ms when there is no alarm and 550 ms when there is an alarm (300 + 200 + 50 ms); the pause between repeated alarms is 250 ms (200 + 50 ms). These times do not include the time needed to read and print.

The serial output and buzzer alert are checked together in each loop; the alarm stops as soon as the reading falls below 610.

Safety note: Disconnect the power before wiring. Do not reverse V and G. Keep the development board and USB port dry, and allow only the sensor's sensing surface to come into contact with rainwater.

In the program, read and print the raw value from the steam sensor (GPIO34); when the raw value is ≥ 610, print >>> RAIN DETECTED, and make the buzzer (GPIO25) sound for 0.3 seconds, then pause for 0.2 seconds.

Import Pin, ADC: controls pin levels; reads analog values.

`steam`: GPIO34 connects to the sensor; `atten()` expands the range to approximately 0~3.3V; `BUZZER_PIN = 25` connects to the active buzzer, and first `buzzer.value(0)` to turn it off.

`time.sleep_ms(50)`: Delay 50 ms at the end of each loop; each loop takes 50 ms without an alarm and 550 ms with an alarm, not including the time needed to read and print.

A film of water on the sensing surface changes the conductance between the electrodes. For more reliable results, first measure the baseline when dry, then set the threshold. When the sensing surface is dry, the reading should return to the baseline.
## Wiring Instructions

The steam sensor is connected to GPIO34, an analog pin on the ESP32 that can only be used for input; the buzzer is connected to GPIO25, a regular digital output pin. Connect V on both modules to V, and G on both to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Steam sensor S | GPIO34 | Analog input, reads the amount of water vapor/rain |
| Steam sensor V | POWER area 3V3 | Connect to POWER area 3V3 (3.3V) as shown in the wiring diagram, matching the GPIO voltage level |
| Steam sensor G | GND | Common ground; must connect to the same GND as the development board |
| Active buzzer S | GPIO25 | Digital output; sounds at HIGH level and stops at LOW level |
| Active buzzer V | V | Power supply; the buzzer will sound (DIGITAL V pin) |
| Active buzzer G | GND | Common ground |

A few key wiring points:

First, connect the V pins of the steam and touch modules to 3V3 in the POWER area, and connect the buzzer V to V (5V) in the DIGITAL area; do not connect signal pins to power.

Second, **GND must be shared**. Both G wires should ultimately connect to GND on the development board. If only one is connected, the readings will jump around erratically.

Third, **do not connect the S pins backward**. If S is connected to V, the sensor readings will definitely be incorrect; if V is connected to a GPIO, the result may be no response at best, or a burned pin at worst.

Fourth, route the analog wire separately from the buzzer wires as much as possible to prevent the momentary current when the buzzer operates from causing spikes in the readings.

The image above shows the overall wiring diagram for this project. Follow it and trace each wire from the module to the development board, confirming that none are connected incorrectly or loose, then plug in the USB cable.

![Wiring diagram](../media/p44_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p44_flowchart.png)

**Flow summary**: Each loop reads the steam sensor ADC and prints it; when raw // 10 > 60 (i.e. raw >= 610) it declares rain and beeps the buzzer high 300 ms, low 200 ms; otherwise it stays silent this round. The loop ends with a 50 ms sleep: 50 ms delay per round without alarm, 550 ms with alarm (300 + 200 + 50 ms), and a 250 ms silent gap (200 + 50 ms) between consecutive alarm beeps; these delays exclude ADC read and serial print time.

## Example Program
This program reads and prints the raw value from the steam sensor (GPIO34). When the raw value ≥ 610 (`raw // 10 > 60`), it prints >>> RAIN DETECTED, and the buzzer (GPIO25) sounds for 0.3 seconds and stops for 0.2 seconds. There is a 50 ms delay at the end of each loop iteration. Each iteration takes 50 ms without an alarm and 550 ms with an alarm; the continuous-alarm stop interval is 250 ms. These times do not include the time spent reading and printing.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: rain_detector
# Function: Steam sensor detects rain and triggers the buzzer
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

BUZZER_PIN = 25
buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)

print("Rain Detector Ready")
while True:
    raw = steam.read()
    print(raw)
    if raw // 10 > 60:
        print(">>> RAIN DETECTED")
        buzzer.value(1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(200)
    time.sleep_ms(50)
```

## Code Explanation





This program reads and prints the raw value from the steam sensor (GPIO34). When the raw value ≥ 610 (`raw // 10 > 60`), it prints >>> RAIN DETECTED, and the buzzer (GPIO25) sounds for 0.3 seconds and stops for 0.2 seconds. There is a 50 ms delay at the end of each loop iteration. Each iteration takes 50 ms without an alarm and 550 ms with an alarm; the continuous-alarm stop interval is 250 ms. These times do not include the time spent reading and printing.

**1. Initialize the steam sensor ADC and buzzer**

```python
from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

BUZZER_PIN = 25
buzzer = Pin(BUZZER_PIN, Pin.OUT)
buzzer.value(0)

print("Rain Detector Ready")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `steam`: GPIO34 connects to the sensor, and `atten()` extends the range to approximately 0–3.3V; `BUZZER_PIN = 25` connects to the active buzzer; first, `buzzer.value(0)` turns it off.

**2. Main loop: activate the buzzer when the reading exceeds the threshold**

```python
while True:
    raw = steam.read()
    print(raw)
    if raw // 10 > 60:
        print(">>> RAIN DETECTED")
        buzzer.value(1)
        time.sleep_ms(300)
        buzzer.value(0)
        time.sleep_ms(200)
    time.sleep_ms(50)
```

*   `raw = steam.read()` reads the raw value from 0–4095 and prints it to the Shell.
*   `raw // 10 > 60` (that is, when the raw value ≥ 610) is considered rain detected: print `>>> RAIN DETECTED`, `buzzer.value(1)` sounds for 0.3 seconds, and `buzzer.value(0)` stops for 0.2 seconds.
*   `time.sleep_ms(50)`: Delay 50 ms at the end of each iteration; each iteration takes 50 ms without an alarm and 550 ms with an alarm (300 + 200 + 50 ms), while the stop interval during a continuous alarm is 250 ms (200 + 50 ms). All these times exclude reading and printing time.

## Experiment Results
![Experiment results](../media/p44_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. When the sensing surface is dry, the serial readings are stable and the buzzer is quiet.
2. Drip water onto the sensing surface or place it in the rain. When the reading reaches 610 or higher, the alarm is triggered, and the buzzer sounds “beep—beep—” as a reminder. The serial output prints “>>> RAIN DETECTED” (in the actual demonstration, 723 triggers the alarm; the subsequent readings of 592, 589, 576, and so on are below 610 and do not trigger the alarm).
3. Wipe the sensing surface dry. The reading drops, and the alert stops.

> The sensor readings and `>>> RAIN DETECTED` are printed in the Shell at the bottom of Thonny.

![Thonny serial output](../media/p44_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The buzzer does not sound at all, but “>>> RAIN DETECTED” has already been printed in the serial output**
Cause: The buzzer's three wires are connected incorrectly or have poor contact.
Solution: Disconnect the power, then check the buzzer wiring again: V→V, G→GND, S→GPIO25.

**Problem: The raw value in the serial output is always 0, or stays stuck at 4095**
Cause: Loose wiring, an improper common-ground connection, or a sensing surface that has remained damp for a long time.
Solution: Disconnect the power and check S→GPIO34, V→POWER area 3V3, G→GND; wipe the sensing surface dry before testing again.

Safety note: Disconnect the power before wiring. Do not reverse V and G. Keep the development board and USB port dry, and allow only the sensor's sensing surface to come into contact with rainwater.
