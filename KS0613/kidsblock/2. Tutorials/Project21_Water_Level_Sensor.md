# Project 21: Water Level Sensor

## Overview

When adding water to a fish tank, nobody wants to guess the water level by eye; people with a rainwater collection bucket on the balcony also often want to know exactly how much water has collected inside. In this project, we’ll make a small tool that can be lowered into water to measure its depth. Connect the water level sensor to the ESP32 PLUS controller board, run the program, and then slowly dip the probe into the water.

## Required Components

Before you start, **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the wiring table, and make sure none are connected incorrectly. Only then power the controller board—do not skip this step.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Water level sensor](../media/KS0048.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Water level sensor ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses a water level sensor (KS0048) and the white LED module from Lesson 1 (the module’s LED S connects to GPIO2). As shown in the wiring diagram, **power the two modules separately, using 3.3V for both**: connect the water level sensor’s S to GPIO35, V to the POWER header’s 3V3, and G to GND; connect the white LED module’s V to 3V3. Do not connect either one to 5V, and no external power supply is needed.

> A quick note: Some batches of modules have S / V / G printed on them, while others have S / + / −. They mean the same thing: S is the signal, V (or +) is power, and G (or −) is ground. **Do not** interpret them as “positive and negative poles”; match the letters printed on the module and you won’t get it wrong.

This project does not require installing any libraries. The water level sensor outputs an analog voltage, so just use the `read analog pin` block to read it. No third-party library needs to be searched for and installed via “Tools → Manage Libraries.”

## Get to Know the Components

![Water level sensor pin diagram](../media/KS0048_pinout.png)

The image above shows the pin positions of the water level sensor. It consists of two parts: a long **probe board** (with rows of interleaved metal comb teeth) and a **small circuit board** soldered to its top. Three header pins extend from the circuit board: S, V, and G.

- Insert the probe board into the water with the tip pointing down. Make sure the **water level does not rise above the circuit board**; the circuit board itself is not waterproof.
- Connect the three header pins to the controller board using female-to-female jumper wires: S carries the signal, V supplies power, and G connects to ground. Do not leave any of them out.
- There are two faint markings at the top of the probe board that can give you a rough idea of how far it is submerged.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Water level sensor (KS0048) |
| Operating voltage | DC 3.3–5 V |
| Operating current | < 20 mA |
| Control signal | Analog |
| Sensing area dimensions | 40 × 16 mm |
| Operating temperature | 10 ℃ ~ 30 ℃ |
| Operating humidity | 10 % – 90 %RH (non-condensing) |

The module determines the water level from the conductive resistance of the water between the comb-shaped electrodes: the deeper it is submerged, the more conductive paths form between the electrodes, the lower the resistance, and the higher the S output. Readings may vary depending on the water’s conductivity; do not leave the sensor submerged for long periods.

Source of parameters: Cross-checked against the official keyestudio module English documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![Water level sensor schematic](../media/KS0048-1.gif)

![Water level sensor schematic](../media/KS0048-2.png)

That’s why tap water, rainwater, and water in soil can all conduct electricity, while purified water treated by reverse osmosis is almost nonconductive—a key point that you’ll experience firsthand when adjusting the program later.

This is the fundamental reason the sensor can “sense” the water level: it translates the water depth into a resistance value.

In this project, connect V to the POWER header’s 3V3 as shown in the wiring diagram. With 3.3V power, the S voltage cannot exceed the supply voltage, but the actual S output level and the voltages corresponding to dry/wet conditions must be measured with a multimeter after powering up (measure S relative to G). Do not use 5V in this lesson. Although the module’s official specifications support DC 3.3–5V, if you choose to power it with 5V, first measure the S pin while it is disconnected and verify that its voltage does not exceed 3.3V before connecting it to GPIO35.

The ESP32 has a 12-bit analog-to-digital converter (ADC), which works by “successive approximation”: it first guesses a middle value and compares it with the actual voltage; if the guess is too high, it guesses halfway lower, and if it is too low, it guesses halfway higher. After repeating this 12 times, it approaches the result. `read analog pin` returns a 12-bit raw code from 0 to 4095; **12-bit is the resolution, not the accuracy**. This lesson does not explicitly configure the ADC attenuation setting. The full-scale voltage, zero point, and linearity vary depending on the attenuation configuration, chip, and individual board, so raw values cannot be treated directly as precise voltages. `raw × 3.3 ÷ 4095` can only be called an “estimated voltage based on an assumed full-scale voltage.” To obtain a more accurate voltage, use a multimeter to measure the S pin voltage and perform a two-point calibration against the raw values. This project’s program uses raw values directly for display and threshold checks; raw values are neither water level in millimeters/centimeters nor volts or a percentage.

GPIO35, used in this project, belongs to the GPIO34 ~ GPIO39 group: it is input-only, cannot be used for output, and has no internal pull-up resistor, making it suitable for reading analog values.
## Wiring Instructions

With the power off, wire the components according to the table below, checking each wire carefully before powering up.

| Component Pin | Controller Board GPIO | Description |
| --- | --- | --- |
| Water level sensor S | GPIO35 | Analog signal output, connected to GPIO35, which is input-only and belongs to ADC1 |
| Water level sensor V | POWER header 3V3 | Connect to 3V3 as shown in the wiring diagram; do not connect to 5V. Measure the actual output amplitude of S with a multimeter after powering on (see Note 1) |
| Water level sensor G | GND | Must share a common ground; otherwise, readings will fluctuate erratically |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive module power pin; connect to the V column (3V3) in the io2 row of the ANALOG area; do not connect to 5V |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p21_wiring.png)

## Example Program

Program block screenshot:

![Program block diagram](../media/p21_program.png)

## Program Explanation

![Program block sections](../media/p21_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Water level sensor ready!`.

![Program block sections](../media/p21_part02.png)

- The main loop reads the water-level ADC raw code from GPIO35 (0–4095, uncalibrated, and not a water-level unit or voltage) and prints `Water level: value`.

![Program block sections](../media/p21_part03.png)

- If the raw reading multiplied by 0.1 is less than 30 (equivalent to raw < 300; this is an **ADC raw-code threshold**, not a 30% water level, not 30 mm, and not a voltage): GPIO2 outputs a HIGH level and prints `Low water! Please add water.`; otherwise (raw ≥ 300), it outputs a LOW level and prints ` -> water OK`; wait 0.5 seconds each cycle. Note the print order: `Water level: ` and raw have no line break, so `Low water!` immediately follows raw, making the serial line `Water level: 0Low water! Please add water.` (with no space and no `->` between them); ` -> water OK` has a leading space and an arrow. The threshold of 300 is an example based on experience and may vary with water conductivity, the power supply, and individual board differences. Set it again based on your own measured dry/wet raw values; if you need to calibrate the voltage, measure the S-pin voltage with a multimeter and compare it with raw for a two-point calibration. Do not treat raw directly as volts.

## Observed Results

After the upload succeeds, the KidsBlock serial monitor will first display a ready message `Water level sensor ready!`.

Then it prints a line every 0.5 seconds, for example, `Water level: 3071 -> water OK` (after `Water level:` is the **ADC raw code 0–4095**, not water-level millimeters/centimeters, a percentage, or voltage):

1. **When the sensor is in the air** (the comb teeth are completely dry), the raw code is close to 0, and after `× 0.1` it is below 30 (raw < 300): the white LED module connected to GPIO2 **lights up**, and the serial monitor prints `Water level: 0Low water! Please add water.` (note that there is no space or `->` between raw and `Low water!`).
2. **Slowly insert the comb teeth vertically into the water**. As the immersion depth increases, the raw code rises step by step. Once the raw code `× 0.1` is no longer less than 30 (raw ≥ 300), the other branch runs, the small LED **turns off**, and the line ending becomes ` -> water OK`.
3. **Pull the probe out**; the reading drops again. When `× 0.1` is below 30 (raw < 300), the small LED lights up again.
4. The higher the water level, the higher the raw code. If the number changes noticeably with the water level and the LED changes state accordingly, the experiment has succeeded. Raw is only an ADC count; it is not equal to the water-level height or a calibrated voltage, and it is not guaranteed to be linear. To obtain a calibrated voltage or water-level scale, measure the S-pin voltage with a multimeter, compare it with raw, and perform multipoint calibration.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p21_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting


**Problem: The serial monitor shows `Water level: ` but the value stays at 0, or does not rise even when immersed in water**
Cause: Module S is not connected to GPIO35, V is not connected to 3V3, G does not share a common ground, or the sensing board is not actually immersed up to the comb teeth.
Solution: Disconnect the power and check S→GPIO35, V→3V3 on POWER, and G→GND. Insert the comb teeth vertically into the water, and consider the water quality (pure water has poor conductivity, so the reading will barely change; try tap water instead). If necessary, first use a multimeter to check whether the voltage from S to G increases with immersion depth.

**Problem: The serial monitor has no output**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port. Whether the small LED lights up or turns off with dry/wet conditions can be used to determine whether the program is running.
