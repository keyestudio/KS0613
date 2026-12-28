# Project 20: Soil Moisture Sensor

## Overview

In this project, we’ll make a little tool that can “reach into the soil and feel around” to tell you whether the soil in a flowerpot is dry or wet. It’s simple: connect the soil moisture sensor to the ESP32 PLUS controller board, run the program, and then insert the probe into the soil in a flowerpot. The raw soil moisture readings and “dry/wet” prompts will keep appearing on your computer screen. Compare the readings in dry and wet soil, and you’ll see the difference at a glance.

## Required components

Before you begin, disconnect power from the controller board. Connect all the wires, check each one against the wiring table, and only then power the controller board with a Type-C USB cable. The list below includes only the hardware and wires included in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Soil moisture sensor](../media/KS0049.jpg) | ![Jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Soil moisture sensor ×1 | Jumper wires (female-to-female) ×6 |

| ![Type-C USB cable](../media/12600028.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Type-C USB cable ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses the soil moisture sensor and the white LED module from Lesson 1 (the module LED's S pin connects to GPIO2). The two modules are **powered separately, both using 3.3V**: connect the soil moisture sensor's V pin to 3V3 on the POWER header, and the white LED module's V pin to 3V3; neither connects to 5V, and no external power supply is needed.

## Get to know the components
The controller board and jumper wires have been used many times in earlier lessons. Here, we’ll introduce only the new component—the soil moisture sensor.

It looks like a little fork: there are two metal probes at the front and a small circuit board at the back, with three pins labeled **S, V, G** (S is signal, V is power, also written as VCC in the documentation, and G is ground). You don’t need to solder anything. Just connect one end of the jumper wires to S/V/G and the other end to the corresponding female header on the controller board.

![Soil moisture sensor pinout diagram](../media/KS0049_pinout.png)

When looking at the pinout diagram, remember: **S is signal, V is power (VCC), and G is ground (GND)**. The three pins are very close together, so align each wire with the controller board header one at a time. After connecting them, press each one gently to make sure it is fully inserted; don’t leave any loose connections.
### Technical specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V (this lesson uses 3.3V according to the wiring diagram) |
| Control signal | Analog |
| Output voltage | 0 – 2.3 V (KS0049 specifications: low when dry and higher when wetter; about 2.3 V when fully submerged) |
| Pin definitions | S (signal) / V (power, labeled VCC in the documentation) / G (ground, labeled GND in the documentation) |

Leaving the probes powered for a long time can cause electrolytic corrosion. It is recommended to power them only at the moment of measurement. Readings are affected by soil salinity, so they need to be calibrated using the actual soil sample.
## How it works

So what the sensor actually measures is not “moisture,” but the “resistance between the probes.” We then convert this resistance into moisture.

![ Schematic diagram](../media/KS0049.gif)

The controller board cannot measure resistance directly; it can only measure voltage.

So inside the module, the two probes act as a resistance that changes with moisture, forming a voltage divider with a resistor on the board. The voltage taken from the midpoint is sent to the S pin: the wetter the soil, the lower the resistance between the probes and the higher the S voltage; the drier the soil, the lower the S voltage. According to the KS0049 specifications, the S output range is **0–2.3 V**: close to 0 V when dry and about 2.3 V when fully submerged. In this lesson, the module's V pin is connected to 3.3V, so the S voltage will not exceed 3.3V and is within the ESP32 ADC input range.

The ESP32 PLUS analog input pins have an ADC (analog-to-digital converter) that returns a 12-bit raw code from 0 to 4095 with the default Arduino-ESP32 attenuation setting (usually 11 dB). **12-bit refers to the resolution, not the accuracy**; only when assuming a 3.3V full scale can raw be estimated as approximately corresponding to 0–3.3V. The actual full scale, zero point, and nonlinearity vary from chip to chip and board to board. `raw × 3.3 ÷ 4095` can only be called “an estimated voltage based on an assumed full scale”; without calibration, it cannot be treated as a measured voltage or an accuracy guarantee. This lesson's program prints the raw code directly and uses it for threshold checks. raw is neither a moisture percentage nor a voltage value.

The module is rated for a 3.3–5V supply. According to the official KS0049 specifications, the S output is **0–2.3 V** (about 2.3 V when fully submerged), low when dry and high when wet. This is also the basis for the program's “the lower the reading, the drier it is” rule. In this lesson, use 3V3 according to the wiring diagram: S will not exceed 3.3V, which is below the official rated maximum. There is no need to connect it to 5V or add a voltage divider to S.
## Wiring instructions

With the power disconnected, wire the components according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Soil moisture sensor S (signal output) | GPIO34 | Analog input pin; reads the ADC raw code 0–4095 corresponding to soil moisture (uncalibrated, not a moisture percentage); GPIO34 belongs to ADC1, is not affected by Wi-Fi, and is the most stable |
| Soil moisture sensor V (positive power, labeled VCC in the documentation) | POWER header 3V3 | Use 3V3 power according to the wiring diagram; do not connect to 5V. The S output is 0–2.3V according to the KS0049 specifications |
| Soil moisture sensor G (ground) | GND | They must share a common ground; otherwise, there is no voltage reference and readings will jump around |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive module power; connect to the V column of the io2 row in the ANALOG area (3V3), not 5V |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p20_wiring.png)

Wiring note: Connect the three wires to S / V / G respectively; do not reverse them. Do not hold the metal plates on the probe for a long time. Sweat on your hands is also a “conductor” and will cause the readings to shift.

## Example program

The program blocks are shown below:

![Program blocks](../media/p20_program.png)

## Program explanation

![Program blocks, segments](../media/p20_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial port to 115200, and print `Soil moisture sensor ready!`.

![Program blocks, segments](../media/p20_part02.png)

- The main loop reads the raw soil moisture value from GPIO34 and prints `Soil: value`.

![Program blocks, segments](../media/p20_part03.png)

- If the raw reading multiplied by 0.1 is less than 40 (equivalent to raw < 400; this is an **ADC raw-code threshold**, not 40% humidity or a voltage): GPIO2 outputs a HIGH level and prints ` -> dry, water me`; otherwise, it outputs a LOW level and prints ` -> moist, OK`. Wait 1 second after each cycle.

- **Calibrate the threshold for your own soil sample**: `× 0.1 < 40` simply expresses “raw < 400” as a decimal; 400 is an empirical example value, not a humidity unit or voltage. Calibration method: ① Suspend the probe in the air and read R_dry (approximately 0–160 in this example); ② Insert the probe into wet soil or water and read R_wet (approximately 440–490 in this example); ③ Take the midpoint of the two values, T = (R_dry + R_wet) ÷ 2 (for example, (100 + 470) ÷ 2 ≈ 285; for a more conservative setting, round down to 300); ④ Change the condition to `read analog pin 34 × 0.1 < T ÷ 10` (enter 30 for T=300, equivalent to raw < 300). Different soil types, salinity, and power supplies can all shift the raw value. Do not copy 400 without checking; when calibrating voltage, use a multimeter to measure the voltage between S and G and cross-check it against the serial raw value at two points. Do not treat raw values directly as volts or humidity percentages.

## Observed results

After the upload succeeds, open the KidsBlock serial monitor. You will first see `Soil moisture sensor ready!`. After that, one reading line will refresh every second, for example, `Soil: 526 -> moist, OK` (`Soil:` is followed by an **ADC raw code from 0 to 4095**, not a humidity percentage or volts):

1. **Measure the “dry” reading**: First suspend the module in the air, with neither probe touching anything. Once the reading stabilizes, record the number after `Soil:` as R_dry (the screenshot example shows 0–162, depending on the probe surface and ambient humidity).
2. **Measure the “wet” reading**: Put some soil in a cup, add water and mix it into wet mud, then insert both probes into it (bury about two-thirds of each probe). After two or three seconds, record R_wet (the screenshot example shows 419–486). According to the KS0049 specifications, the wetter it is, the higher the voltage and reading, so R_wet should be significantly greater than R_dry.
3. **Set the threshold**: Use T = (R_dry + R_wet) ÷ 2 to find the midpoint, then change 40 in the condition to T÷10 (for example, enter 30 when T=300). The example program's 400 (that is, 40) is only for demonstration and may not suit your soil sample.
4. **Check the LED**: When raw < T, the soil is judged to be dry, the white LED module connected to GPIO2 lights up, and the line ends with `-> dry, water me`; when raw ≥ T, the LED turns off and the line ends with `-> moist, OK`. If the value changes with the moisture level and the LED turns on and off accordingly, the experiment was successful.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p20_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The reading never changes (stays near 0 or near full scale), and changes in probe moisture make no difference**
Cause: Module S is not connected to GPIO34, V is not connected to 3V3, G does not share a common ground, or the probe is not actually in contact with the soil.
Solution: Disconnect the power and check S→GPIO34, V→POWER 3V3, and G→GND; insert about two-thirds of the probe into the soil and press gently so the metal plates make good contact with the soil; check whether raw changes significantly with moisture, then reset the threshold based on the measured R_dry / R_wet.

**Problem: No output in the serial monitor**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; check whether the LED turns on or off to determine whether the program is running.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
