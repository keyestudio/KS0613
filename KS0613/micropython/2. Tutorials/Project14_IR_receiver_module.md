# Project 14: Infrared Receiver Module

## Overview

TV and air conditioner remote controls transmit signals using infrared light. In this project, connect the infrared receiver module to GPIO33 and the white LED module to GPIO2. This project does not decode specific button presses. It simply prints `IR signal detected -> LED ON` when the module receives an infrared signal (reads a LOW level), and turns on the white LED module for 0.25 seconds before turning it off. The serial output stays quiet when no button is pressed.

## Required Components

First, arrange the items you need for this project neatly on the table. There are very few items, but the module has only 3 pins, so inserting even one incorrectly will prevent readings. Arrange everything before you start.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Infrared receiver module](../media/KS6036.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Infrared receiver module ×1 | White LED module (Course 1) ×1 |

**Component Description**: The main controller board is an ESP32 PLUS development board. This project mainly uses an infrared receiver module. For extended operation, we recommend adding an external power supply and connecting it to the development board. The project also uses the white LED module from Lesson 1 (connect the module’s LED S pin to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

⚠️ Note: The project’s equipment list does not include a remote control. For testing, borrow any infrared remote control from home—a TV, set-top box, electric fan, or air conditioner remote will work, as long as it is the kind you point at a device and press a button.

## Get to Know the Components

The front of the infrared receiver module looks like a small black light bulb, but it is actually a three-pin receiver. The black casing serves a purpose: it lets infrared light through while blocking visible light, reducing interference from sunlight and lamps.

Turn it over to see the silkscreen on the back. The three pins are labeled S, V, and G:

- **S (Signal)**: Signal output pin. The module converts “what it receives” into a HIGH or LOW level and sends it out from here. Connect it to a GPIO on the development board.
- **V (VCC)**: Positive power supply. Connect it to 5V in the POWER area.
- **G (GND)**: Ground. Connect it to GND.

![KS6036 pinout diagram](../media/KS6036_pinout.png)

The image above shows the module’s pin definitions. Use it to identify the three pins when wiring them; don’t plug them in by guesswork.

First, let’s make one thing clear: **MicroPython does not require a library for this module**. The ESP32 MicroPython firmware already includes `machine` and `time`. This project only uses `Pin(33, Pin.IN)` to read the HIGH or LOW level on the S pin; it does not decode any infrared codes, so you don’t need to install a library or write complex timing code.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital signal (demodulated output) |
| Carrier frequency | 38 kHz |

The module only receives the signal and demodulates it into HIGH and LOW levels; it can be affected by interference in bright light or under fluorescent lights.
## How It Works

![KS6036 schematic](../media/KS6036.png)

38 kHz band-pass filtering + demodulation: only the 38 kHz flicker is retained, and “carrier present” is converted to “LOW level,” while “no carrier” is converted to “HIGH level.”

Schmitt trigger output: shapes the waveform into clean HIGH and LOW levels and sends it to the development board.

So what you see on the S pin is actually an inverted signal: **when there is no infrared light, the level is HIGH (1); when 38 kHz infrared light is received, the level is LOW (0)**.

The program performs the simplest level detection; it does not decode the remote control’s codes:

- `Pin(33, Pin.IN)` Set GPIO33 as an input, then use `ir.value()` to read the S pin;
- If it reads 0 (an infrared signal is received) → print `IR signal detected -> LED ON`, turn on the white LED module connected to GPIO2 for 250 milliseconds, then turn it off and pause for 50 milliseconds;
- At all other times, check the S pin every 5 milliseconds.

So, just point the remote control (any infrared remote control will work) at the receiver and press a button once, and that line will be printed in the serial monitor.

TV and air conditioner remote controls transmit signals using infrared light. In this project, connect the infrared receiver module to GPIO33 and the white LED module to GPIO2. This project does not decode specific button presses. It simply prints `IR signal detected -> LED ON` when the module receives an infrared signal (reads a LOW level), and turns on the white LED module for 0.25 seconds before turning it off. The serial output stays quiet when no button is pressed.

If it stays quiet when no button is pressed, then shows a message and flashes the small light when a button is pressed, the module and program are working normally.
## Wiring Instructions

Disconnect the power, then wire it according to the table below: S to GPIO33, V to 5V in the POWER section, and G to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Infrared module S (signal output) | GPIO33 | Digital input; receives the demodulated infrared code waveform |
| Infrared module V (positive power) | 5V in the POWER section | Connect to 5V in the POWER section (5V) as shown in the wiring diagram |
| Infrared module G (power ground) | GND | Must share a common ground with the development board, or the signal will have no reference level |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Do not mix up the S / V / G order. If V and G are reversed, the module will be ruined as soon as power is turned on; do not connect 5V to the S pin; face the receiver toward you and keep it out of direct strong light.

![Wiring diagram](../media/p14_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program detects the infrared receiver module (GPIO33): when an infrared signal is received (a LOW level is read), it prints a message and flashes the white LED module (GPIO2) for 0.25 seconds. It does not decode the specific button pressed.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: ir_receiver
# Function: Detect IR remote signal and flash the LED
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

IR_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
ir = Pin(IR_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

print("IR receiver ready!")
while True:
    if ir.value() == 0:
        print("IR signal detected -> LED ON")
        led.value(1)
        time.sleep_ms(250)
        led.value(0)
        time.sleep_ms(50)
    time.sleep_ms(5)
```

## Code Explanation





This program detects the infrared receiver module (GPIO33): when an infrared signal is received (a LOW level is read), it prints a message and flashes the white LED module (GPIO2) for 0.25 seconds. It does not decode the specific button pressed.

**1. Initialize the infrared receiver pin and LED**

```python
from machine import Pin
import time

IR_PIN = 33
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
ir = Pin(IR_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

print("IR receiver ready!")
```

*   Import Pin: controls the pin level.
*   Import the time module for delays and timing.
*   `IR_PIN = 33` connects to the infrared receiver module output, and `LED_PIN = 2` connects to the white LED module.
*   `ir` is set as an input: it outputs a HIGH level when there is no infrared carrier, and is pulled LOW when a signal is received.
*   `led` is set as an output to drive the white LED module.

**2. Main loop: flash the light when a LOW level is received**

```python
while True:
    if ir.value() == 0:
        print("IR signal detected -> LED ON")
        led.value(1)
        time.sleep_ms(250)
        led.value(0)
        time.sleep_ms(50)
    time.sleep_ms(5)
```

*   A reading of 0 means an infrared signal is received: print a message, `led.value(1)` on for 0.25 seconds, and `led.value(0)` off for 0.05 seconds.
*   At the end of the loop `time.sleep_ms(5)`: poll once every 5 milliseconds to catch brief infrared pulses in time.

## Experiment Results
![Experiment results](../media/p14_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, open the **Shell** window at the bottom of Thonny (baud rate 115200). You will first see `IR receiver ready!`.

1. **When you do not press anything**, the serial port remains quiet, and the white LED module connected to GPIO2 stays off.
2. **Pick up an infrared remote control** (a TV, set-top box, air conditioner, or fan remote will work), point the top of the remote (the end with the small LED) at the module’s black receiver, stand 5～20 centimeters away, and press any button once: the serial port prints one line `IR signal detected -> LED ON`, and the small LED flashes once (it turns off automatically after about 0.25 seconds).
3. **Press a different button**. The serial port still prints the same line—this project only detects whether an infrared signal has been received; it does not decode the specific button.
4. **Press a few times in a row**. Lines appear one after another in the serial port, and the small LED flashes each time.

If it stays quiet when no button is pressed, then shows a message and flashes the small light when a button is pressed, the module and program are working normally.

![Thonny serial output](../media/p14_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: Pressing the remote control has no effect, and nothing is printed in the Shell**
Cause: S, V, and G are connected incorrectly, or the module is continuously reading a HIGH level.
Solution: After disconnecting the power, check S→GPIO33, V→5V, and G→GND again. You can also point your phone camera at the remote’s emitter and take a look; if you see a bright spot when pressing the remote, it means the remote has power.

**Problem: Nothing is pressed, but the serial port occasionally prints `IR signal detected -> LED ON` by itself**
Cause: Strong light, such as fluorescent light or sunlight, also contains infrared components, which the module mistakes for a signal.
Solution: Move the module to a shaded area and try again.

**Problem: The remote control is pressed, but the message prints only sometimes**
Cause: The remote control and receiver are not aligned, or they are too far apart.
Solution: Point the remote directly at the black receiver, move it within 20~30 centimeters, and press again.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
