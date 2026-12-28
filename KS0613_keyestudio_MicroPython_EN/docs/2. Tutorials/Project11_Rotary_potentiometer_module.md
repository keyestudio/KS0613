# Project 11: Rotary Potentiometer Module

## Overview

Volume knobs and dimmer knobs are essentially potentiometers. In this project, connect the rotary potentiometer module to GPIO35 and the white LED module to GPIO2. The program reads the knob every 0.2 seconds and prints the converted ADC value (0~1023) and percentage (0~100%); when the converted value exceeds 512 (about halfway), the white LED module turns on; otherwise, it turns off.

## Required Components

Before you get started, arrange the items you have on hand neatly on your desk. There are not many items in this project, but the module has only 3 pins, and if even one is plugged in incorrectly, no readings will be obtained, so arrange everything before wiring.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Rotary potentiometer module](../media/KS6030.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Rotary potentiometer module ×1 | White LED module (Course 1) ×1 |

**Component description**: The main controller is the ESP32 PLUS development board. This project mainly uses the rotary potentiometer module. For long-running use, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Course 1 (connect the module LED's S pin to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

⚠️ Note: Connect the module's “V” pin to 3V3 in the development board's POWER area. ESP32 pins can only withstand 3.3V; do not connect signal pin S to 5V. We will emphasize this again during the wiring instructions.

## Get to Know the Components

![KS6030 pin diagram](../media/KS6030_pinout.png)

The diagram above shows the pin positions on the rotary potentiometer module. Identify the pins by the markings on the actual module; do not guess based on color. The module is essentially the most common “rotary potentiometer” soldered onto a small board, so you don't have to connect resistors or solder pins yourself. - S (Signal): Signal pin. As you turn the knob to different positions, the voltage on this pin varies between 0 ~ 3.3V, and this is what the development board reads. Some batches of the module are marked G / V / S, while others are marked S / V / G; follow the markings on the actual module you have. This means that the development board can no longer use “HIGH / LOW” to determine the value; instead, it must collect an analog value.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Rotary potentiometer module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Analog signal (ADC 0–1023 / 3.3 V mainboard 0–4095) |
| Potentiometer resistance | 10 kΩ |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The output is a divided voltage, and the ADC reading changes linearly with the knob position. At the two end stops, the reading will be near the limits; it is recommended to allow a dead zone in the program.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6030 Schematic](../media/KS6030.gif)

There is a metal contact in the middle that slides as you turn the knob (called a “wiper”). It “taps” a position on the resistor and sends that voltage to the S pin.

This is “why it can be measured”—it does not need any chips. It relies purely on voltage division by resistors to turn the mechanical quantity “how far it has rotated” into the electrical quantity “what the voltage is.”

![KS6030](../media/KS6030.jpg)

The diagram above labels the module pins again, so you can easily see which wire carries the signal to the development board.

GPIO35 on the development board has a component called an ADC (analog-to-digital converter) inside it.

It works by “successive approximation”: it repeatedly divides the input voltage and an internal reference voltage in half and compares them, asking “is it higher or lower than halfway?” many times, until it arrives at an approximate number.

Volume knobs and dimmer knobs are essentially potentiometers. In this project, connect the rotary potentiometer module to GPIO35 and the white LED module to GPIO2. The program reads the knob every 0.2 seconds and prints the converted ADC value (0~1023) and percentage (0~100%); when the converted value exceeds 512 (about halfway), the white LED module turns on; otherwise, it turns off.

Turn the knob, and the number should change with it; turn it past halfway, and the light should turn on.

Advanced activity: Switch to “Serial Plotter” next to the serial window, and you’ll see a curve that follows your hand as you turn the knob. The faster you turn, the faster the curve rises. It’s very intuitive.
## Wiring Instructions

The overall idea is simple: power the module and send its signal to the development board. With the power off, use three female-to-female jumper wires. Plug one end into the module’s S, V, and G pins, and the other end into the corresponding female headers on the development board.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
|  Module S (signal) | GPIO35 | Analog input pin; input only, and the best choice for connecting the signal |
| Module V (positive power) | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
|  Module G (ground) | GND | A common ground is required, or the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ Note: As shown in the wiring diagram, connect V to 3V3 in the POWER area, G to GND, and S directly to GPIO; do not connect to 5V.

⚠️ Note: GPIO35 can only be used as an input and has no internal pull-up. This is exactly what this project needs, but do not configure it as an output to drive anything else.

After connecting the wires, don’t power it on just yet. Gently tug each of the three wires with your fingers to make sure they are fully inserted and not loose. Pay particular attention to the S, V, and G pins to make sure they are not plugged into the wrong positions—the three wires are very close together, so it is common to misplace one by a pin.

![Wiring Diagram](../media/p11_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the rotary potentiometer (GPIO35): it prints the ADC value and percentage every 0.2 seconds, and turns on the white LED module (GPIO2) when the converted value exceeds 512.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: potentiometer
# Function: Read the knob (ADC/percent), light LED when value above 512
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

pot = ADC(Pin(35))
pot.atten(ADC.ATTN_11DB)       # range extended to about 0~3.3V

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Potentiometer Ready!")
while True:
    raw = pot.read()                       # 0~4095
    value = raw * 1023 // 4095             # scale to 0~1023
    percent = raw * 100 // 4095            # scale to 0~100
    print("ADC =", value, " Percent =", percent, "%")
    if value * 0.1 > 51.2:
        led.value(1)
        print(" -> LED ON")
    else:
        led.value(0)
        print(" -> LED OFF")
    time.sleep_ms(200)
```

## Code Explanation





This program reads the rotary potentiometer (GPIO35): it prints the ADC value and percentage every 0.2 seconds, and turns on the white LED module (GPIO2) when the converted value exceeds 512.

**1. Initialize the potentiometer ADC and LED**

```python
from machine import Pin, ADC
import time

pot = ADC(Pin(35))
pot.atten(ADC.ATTN_11DB)       # range extended to about 0~3.3V

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Potentiometer Ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `pot`: Use GPIO35 as an analog input, connected to the rotary potentiometer’s S pin; `atten()` expands the range to approximately 0~3.3V.
*   `LED_PIN = 2`: Connect the white LED module’s S pin to GPIO2; `led` sets it as an output.

**2. Main loop: read, convert, and control the LED based on a threshold**

```python
while True:
    raw = pot.read()                       # 0~4095
    value = raw * 1023 // 4095             # scale to 0~1023
    percent = raw * 100 // 4095            # scale to 0~100
    print("ADC =", value, " Percent =", percent, "%")
    if value * 0.1 > 51.2:
        led.value(1)
        print(" -> LED ON")
    else:
        led.value(0)
        print(" -> LED OFF")
    time.sleep_ms(200)
```

*   `raw = pot.read()` reads the raw value from 0~4095, then converts it to a `value` value from 0~1023 and a `percent` value from 0~100.
*   Print the ADC value and percentage to the Shell to make it easy to observe the knob position.
*   `value * 0.1 > 51.2` is equivalent to `value > 512`: above halfway, `led.value(1)` turns on the light and prints `-> LED ON`; otherwise, `led.value(0)` turns off the light and prints `-> LED OFF`.
*   `time.sleep_ms(200)`: Take a reading every 0.2 seconds to avoid flooding the serial output.

## Experiment Results
After the upload succeeds, open the **Shell** window at the bottom of Thonny and set the baud rate in the lower-right corner to 115200. You should see:

1. The first line is `Potentiometer Ready!`, indicating that the program is running;
2. A new line of readings appears approximately every 0.2 seconds, showing the current ADC value and the converted percentage;

3. Slowly turn the knob with your fingers. The ADC value on the screen will continuously increase or decrease, and Percent will vary between 0% and 100%. **As you turn the knob, the value will not jump; instead, it will change smoothly one step at a time.** This is a characteristic of analog input.
4. When the converted ADC value `× 0.1` is greater than 51.2 (that is, the converted value exceeds 512 and Percent is over 50%), the white LED module connected to GPIO2 turns on. Turn it back until the converted value `× 0.1` is less than 51.2 (the converted value is below 512), and the LED turns off.

Turn the knob, and the number should change with it; turn it past halfway, and the light should turn on.

Advanced activity: Switch to “Serial Plotter” next to the serial window, and you’ll see a curve that follows your hand as you turn the knob. The faster you turn, the faster the curve rises. It’s very intuitive.

![Thonny Serial Output](../media/p11_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The reading stops increasing when it reaches over 1000, and stays at 4095 even when you keep turning the knob**
Reason: The `pot.atten(ADC.ATTN_11DB)` line was left out.
Solution: Add this line of code back after `pot = ADC(Pin(35))`.

**Problem: The readings keep jumping around, and the number is unstable even when I’m not touching the knob**
Cause: There are two common causes.
Solution: Disconnect the power first.

**Problem: Nothing appears in the serial monitor, and the program seems not to be running**
Cause: The code was not saved or run correctly (the program was not actually sent to the development board).
Solution: First, make sure the power indicator on the development board is lit.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
