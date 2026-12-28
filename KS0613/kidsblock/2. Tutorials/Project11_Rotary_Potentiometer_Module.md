# Project 11: Rotary Potentiometer Module

## Overview

In this project, we’ll connect a rotary potentiometer module to the ESP32 PLUS controller board to make a “knob meter” that displays readings. Just connect the three wires, run the program, and slowly turn the knob. You’ll see the number on the screen change as you turn it, along with a percentage that jumps around like a volume bar.

## Required Components

Before you start, disconnect power from the controller board. Connect all the wires and check them against the wiring table, then power the controller board using a Type-C USB cable. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Rotary potentiometer module](../media/KS6030.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Rotary potentiometer module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the rotary potentiometer module, and also uses the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). Both modules are powered directly through the controller board’s pin headers and do not need an external power supply.

## Get to Know the Components

![Rotary potentiometer module pin diagram](../media/KS6030_pinout.png)

Look at the silkscreen on the bottom or side of the module to find its three pins: S, V, and G. S is the signal pin, and its output voltage changes with the knob position; V is the positive power pin, connected to 3V3 (3.3V) in this project; G is ground, connected to GND. The knob with a scale on top of the module is meant to be turned. You don’t need to use force; when you gently turn it to either end, you’ll feel that it has “reached the end.” Applying more force may damage the internal carbon film, so stop when it reaches the end.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |

**Range and power supply (with V connected to 3V3 as shown)**: The module’s rated operating voltage is DC 3.3–5V, but the wiring diagram and program in this lesson are designed for **V connected to 3V3 in the POWER section**. S is the potentiometer wiper, with no additional voltage limiting. At the two ends of the shaft, the output is approximately 0V to V (depending on the potentiometer’s end-to-end resistance, it may not reach exactly 0V or 3.3V). **Do not connect V to 5V**: otherwise S will rise to nearly 5V as you turn the knob and feed that voltage directly into GPIO35, exceeding the ESP32 GPIO/ADC voltage tolerance. This lesson does not use a “5V supply + voltage divider” solution (the kit also does not include voltage divider resistors). Within a small angle near either end stop, the voltage is already close to 0V or 3.3V, and the reading will remain near raw≈0 or 4095. This is normal due to the mechanical end points and ADC saturation.
## How It Works

Inside it is a carbon-film resistor bent into an arc. Its two ends are connected to power V and ground G, so the voltage along the carbon film decreases evenly from 3.3V at one end to 0V at the other.

![Rotary potentiometer module schematic](../media/KS6030.gif)

Because the total resistance remains constant, when one of the two resistances increases, the other decreases. Therefore, the voltage output from pin S is roughly proportional to the knob angle—this is the key to “how it can measure.”

The ADC on the ESP32 PLUS is 12-bit, meaning it quantizes the input voltage into 4096 codes (0 to 4095); 12-bit only indicates the number of codes and does not mean the reading is accurate to 3.3V/4095. In this project, the module’s V pin connects to 3V3 and the wiper pin S is approximately 0–3.3V. If you assume 3.3V is the full scale for conversion, raw roughly corresponds to 0–4095, with a midpoint estimate of about 2048. However, with the default 11 dB attenuation setting, the upper end near 3.3V may saturate early. The actual full scale, zero point, and linearity are affected by the attenuation setting and differences between individual chips; calibration is required before using the reading as a voltage.

The ESP32 ADC input pins also have specific characteristics: GPIO35, used in this project, is input-only, making it suitable for connecting a sensor, and it belongs to ADC1, which is not affected by Wi-Fi.

In this project, we’ll connect a rotary potentiometer module to the ESP32 PLUS controller board to make a “knob meter” that displays readings.
## Wiring Instructions

With the power disconnected, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Module S (signal) | GPIO35 | Analog input pin, input-only; connect to the wiper output |
| Module V (positive power) | 3V3 (POWER pin header section) | Connect to the 3V3 pin in the POWER section; S is a direct wiper output, so its maximum voltage equals V, which must be 3.3V to avoid exceeding the GPIO voltage tolerance |
| Module G (ground) | GND | Must share a common ground, or readings will fluctuate erratically |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Module positive power; connect to the V column of the io2 row in the ANALOG pin header section (3.3V) |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p11_wiring.png)

When V is connected to 5V, S will rise to nearly 5V as you turn the knob and feed that voltage directly into GPIO35, exceeding the ESP32 voltage tolerance. Therefore, in this lesson, V must be connected to 3V3; do not use a 5V supply. Although the module’s rated operating voltage is DC 3.3–5V, S is a direct wiper output with no voltage divider or limiting.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p11_program.png)

## Program Explanation

![Program blocks, sections](../media/p11_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial monitor to 115200, and print `Potentiometer Ready!`.

![Program blocks, sections](../media/p11_part02.png)

- The main loop first reads the raw ADC code from GPIO35 (0–4095): it prints `ADC = ` plus the linearly converted value `raw value × 1023 ÷ 4095` (0–1023; this is not a calibrated voltage; `converted value × 3.3/1023` is only an estimated voltage based on an assumed full-scale value), then prints ` Percent = ` plus `map(raw, 0, 4095, 0, 100)` and `%` (these are only linear percentages of the raw code, not calibrated physical quantities).

![Program blocks by section](../media/p11_part03.png)

- Threshold check: When the converted value (0–1023) multiplied by 0.1 is greater than 51.2—that is, when the converted value is > 512 (corresponding to a raw code of about 2048 and Percent of about 50%; estimated at about 1.65V assuming a 3.3V full-scale value, uncalibrated)—GPIO2 lights up and ` -> LED ON` is printed; otherwise, it turns off and ` -> LED OFF` is printed. Wait 0.2 seconds each loop. The example program uses a single threshold, with no deadband or hysteresis (see above for an advanced modification).

## Observed results

After the upload succeeds, open the KidsBlock serial monitor and set the baud rate in the lower-right corner to 115200. You should see:

1. The first line is `Potentiometer Ready!`, indicating that the program is running;
2. After that, a set of readings is printed about every 0.2 seconds: `ADC =` followed by a value, `Percent =` followed by a percentage, and then a final line of `-> LED ON` or `-> LED OFF`. The ADC value has been converted to the range 0–1023;

3. Slowly turn the knob with your fingers. The ADC value on the screen will continuously increase or decrease, and Percent will vary between 0% and 100%. **As you turn the knob, the value will not jump; instead, it will change smoothly one step at a time**—this is a characteristic of analog input.
4. When the converted ADC value `× 0.1` is greater than 51.2 (that is, the converted value exceeds 512, the raw code is about 2048, and Percent is about 50%; estimated at about 1.65V based on an assumed full-scale value, uncalibrated), the white LED module connected to GPIO2 lights up. When turned back so that the converted value `× 0.1` is less than 51.2 (the converted value is below 512), the LED turns off. If the raw code fluctuates near the threshold, the LED may repeatedly turn on and off. The example has no deadband or hysteresis; this is normal.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p11_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: The serial monitor shows no output at all (not even the startup line `Potentiometer Ready!`), but the GPIO2 LED still turns on and off normally as the knob is turned past the midpoint**
Cause: The LED responding to the knob indicates that the program is running and that the potentiometer's power and S signal are working normally. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a signal wire fault.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, use a USB cable that can transmit data.

**Problem: The reading stays at 0, stays at its maximum value, or does not change when the knob is turned**
Cause: There is an issue with the signal or power branch. S is not connected to GPIO35, V is not connected to 3V3, G does not share a common ground, or the module is wired incorrectly. If the reading remains at its maximum value for a long time, also check whether V is mistakenly connected to 5V.
Solution: With the power off, check the wiring table and wiring diagram for S→GPIO35, V→3V3 in the POWER area, G→GND, and the white LED module connections S→GPIO2, V→3V3, G→GND. Confirm that they share a common ground and that the jumper wires are fully inserted. After powering on, use a multimeter to measure S relative to GND: when turned to either end, it should vary between close to 0V and 3.3V. If it remains unchanged, check the module and wiring. If S is close to 5V, V is mistakenly connected to 5V; power off and reconnect it to 3V3. Note: This lesson uses analog input, so readings should be printed continuously; there is no situation where “no readings are output.” If there is no serial output at all but the LED still responds, check only the serial monitor settings as described in the previous item.

Safety tip: Always disconnect the power before wiring or changing wires. The potentiometer's V must be connected to 3V3, not 5V. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
