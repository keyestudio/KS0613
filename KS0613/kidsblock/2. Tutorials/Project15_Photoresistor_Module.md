# Project 15: Photoresistor Module

## Overview

In this project, we connect a photoresistor module to the ESP32 PLUS controller board to make a little eye that can sense how bright the light is. The stronger the light, the higher the reading; cover the light-sensitive surface and the reading gets lower as it gets darker. The program converts the reading to a value from 0 to 256. When it is less than 99, the LED lights up (serial output `-> LED ON`); when it is greater than or equal to 99, the LED turns off (output `-> LED OFF`).

## Required Components

Before you start, disconnect power from the controller board. Insert all the wires and check them against the wiring table, then use the Type-C USB cable to power the controller board. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Photoresistor module](../media/KS6026.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Photoresistor module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is the ESP32 PLUS controller board. This project mainly uses the photoresistor module, and also uses the white LED module from Lesson 1 (the module LED's S connects to GPIO2). The photoresistor module's V connects to 3V3 in the POWER area, and the white LED module's V connects to 3V3.

## Get to Know the Components

The only "new friend" in this project is this **photoresistor module**. It is a standard small three-pin module, with the letters **S, V, G** printed along the edge of the board. Be sure to check the silkscreen before connecting the wires; a single wire connected incorrectly may prevent data from being read.

![Photoresistor module pinout](../media/KS6026_pinout.png)

The image above shows its pin definitions. The three letters mean: - S (Signal): The module converts "how bright it is" into a voltage and sends it out through this pin. Connect it to an analog input pin on the controller board. - V (VCC, positive power): Supplies power to the module. In this project, connect it to 3V3 in the POWER area. - G (GND, ground): The circuit's common ground. It must be connected to the controller board's ground; otherwise, the voltage has no reference point and the readings will jump around. Also note that the module's S pin can only "send voltage out"; it cannot receive signals. Therefore, it must be connected to an input-only analog pin on the controller board, which we'll discuss next.

### Technical Parameters

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Analog |
| Light-sensitive element | Photoresistor (GL5528 type) |
| Output characteristics | Voltage-divider output: the stronger the light, the higher the S voltage and the greater the converted reading; covering it to make it darker lowers the voltage and the reading |
## How It Works

![Photoresistor module voltage-divider schematic](../media/p15_schematic.png)

The core of a photoresistor is a piece of semiconductor material.

This is why a photoresistor can "sense" light: it does not measure light directly, but converts the light intensity into a resistance value.

When the resistance changes, the controller board cannot see the resistance; it only understands voltage.

So the module has another trick inside: the photoresistor is connected in series with a fixed resistor between V and G. The connection point between the two resistors is brought out as the S pin. **The photoresistor is on top (connected to V), and the fixed resistor is below (connected to G)**: the stronger the light, the lower the photoresistor's resistance and the less voltage it drops, so the S pin voltage gets closer to V and the ADC reading increases. When you cover it with your hand to make it darker, its resistance increases, the S pin voltage drops, and the reading decreases accordingly.

The ESP32 has a component called an ADC (analog-to-digital converter), whose job is to "divide" continuous voltage into discrete steps.

In addition, GPIO34 ~ GPIO39 can only be used as inputs, not outputs, making them ideal for reading sensors.

Readings are greatly affected by ambient light and installation angle. Before making threshold-based decisions, first measure baseline values for both bright and dark conditions.

In this project, we connect a photoresistor module to the ESP32 PLUS controller board to make a little eye that can sense how bright the light is. The stronger the light, the higher the reading; cover the light-sensitive surface and the reading gets lower as it gets darker.
## Wiring Instructions

The overall idea is simple: supply 3.3V to the module (V connects to 3V3 in the POWER area), connect the module's ground to the controller board's ground, then send the voltage from the S pin to GPIO35 for the ADC to read. Unplug the USB cable before connecting anything; working with the power off is safest.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (Signal) | GPIO35 | Analog input pin, belongs to ADC1, input only |
| V (positive power) | 3V3 in POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| G (ground) | GND | Must share a common ground; otherwise, the voltage has no reference point |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive module power; connect to the V column in the io2 row of the ANALOG area (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

⚠️ Note these three points:

1. **Connect V to 3V3 in the POWER area as shown, G to GND, and S directly to GPIO35.** With a 3.3V supply, the S output will not exceed 3.3V, so the ADC will not be over-range; do not move the module's V to the 5V column.
2. **Do not reverse S, V, and G**: connect them according to the silkscreen on the module. If V and G are reversed, the module will not work; connecting S to the power supply may instantly damage the controller board.
3. **After connecting, gently tug each wire by hand** to confirm it is fully inserted and has a secure connection. If the reading jumps around, poor contact is very likely the cause.

Connect the three wires according to the table above, then check the silkscreen letters and pin numbers on the controller board again from the beginning. Once everything is confirmed, plug in the USB cable to power it.

![Wiring diagram](../media/p15_wiring.png)

The image shows an example of the physical wiring. When connecting the wires, follow the module's silkscreen and the wiring table in this document.

## Example Program

The program blocks are shown below:

![Program Blocks](../media/p15_program.png)

## Program Explanation

![Program Blocks by Section](../media/p15_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Light sensor ready!`.

![Program Blocks by Section](../media/p15_part02.png)

- The main loop reads the raw value from GPIO35 (0–4095), converts it according to `raw value × 512 ÷ 8190` and prints `Light value: ` plus the converted value. The conversion range is 0–256: when the raw value is 4095, the result is 256 (not 255).

![Program Blocks by Section](../media/p15_part03.png)

- Use **the same reading** for the decision: when the converted value is less than 99 (dim light), turn on GPIO2 and print ` -> LED ON`; otherwise, turn it off and print ` -> LED OFF`; wait 0.2 seconds each cycle.

## Observed Results

![Experiment Results](../media/p15_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the program uploads successfully, open the serial monitor and set the baud rate to **115200**.

You will see:

1. **At startup**, the serial monitor prints `Light sensor ready!`.
2. **Every 0.2 seconds thereafter**, it prints one line of `Light value: xxx`; the value changes with light intensity, and the exact value depends on the room brightness.
3. **Under normal lighting**, the converted value is ≥ 99, the line ends with `-> LED OFF`, and the white LED module turns off.
4. **When you cover the photosensitive surface with your hand and darken it**, the value decreases. Once it falls below 99, the line ending changes to `-> LED ON` and the small light turns on. Remove your hand to restore the light, and it returns to `-> LED OFF`.
5. The LED state and serial monitor label are always determined by the same reading in each cycle; the light and label switch back and forth only when the reading fluctuates around 99.

> In the serial monitor screenshot, `Light value: 92` followed by `-> LED OFF` is a threshold reading captured in an earlier test; according to the current program, the same reading < 99 will print `-> LED ON` and turn on the small light at the same time. When reproducing the test, use the actual output as the reference.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial Monitor Output](../media/p15_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and Safety Tips


**Problem: The reading is always 0, or the number does not change when you cover the photosensitive surface**
Cause: Module pin S is not connected to GPIO35, V is not connected to 3V3, G does not share a common ground, or the pin specified in the program is incorrect.
Solution: With the power off, check S→GPIO35, V→3V3 on POWER, and G→GND. After powering on, the printed value should change when the sensor is covered.

**Problem: No output appears in the serial monitor**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port. Whether the indicator light turns on or off is unrelated to the serial monitor; first check whether the small light turns on when the sensor is covered to determine whether the program is running.

Safety tip: Always turn off the power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the power positive terminal.
