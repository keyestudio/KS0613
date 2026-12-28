# Project 23: Voltage Detection Module

## Overview

A battery’s voltage drops when it is nearly depleted. In this project, connect the voltage detection module’s signal pin to GPIO35 and the white LED module to GPIO2. The program takes a reading every 0.5 seconds, calculates the measured voltage using the 5:1 voltage divider ratio, and prints `Measured: x.xx V -> ...`. When the measured voltage is below 4.5V, it turns on the white LED module and prints `LOW VOLTAGE`; otherwise, it turns it off and prints `OK`.

## Required Components

Before you begin, clear your desk and lay out the items below in a row. You have already used the development board, jumper wires, and USB cable in earlier lessons, so we will not introduce them again here. We will focus on the pins and input terminals of the voltage detection module.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×7 | Type-C USB cable ×1 |

| ![Voltage detection module](../media/KS0275.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Voltage detection module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The main board is an ESP32 PLUS development board. This project mainly uses the voltage detection module. For long-term operation, we recommend adding an external power supply and connecting it to the development board. The white LED module from Lesson 1 is also used (connect the module’s LED S pin to GPIO2).

Choose **female-to-female** jumper wires: the modules have male pins, and the development board has female headers, so both ends of the wires fit.

> ⚠️ Remember this one sentence: The module’s output is 1/5 of the measured voltage, while the development board’s ADC can only handle 3.3V. So **the measured voltage must not exceed 15V (and must absolutely not exceed 16.5V)**; exceeding this risks burning out the ADC pin.

## Get to Know the Components

We have already used the development board, jumper wires, and USB cable many times, so here we will meet only our new friend—the voltage detection module.

![KS0275 pinout diagram](../media/KS0275_pinout.png)

With the front of the module facing up, the silkscreen labels for the five pins in a row are VCC, GND, G, NC, and S. VCC and GND connect to the positive and negative terminals of the voltage being measured. S is the signal output—the wire that “tells the development board how many volts were measured.” G is signal ground, the reference zero point for all voltages. NC is an unused pin and does not need to be connected.

VCC and GND are the pair we “clip” onto a battery or power supply. Don’t confuse them with S/G when connecting the wires.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Voltage detection module |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Measurement range | DC 0 – 25 V (rated, for 5 V ADC development boards; ≤15 V recommended for ESP32 PLUS) |
| Voltage divider ratio | Approximately 5 : 1 (R1 30 kΩ / R2 7.5 kΩ) |

The measured voltage passes through a 5:1 voltage divider before reaching the ADC, so multiply the reading by 5 to calculate the voltage. The 0–25 V in the specifications is the module’s rated range when designed for a 5 V ADC development board. With ESP32 PLUS, the actual recommendation is **no more than 15 V, and absolutely no more than 16.5 V**; negative voltages must not be measured either.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

The voltage detection module does something very simple: it first reduces the voltage proportionally, then passes it to the ADC.

Inside, it is simply two resistors connected in series to form a “voltage divider circuit.”

![KS0275 schematic](../media/KS0275.png)

In this part of the schematic, the input voltage Vin is applied across two resistors connected in series, and the midpoint is brought out as S.

With a 5V input, S outputs 1V; with a 10V input, S outputs 2V; with a 16.5V input, S outputs 3.3V—exactly the upper limit of the development board’s ADC.

Step 2: Scale the pin voltage back up to the actual input voltage: measured voltage = pin voltage × 5

`adc = ADC(Pin(35))`: Tells the program, “I want to read the voltage on pin 35.” GPIO35 belongs to ADC1 and can only be used as an input, making it the safest choice for measurement.

The program converts the raw value to `measured = raw * 3.3 / 4095 * 5` (volts): when `measured < 4.5`, it turns on the white LED module connected to GPIO2 and prints `Measured: x.xx V -> LOW VOLTAGE`; otherwise, it turns the module off and prints `Measured: x.xx V -> OK`. It takes a measurement every 500 milliseconds.

Import Pin, ADC: controls pin levels; reads analog values.

`adc`: GPIO35 connects to the voltage detection module output, and `atten()` expands the measurement range to approximately 0–3.3V.

`LED_PIN = 2`: Connect the white LED module to GPIO2. `led` sets it as an output.

The ESP32 ADC is 12-bit, quantizing 0–3.3V into 0–4095, but it has zero-point offset and nonlinearity. For greater accuracy, you can calibrate it using two known voltages. The voltage-divider resistors also have tolerances. The measured voltage must never exceed the 16.5V upper limit, and the module and development board must share a common ground. The voltage-divider resistors reduce 16.5V to 3.3V. If the voltage-divider resistors are accidentally short-circuited, the GPIO will be exposed to the full measured voltage and be damaged. Long wires can easily introduce interference; you can connect a small capacitor between S and GND to smooth the readings.
## Wiring Instructions

The voltage being measured comes in through VCC/GND, the divided signal goes from S back to GPIO35, G shares the common ground, and NC is left unconnected.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Module VCC | No VCC (do not connect to the board's fixed power supply) → positive terminal of the voltage being measured | Positive terminal of the voltage being measured: for the first round, you can temporarily connect it to the board's 3V3 as a low-voltage comparison; for the second round, connect it to the positive terminal of an external battery pack of approximately 10 V |
| Module GND | Negative terminal of the voltage being measured | Negative terminal of the voltage being measured, also connected to GND |
| Module G | GND | Signal ground; it must share a common ground with the development board |
| Module NC | Not connected | Unused pin; leave it floating |
| Module S | GPIO35 | Divided signal output; connect to an ADC1 channel; input only |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ VCC must not exceed 15V (16.5V absolute maximum); otherwise, S will exceed 3.3V and damage the ADC. GPIO35 is input only. Both GND and G connect to GND.

![Wiring diagram](../media/p23_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the voltage detection module (GPIO35) and converts the reading into the measured voltage: when it is below 4.5V, it turns on the white LED module (GPIO2) and prints LOW VOLTAGE; otherwise, it turns the LED off and prints OK.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: voltage_detector
# Function: Measure voltage; LED on when measured voltage < 4.5V
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

adc = ADC(Pin(35))
adc.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Voltage sensor ready!")
while True:
    raw = adc.read()
    measured = raw * 3.3 / 4095 * 5
    if measured < 4.5:
        led.value(1)
        print("Measured: {:.2f} V -> LOW VOLTAGE".format(measured))
    else:
        led.value(0)
        print("Measured: {:.2f} V -> OK".format(measured))
    time.sleep_ms(500)
```

## Code Explanation





This program reads the voltage detection module (GPIO35) and converts the reading into the measured voltage: when it is below 4.5V, it turns on the white LED module (GPIO2) and prints LOW VOLTAGE; otherwise, it turns the LED off and prints OK.

**1. Initialize the voltage detection ADC and LED**

```python
from machine import Pin, ADC
import time

adc = ADC(Pin(35))
adc.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Voltage sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `adc`: GPIO35 connects to the voltage detection module output, and `atten()` expands the measurement range to approximately 0–3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: Convert the voltage and classify it using the 4.5V threshold**

```python
while True:
    raw = adc.read()
    measured = raw * 3.3 / 4095 * 5
    if measured < 4.5:
        led.value(1)
        print("Measured: {:.2f} V -> LOW VOLTAGE".format(measured))
    else:
        led.value(0)
        print("Measured: {:.2f} V -> OK".format(measured))
    time.sleep_ms(500)
```

*   `raw = adc.read()` reads the raw value from 0–4095, corresponding to 0–3.3V.
*   The module's voltage-divider ratio is 1:5, so first `raw * 3.3 / 4095` the actual voltage at the pin, then multiply by 5 to recover the measured voltage.
*   `measured < 4.5` identifies a low voltage: `led.value(1)` turns on and prints `LOW VOLTAGE`; otherwise, `led.value(0)` turns off and prints `OK`.
*   `time.sleep_ms(500)`: Measure and print once every 0.5 seconds.

## Experiment Results
After uploading the program, open the **Shell** window at the bottom of Thonny and set the baud rate to 115200. You will first see `MFY: soft reboot` and `Voltage sensor ready!`, then one line will be printed every 0.5 seconds. For example, the screenshot shows these actual readings:

`Measured: 9.52 V -> OK`

1. **When the measurement input is connected to an external DC power supply of approximately 9.5V** (such as a battery pack, with module VCC connected to the positive terminal and GND connected to the negative terminal and sharing a common ground with the development board), Measured is approximately 9.4–9.6V (actual reading in the screenshot: `9.52 V`). This is above 4.5V, so the white LED module on GPIO2 stays off, and the line ends with `-> OK`. If you connect only the board's 5V for comparison, the reading will be around 5V, also above 4.5V, and the small LED will be off.
2. **Unplug the USB cable**, change the module VCC connection from the external power supply to the board's 3V3 (leave GND unchanged), then plug the USB cable back in: the reading changes to around `Measured: 3.30 V -> LOW VOLTAGE`. Since it is below 4.5V, the small LED turns on.
3. The reading may fluctuate slightly; this is normal. If you can see the number change when you alter the wiring and the small LED respond to the threshold, the wiring and program have both worked successfully.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p23_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*

## Common Problems and Safety Tips

**Problem: The reading is always 0 and does not change at all**
Cause: The S wire is not fully inserted.
Solution: First check whether the wire connected to GPIO35 is pushed all the way in.

**Problem: The reading stays stuck at 4095**
Cause: The input voltage exceeds approximately 16V (after 5:1 division, it already exceeds 3.3V, and the reading reaches 4095).
Solution: Disconnect the power supply being measured immediately! Use a lower voltage and measure again.

**Problem: The reading differs considerably from the multimeter reading, or fluctuates wildly**
Cause: The common nominal voltage-divider ratio is 5.0.
Solution: Use the calibration technique above to calculate the actual ratio from a known voltage.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
