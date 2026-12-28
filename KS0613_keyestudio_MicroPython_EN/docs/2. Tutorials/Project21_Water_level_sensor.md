# Project 21: Water Level Sensor

## Overview

Fish tanks and water heaters need to know whether the water level is high enough. In this project, connect the water level sensor to GPIO35 and the white LED module to GPIO2. The program prints a raw reading every 0.5 seconds in the format `Water level: value -> ...`; when the reading is below 300 (water shortage), it turns off the white LED module and displays `Low water! Please add water.`; otherwise, it turns it on and prints `water OK`.

## Required Components

First, arrange the items needed for this project neatly on your desk. The water level sensor has only 3 pins, and if you plug even one in incorrectly, it will not give a correct reading, so check the silkscreen next to the pins before you begin. We have already used the development board, jumper wires, and USB cable in previous lessons, so we will not introduce them again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Water Level Sensor](../media/KS0048.jpg) | ![White LED Module](../media/KS6001.jpg) |
| :---: | :---: |
| Water level sensor ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS development board; this project mainly uses a water level sensor. For long-term operation, we recommend adding an external power supply and connecting it to the controller board. This project also uses the white LED module from Lesson 1 (the module's LED S pin connects to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

One thing to note in advance: this module **does not have a library file**. The `machine` module in MicroPython is built into the firmware, so there is no need to look for anything in “Manage Libraries.” To use the ADC function, just write one line: `from machine import ADC`.

## Get to Know the Components

![KS0048 Pinout Diagram](../media/KS0048_pinout.png)

The image above shows the pin locations for this module. The letters S, V, and G are printed on the board next to the pin header, so check them before wiring. It looks very similar to the soil moisture sensor we used in Lesson 20, but it has a different purpose—the soil moisture sensor is inserted into the soil, and current flows between its probes through the water in the soil. Its two probes are actually two metal plates. The deeper they are submerged, the more water participates in conduction, and the lower the resistance between the two metal plates becomes. The module converts this change in resistance into a change in voltage and outputs it from the S pin for us to read.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Water level sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | < 20 mA |
| Control signal | Analog |
| Sensing area dimensions | 40 × 16 mm |
| Operating temperature | 10 ℃ ~ 30 ℃ |
| Operating humidity | 10 % – 90 %RH (non-condensing) |

The water level is determined by the conductivity between the plates. Readings will vary with the water's conductivity; do not leave it immersed in water for long periods.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS0048 schematic](../media/KS0048-1.gif)

![KS0048 schematic](../media/KS0048-2.png)

The diagram above shows the principle inside the module: the two probes act like a “resistor that changes with the water level.” They are connected in series with a fixed resistor to form a voltage divider, and the voltage at the midpoint is taken from the S pin.

Inside the module, the probes are connected in series with a fixed resistor between V and G.

The lower the probe resistance (the more water), the lower the voltage across it; the voltage across the fixed resistor is higher.

Note that the voltage-divider arrangement may be the exact opposite in modules from different production batches: the more water there is, the lower the voltage may be.

Also, GPIO34, 35, 36, and 39 can only be used as inputs, not outputs, making them ideal for connecting to a sensor's analog output.

Fish tanks and water heaters need to know whether the water level is high enough. In this project, connect the water level sensor to GPIO35 and the white LED module to GPIO2. The program prints a raw reading every 0.5 seconds in the format `Water level: value -> ...`; when the reading is below 300 (water shortage), it turns off the white LED module and displays `Low water! Please add water.`; otherwise, it turns it on and prints `water OK`.

In the program, read the raw value from the water level sensor (GPIO35): if it is less than 300, consider the water level low, turn off the white LED module (GPIO2), and prompt the user to add water; otherwise, turn it on and print water OK.

Import Pin, ADC: controls pin levels; reads analog values.

`water`: Connect GPIO35 to the water level sensor. `atten()` expands the measurement range to about 0~3.3V.

`LED_PIN = 2`: Connect the white LED module to GPIO2. `led` sets it as an output.
## Wiring Instructions

The overall idea is simple: use two wires to power the sensor (V to 3V3 in the POWER area, G to GND), and one wire for the signal (S to GPIO35). Disconnect the development board from power before connecting the wires.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Water level sensor S | GPIO35 | Analog signal output; connect to GPIO35, which is input-only and belongs to ADC1 |
| Water level sensor V | 3V3 in the POWER area | As shown in the wiring diagram, connect to 3V3 (3.3V) in the POWER area, matching the GPIO logic level |
| Water level sensor G | GND | Must share a common ground, or the readings will fluctuate wildly |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Notes:

1. **As shown in the wiring diagram, connect V to 3V3 in the POWER area, G to GND, and S directly to GPIO. Do not connect to 5V.**
2. Reversing the three wires will not burn anything out immediately, but the readings will definitely be wrong: S connected to GND will always read 0, and S connected to 3V3 will always read around 4095.
3. Point the probe board downward and the circuit board upward. **The water level must not rise above the circuit board**; that part is not waterproof.
4. When inserting jumper wires, hold the plastic housing and push it in. Do not pull on the wire itself—the header pins are very thin, and pulling can break the wire.

After connecting everything, check it against the table once more: S → 34, V → 3V3, G → GND. Once you have confirmed everything is correct, connect the Type-C USB cable to power it on.

![Wiring diagram](../media/p21_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the raw value from the water level sensor (GPIO35): a value below 300 is considered insufficient water, so the white LED module (GPIO2) turns off and prompts you to add water; otherwise, it turns on and prints water OK.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: water_level
# Function: Read water level; LED off when raw < 300
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

water = ADC(Pin(35))
water.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Water level sensor ready!")
while True:
    raw = water.read()
    if raw < 300:
        led.value(0)
        print("Water level: {} -> Low water! Please add water.".format(raw))
    else:
        led.value(1)
        print("Water level: {} -> water OK".format(raw))
    time.sleep_ms(500)
```

## Code Explanation





This program reads the raw value from the water level sensor (GPIO35): a value below 300 is considered insufficient water, so the white LED module (GPIO2) turns off and prompts you to add water; otherwise, it turns on and prints water OK.

**1. Initialize the water level sensor and LED**

```python
from machine import Pin, ADC
import time

water = ADC(Pin(35))
water.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Water level sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `water`: GPIO35 connects to the water level sensor, and `atten()` expands the measurement range to approximately 0–3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.
*   Print a ready message when the device starts.

**2. Main loop: Determine the water level using the threshold of 300**

```python
while True:
    raw = water.read()
    if raw < 300:
        led.value(0)
        print("Water level: {} -> Low water! Please add water.".format(raw))
    else:
        led.value(1)
        print("Water level: {} -> water OK".format(raw))
    time.sleep_ms(500)
```

*   `raw = water.read()` reads the raw value from 0 to 4095.
*   `raw < 300` determines that there is insufficient water: `led.value(0)` turns off and prints `Low water! Please add water.`; otherwise, `led.value(1)` turns on and prints `water OK`.
*   `time.sleep_ms(500)`: Read once every 0.5 seconds to avoid flooding the serial output.

## Experiment Results
After the upload succeeds, a ready message `Water level sensor ready!` will first appear in the **Shell** window at the bottom of Thonny.

Then one line will be printed every 0.5 seconds, for example, `Water level: 1123 -> water OK` (when dry, the actual reading was `0/29/101/157 -> Low water! Please add water.`):

1. **When the sensor is in the air** (the comb teeth are completely dry), the reading is close to 0 and below 300: the white LED module connected to GPIO2 **turns off**, and the end of the line shows `Low water! Please add water.`.
2. **Slowly insert the comb teeth vertically into the water**. As the immersion depth increases, the reading rises step by step. Once the reading reaches 300 or higher, the small light **turns on**, and the end of the line changes to `-> water OK`.
3. **Pull the probe out**. The reading drops again, and when it goes below 300, the small light turns off again.
4. The higher the water level, the higher the reading. If the number changes noticeably with the water level and the light changes state accordingly, the experiment is successful.

![Thonny serial output](../media/p21_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The number in the serial output stays at 0 or stays at 4095 without changing.**
Cause: Either the wire is connected to the wrong position (S is not connected to GPIO35).
Solution: Turn off the power and check the S, V, and G wires against the wiring table again.

**Problem: The reading keeps jumping around, fluctuating by several hundred.**
Cause: Poor probe contact, bubbles in the water, or loose jumper wires.
Solution: Rinse the probe in clean water, wipe it dry, and insert it again.

**Problem: The number gets smaller after inserting the probe into water, contrary to expectations.**
Cause: The voltage divider wiring differs between module batches.
Solution: No hardware changes are needed.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
