# Project 17: Flame Sensor

## Overview

Fire can give off light and heat, but you can’t see or touch it. How does a machine “detect” it? In this project, we’ll connect a flame sensor to the ESP32 PLUS controller board and make a little sentinel dedicated to “sniffing out fire.” Just connect the wires according to the table, run the program, and slowly bring a flame source closer. A series of numbers and a message will appear on the computer screen—the closer the flame, the larger the number. Once it exceeds the warning threshold, a prompt will also appear on the screen.

## Required Components

Before you begin, disconnect power from the controller board. Plug in all the wires and check them against the wiring table. Only then power the controller board using a Type-C USB cable. The list below includes only the hardware and wires supplied in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wire (female-to-female) ×6 | Type-C USB cable ×1 |

| ![flame sensor](../media/KS6020.jpg) | ![white LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Flame sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board. This project mainly uses a flame sensor and also uses the white LED module from Lesson 1 (the module LED’s S connects to GPIO2). The flame sensor’s V connects to 3V3 in the POWER area, and the white LED module’s V connects to 3V3.

## Get to Know the Components

![flame sensor pin diagram](../media/KS6020_pinout.png)

The image above shows the flame sensor’s pin diagram. The small black component with a raised tip on the front of the module is an infrared receiver—the sensor’s “eye.” The board also has a comparator chip and a blue potentiometer. The module has four pins, marked A0, D0, V, and G: A0 outputs an analog voltage that varies with the strength of the flame; D0 is the comparator’s digital switching output (not used in this lesson); V is the power pin; and G is the ground pin. When connecting the wires, check the markings to identify A0 and D0 correctly; do not reverse them. Leave D0 unconnected.

### Technical Parameters

| Parameter | Value |
| --- | --- |
| Module model | Flame sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA |
| Maximum power | 0.5 W |
| Control signal | Digital + analog |
| Detection distance | 2 – 40 cm |
| Sensitive wavelength band | 760 – 1100 nm infrared |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The detection distance can be adjusted using the potentiometer on the board. It is sensitive to lighter/candle flames, less sensitive to incandescent lamps, and should be shielded from direct sunlight to avoid interference.

Source of parameters: Checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How It Works

![flame sensor schematic](../media/KS6020.gif)

Inside it is a semiconductor structure that is especially sensitive to infrared light: when no infrared light shines on it, there are almost no charges inside that can move freely, making it like a blocked channel. Once infrared light shines on it, the energy of the photons “frees” the bound charges, opening the channel so that current can flow.

The circuit on the module converts this change in current into a change in voltage and outputs it from the A0 pin. The same signal is also sent to the comparator, which compares it with the threshold set by the blue potentiometer and outputs a digital HIGH/LOW level from the D0 pin (D0 is not used in this lesson).

So you can think of it as a “light valve”: the closer the flame and the stronger the infrared light, the wider the valve opens, and the higher the voltage output from the A0 pin.

The farther away the flame, the less infrared light reaches the receiver, and the lower the voltage. This is why it can roughly “estimate distance.”

The voltage on the controller board’s pins changes continuously, while the chip itself only understands digital values.

“Read analog pin” block: It tells the ADC to measure the pin voltage once and returns an integer from 0 to 4095. It only “measures”; it does not convert units.

Fire can give off light and heat, but you can’t see or touch it. How does a machine “detect” it? In this project, we’ll connect a flame sensor to the ESP32 PLUS controller board and make a little sentinel dedicated to “sniffing out fire.”
## Wiring Instructions

The overall idea is simple: the module’s A0 pin sends an analog voltage to the controller board, V and G provide power and the return path, and D0 is left unconnected. The signal connects to GPIO35, which belongs to the ESP32’s ADC1 channel and is input-only, making it suitable for analog measurement and consistent with the pin read in the program.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Flame sensor A0 | GPIO35 | Analog signal output, read in the program using `read analog pin 35` |
| Flame sensor D0 | Not connected (left floating) | Digital comparator output, not used in this lesson |
| Flame sensor V | POWER area 3V3 | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO logic level |
| Flame sensor G | GND | Share a common ground with the controller board |
| White LED module S | GPIO2 | Signal pin of the module LED |
| White LED module V | 3V3 | Connect to the V column in the io2 row of the ANALOG area (3.3V) |
| White LED module G | GND | Share a common ground with the controller board |

After wiring, check everything again against the wiring table above and the wiring diagram. Once you have confirmed it is correct, connect the USB cable to power the board.

![wiring diagram](../media/p17_wiring.png)

The image shows the physical wiring. When connecting the wires, follow the module markings and the wiring table in this document.

## Example Program

The program block screenshot is shown below:

![program block diagram](../media/p17_program.png)

## Program Explanation

![program block sections](../media/p17_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial port to 115200, and print `Flame sensor ready!`.

![program block sections](../media/p17_part02.png)

- The main loop reads the flame analog value from GPIO35 (0–4095), converts it according to `reading × 1023 ÷ 4095` and prints `Flame: ` plus the converted value.

![Program blocks by section](../media/p17_part03.png)

- The converted value is then multiplied by 0.1 and compared with 40: `converted value × 0.1 > 40` is equivalent to **converted value > 400** (about 39% of the range). If it exceeds 400, a flame is detected: GPIO2 outputs a LOW level to turn on the white LED (active LOW), and ` -> LED ON` is printed; otherwise, it outputs a HIGH level to turn off the LED, and ` -> LED OFF` is printed. Each cycle waits 0.1 seconds, so the serial monitor refreshes about 10 lines per second.

## Observed Results

![Experiment results](../media/p17_result.gif)

*Figure: Actual results while the program is running (animated image)*

Connect the USB cable, open the programming software, select the correct development board and port, and click Upload. After the upload succeeds, open the KidsBlock serial monitor.

You should then see:

1. About 10 lines are printed per second in the serial monitor, each in the format `Flame: value -> LED ON` or `Flame: value -> LED OFF`, showing the value and LED state at the same time. Under ordinary indoor lighting, the value is low (around a few dozen to 200; an occasional flash of a large number is also normal).
2. When there is no flame, the converted value is ≤400, the LED module **stays off**, and the line ends with `-> LED OFF`.
3. Slowly bring a lit lighter or candle close to the module (about 20 cm away, for example). The value rises noticeably; once it exceeds 400, the line ends with `-> LED ON`, and the white LED module lights up.
4. Move the flame away or blow it out. The value drops, and once it falls below 400, it returns to `-> LED OFF` and the LED turns off.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p17_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting


**Problem: The reading is always 0, or the value does not change even when the sensor is brought close to a flame**
Cause: The module's A0 is not connected to GPIO35, V is not connected to 3V3, G does not share a common ground, or the signal was mistakenly connected to D0.
Solution: Disconnect the power and check that A0→GPIO35, V→POWER 3V3, and G→GND; leave D0 unconnected. Make sure A0 and D0 have not been swapped.

**Problem: No output in the serial monitor**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; check whether the LED turns on and off with the flame to determine whether the program is running.
