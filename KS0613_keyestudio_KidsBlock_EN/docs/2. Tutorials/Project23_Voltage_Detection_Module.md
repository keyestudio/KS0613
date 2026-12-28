# Project 23: Voltage Detection Module

## Overview

This project builds a small tool for “measuring voltage”: connect the voltage detection module to the ESP32 PLUS controller board, first measure the onboard 3V3, then reconnect it to an external DC power supply of about 10 V for comparison. The serial monitor will continuously print the estimated voltage value, which changes with the wiring.

## Required Components

Before you begin, **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the wiring table, and make sure none are connected incorrectly. Only then power the controller board. Do not skip this step. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×7 | Type-C USB cable ×1 |

| ![voltage detection module](../media/KS0275.jpg) | ![white LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Voltage detection module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is the ESP32 PLUS controller board. This project mainly uses the voltage detection module and the white LED module from Lesson 1 (the module LED's S connects to GPIO2). The voltage detection module **has no separate power cable**: VCC/GND are simply measurement terminals connected in parallel across the voltage being measured. The measured voltage comes from the power supply or voltage point under test (the red box in the diagram `LOAD` indicates the “voltage being measured”; this may be a separately prepared external power supply/battery, or, for the first experiment, the onboard 3V3 can be measured directly). Connect the white LED module's V separately to 3V3. No external power supply is needed to power the modules.

> Use the silkscreen on the actual module as the reference: connect VCC / GND to the positive and negative terminals of the voltage being measured, S is the signal output, G is signal ground, and NC is an unused pin that should be left unconnected.

## Get to Know the Components

The module has a row of five pins, labeled **VCC, GND, G, NC, S**:

- **VCC**: Positive terminal of the voltage being measured; in the two rounds of this lesson, connect it to the onboard 3V3 and then to an external DC power supply of about 10 V for comparison. For external measurements, connect it to the terminal being measured (≤15 V recommended).
- **GND**: Negative terminal of the voltage being measured; connect it to the negative terminal under test (connect to the controller board's GND for the first round).
- **G**: Ground for the signal output; it must share a common ground with the controller board.
- **NC**: Unused pin; leave it unconnected.
- **S** (Signal): Signal output; the voltage being measured is reduced by a factor of 5 before being output here.

![Voltage detection module pinout diagram](../media/KS0275_pinout.png)

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module's own power supply | None (sampling only; draws no power from the measured terminal) |
| Control signal | Analog |
| Module's rated measurement range (silkscreen `VCC<25V`) | DC 0 – 25 V, suitable only for 5 V ADC controller boards (in this case, S = 25 V ÷ 5 = 5 V) |

**The measurement range must be clearly distinguished (25 V cannot be used directly with ESP32 PLUS)**: The module's silkscreen rating of 0–25 V is designed for 5 V ADC controller boards. The ESP32 PLUS GPIO voltage tolerance and ADC input limit are within 3.3 V, so the S pin can reach a maximum of only 3.3 V. With a 5:1 voltage divider, the theoretical upper limit for the voltage being measured is `3.3 × 5 = 16.5 V`; moreover, the ADC full scale may not extend to 3.3 V (the actual usable upper limit depends on the attenuation configuration and measurements on the board), so the recommended maximum for experiments is **15 V**. If a rated 25 V is applied, the S pin will reach 5 V, directly exceeding the GPIO voltage tolerance and potentially damaging the chip. **Therefore, do not measure 25 V unless additional adaptation has been made**. This lesson first measures the onboard 3V3 (S≈0.66 V), then switches to an external power supply of about 10 V (S≈2.0 V) for comparison; both are below the limit.
## How It Works

The analog input pins on the ESP32 PLUS can safely withstand voltages in the range of approximately 0 ~ 3.3V.

According to the rules for series circuits, voltage is “divided” according to the resistance: a larger resistor gets a larger share of the voltage, and a smaller resistor gets a smaller share. This module uses an approximately 5:1 voltage divider, so the S pin voltage = voltage being measured ÷ 5:

| Voltage being measured, VCC | S pin voltage (ADC input) | For ESP32 PLUS |
| --- | --- | --- |
| 3.3 V | 0.66 V | Safe; introductory test for this project |
| 5 V | 1.0 V | Safe |
| 16.5 V | 3.3 V | Theoretical upper limit assuming a 3.3V full scale (raw full-scale code 4095; uncalibrated, so leave a margin) |
| 25 V | 5.0 V | **Exceeds GPIO voltage tolerance; do not connect directly** |

![Voltage detection module voltage divider schematic](../media/KS0275.png)

In KidsBlock, these three steps correspond to the “Read Analog Pin” block, the “Operators” block, and the “Serial Print” block. Drag these three blocks to build the same effect.

The voltage being measured enters the ADC only after approximately 5:1 voltage division, so the conversion must multiply by 5 (`raw × 3.3 ÷ 4095 × 5` in SB3). However, it must be made clear that **this is only an estimation formula assuming a 3.3V full scale**—`analogRead` returns a 12-bit raw code of 0–4095; 12-bit refers only to the resolution, and no attenuation level is explicitly configured in this lesson. The ADC's actual full scale, zero offset, nonlinearity, and the tolerances of the module's 30 kΩ/7.5 kΩ resistors will all cause the reading to deviate from the actual voltage.

The ADC quantizes 0～3.3V into 0～4095, with a resolution of about 0.8 mV. Because the chip has zero offset and nonlinearity, when accuracy is needed, two-point calibration can be performed using known voltages. The voltage being measured must never exceed the voltage divider limit. The module's GND must share a common ground with the main board; otherwise, the reading has no reference.
## Wiring Instructions

With the power off, connect the wires as shown in the table below. Check each wire to make sure there are no errors before powering on.

| Component Pin | Controller Board GPIO | Description |
| --- | --- | --- |
| Module VCC | No VCC (do not connect to a fixed onboard power supply) → positive terminal of the voltage being measured | Wherever it is connected is what it measures: connect VCC to the positive terminal of the voltage being measured (for the first round, you can temporarily connect it to the onboard 3V3 for a low-voltage comparison; in the second round, after disconnecting the power, connect it to the positive terminal of an external battery pack of about 10 V); ≤15 V is recommended, and 16.5 V must never be exceeded |
| Module GND | Negative terminal of the voltage being measured | In the first round, connect to controller board GND (forming the measurement circuit with 3V3); for external measurements, connect to the negative terminal of the power supply being measured |
| Module G | GND | Signal ground; it must share a common ground with the controller board |
| Module NC | Not connected | Unused pin; leave it unconnected |
| Module S | GPIO35 | Divided signal output, connected to an ADC1 channel; input only |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Module positive power terminal; connect to the V column (3V3) in the io2 row of the ANALOG area; do not connect to 5V |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p23_wiring.png)

Distinguish between “connecting the voltage being measured to VCC” and “sending 5V into a GPIO”: connecting VCC to an external source of about 10 V in the second round means the module measures 10 V; after 5:1 voltage division, S is only about 2.0 V, which can safely go to GPIO35 (when connected to the onboard 5V, S is about 1.0 V, which is also safe). The S pin output is 1/5 of the voltage being measured: 16.5 V corresponds to S=3.3 V, which is already the GPIO voltage tolerance limit, and the ADC full scale may be below 3.3 V, so you must leave a margin.

## Example Program

The program block screenshot is shown below:

![Program Block Diagram](../media/p23_program.png)

## Program Explanation

![Program Block Sections](../media/p23_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Voltage sensor ready!`.

![Program Block Sections](../media/p23_part02.png)

- The main loop reads the raw ADC code from GPIO35 (0–4095), calculates and prints `Measured: value V` according to `(reading × 3.3 ÷ 4095) × 5`. This is only an **estimated voltage assuming a 3.3V full scale** (uncalibrated; the actual ADC full scale/attenuation setting, nonlinearity, and voltage-divider resistor error will all cause deviations), and the serial output's `V` unit does not mean it has reached voltmeter accuracy. First, print `Measured: `, the value, and ` V` in sequence without a line break; then, based on the 4.5 V threshold, output ` -> LOW VOLTAGE` or ` -> OK` followed by a line break, so each line contains one complete result.

![Program Block Sections](../media/p23_part03.png)

- When the voltage estimated using the formula above is less than 4.5 V, turn on GPIO2 and print ` -> LOW VOLTAGE`; otherwise, turn it off and print ` -> OK`. Wait 0.5 seconds each cycle. The 4.5 V threshold is based on the estimation formula that assumes a full scale; before calibration, the actual trigger point may shift. For accurate undervoltage detection, calibrate first and then set the threshold (or set the threshold directly using the measured raw value).

## Observed Results

After uploading the program, open the KidsBlock serial monitor and set the baud rate to 115200. You will first see `Voltage sensor ready!`, followed by one line printed every 0.5 seconds:

`Measured: 10.11 V -> OK`

1. **First round: VCC connected to onboard 3V3, GND connected to GND**. The serial output `Measured` is an estimated value on the order of about 3 V (varies with the board and individual ADC), which is below 4.5 V; the white LED module lights up, and the line ends with ` -> LOW VOLTAGE`.
2. **Second round: Disconnect the USB cable to power off**, change VCC from 3V3 to the positive terminal of an external DC power supply of about 10 V (such as a battery pack, with its negative terminal sharing a common ground with GND), then power on again: the reading rises to around 10 V (the screenshot measurement is `Measured: 10.11 V -> OK`), which is above 4.5 V; the small light turns off, and the line ends with ` -> OK`. If you connect only the onboard 5V for comparison, the reading will be around 5 V, also above 4.5 V, and the small light will turn off.
3. Small fluctuations in the reading are normal. **Do not expect a fixed value or fixed accuracy**; for more reliable readings, first measure with a multimeter and perform two-point calibration, then retest with 3V3/5V or an external power supply of about 10 V. After the serial output continues printing, the initial `Voltage sensor ready!` will be pushed out of the window, so seeing only continuous `Measured:` lines is normal.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial Monitor Output](../media/p23_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting

**Issue: The serial monitor shows `Measured:`, but the value is always 0 or does not increase after switching to an external power supply**
Cause: Module S is not connected to GPIO35, G is not sharing a common ground, the two terminals of the voltage being measured are not connected correctly (VCC/GND are not connected across the power supply being measured and GND), or the signal is mistakenly connected to NC.
Solution: Power off and check S→GPIO35, G→GND, and that NC is unconnected; for the first round, confirm VCC→POWER 3V3 and GND→GND; for the second round, confirm VCC is connected to the positive terminal of the power supply being measured and that it shares a common ground with the negative terminal of that supply; if necessary, use a multimeter to measure the voltage from S to G (about 0.66 V for the 3V3 round, about 1.0 V for the 5V round, and about 2.0 V for the approximately 10 V round).

**Issue: The serial monitor has no output**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; whether the small light is on or off can be used to determine whether the program is running.
