# Project 20: Soil Moisture Sensor

## Overview

Soil that is too dry or too wet in a flowerpot is difficult to grow plants in. In this project, connect the soil moisture sensor to GPIO34 and the white LED module to GPIO2: the program prints a raw reading once per second in the format `Soil: value -> ...`; when the reading is below 40 (rather dry), it turns off the white LED module and prints `dry, water me`; otherwise, it turns it on and prints `moist, OK`.

## Required Components

First, lay out the items needed for this project neatly on your desk. The soil moisture module has 3 pins, and inserting even one incorrectly will prevent it from giving the correct reading, so check the labels next to the pins before getting started. The development board, jumper wires, and USB cable have all been used in earlier lessons, so they will not be introduced again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Soil moisture sensor ](../media/KS0049.jpg) | ![White LED module ](../media/KS6001.jpg) |
| :---: | :---: |
| Soil moisture sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; this project mainly uses a soil moisture sensor. For long-term operation, it is recommended that you add an external power supply and connect it to the controller board; this project also uses the white LED module from Lesson 1 (the module's LED S pin connects to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

By the way, this tutorial uses **MicroPython** programming. You do not need to install any additional or third-party libraries—`machine` is included with the MicroPython firmware and can be used by importing it directly.

## Get to Know the Components

On the front of this module are two shiny metal probes. These are the parts that actually “go into the soil.” In addition to the probes, the board has a small circuit: a surface-mount resistor, several small capacitors, and usually a small chip visible on the back. The entire board has only 3 pins:

- **S**: Signal pin, which converts “how wet the soil is” into a voltage and outputs it;
- **V**: Power pin, connect to V;
- **G**: Ground pin, connect to GND.

![KS0049 Pinout Diagram](../media/KS0049_pinout.png)

The image above shows the module pinout. Check the silkscreen letters on the board. **Use the letters printed on the actual board you have**; the pin order may vary between batches, so always look down and check carefully before connecting it.

The metal on the probe surface is plated. Be gentle when inserting or removing it; do not bend it forcefully. If it bends or breaks, it will be unusable.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Output voltage | 0–2.3 V (about 2.3 V when fully immersed in water; the wetter it is, the higher the voltage) |
| Interface definition | Pin1 Signal / Pin2 GND / Pin3 VCC |

Leaving the probes powered for a long time can cause electrolytic corrosion, so it is recommended to power them only at the moment of measurement. The readings are affected by the soil's salt content, so calibration with the actual soil sample is required.
## How It Works

![KS0049 Schematic](../media/KS0049.gif)

The image above shows the module's equivalent internal circuit: the two probes act like a resistor Rx whose resistance changes with moisture. It is connected in series with a fixed resistor on the board, converting “changes in resistance” into “changes in voltage.”

A microcontroller cannot directly “read resistance”; it can only read voltage.

Positive supply V → two probes (this variable resistor Rx) → middle node S → fixed resistor → ground G

When the soil is dry, Rx is about 100kΩ, and the voltage at pin S = 3.3V × 10 / (100 + 10) ≈ 0.3V; when the soil is wet, Rx drops to 2kΩ, and the voltage at pin S = 3.3V × 10 / (2 + 10) ≈ 2.75V… Wait a moment, this example has the direction reversed, which shows that the actual direction depends on which side the fixed resistor is connected to in the module. It can indeed be opposite in different batches.

The ESP32 PLUS has a module inside called an ADC (analog-to-digital converter), which works like an “electronic ruler”: it divides the voltage range from 0V to 3.3V into 4096 equal parts (12 bits, range 0~4095).

Here's a pitfall that beginners are most likely to encounter: the ESP32 ADC input voltage must never exceed 3.3V, or the chip may be damaged.

Soil that is too dry or too wet in a flowerpot is difficult to grow plants in. In this project, connect the soil moisture sensor to GPIO34 and the white LED module to GPIO2: the program prints a raw reading once per second in the format `Soil: value -> ...`; when the reading is below 40 (rather dry), it turns off the white LED module and prints `dry, water me`; otherwise, it turns it on and prints `moist, OK`.

In the program, read the raw value from the soil moisture sensor (GPIO34): values below 40 are classified as dry, so turn off the white LED module (GPIO2) and print dry, water me; otherwise, turn it on and print moist, OK.
## Wiring Instructions

The overall idea is simple: the module has three wires—the signal goes to an analog pin, the power goes to 3V3 in the POWER area, and ground goes to GND. **Keep the development board powered off while wiring**; check everything after connecting the wires, then plug in the USB cable.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO34 | Analog input pin, reads the voltage corresponding to soil moisture; GPIO34 belongs to ADC1, which is not affected by Wi-Fi and is the most stable |
| V (positive power) | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| G (ground) | GND | A common ground is required; otherwise, there is no voltage reference and the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Wiring notes: connect the three wires in the order S / V / G, matching them one by one. **Do not connect them in reverse**. If V and G are reversed, the components on the module will heat up. It may not fail immediately, but the readings will be completely inaccurate. Do not hold the metal part of the probe for a long time; sweat on your hands is also a “conductor” and will cause the readings to shift. After wiring, gently pull each connector back to make sure it is firmly plugged in, then plug in the Type-C cable to supply power.

Check the wiring table above once more: S to GPIO34, V to V, and G to GND. Power it on only after confirming everything is correct.

![Wiring Diagram](../media/p20_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the raw value from the soil moisture sensor (GPIO34): values below 40 are classified as dry, so it turns off the white LED module (GPIO2) and prints dry, water me; otherwise, it turns the LED on and prints moist, OK.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: soil_moisture
# Function: Read soil moisture; LED off when raw < 40
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

soil = ADC(Pin(34))
soil.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Soil moisture sensor ready!")
while True:
    raw = soil.read()
    if raw < 40:
        led.value(0)
        print("Soil: {} -> dry, water me".format(raw))
    else:
        led.value(1)
        print("Soil: {} -> moist, OK".format(raw))
    time.sleep(1)
```

## Code Explanation





This program reads the raw value from the soil moisture sensor (GPIO34): values below 40 are classified as dry, so it turns off the white LED module (GPIO2) and prints dry, water me; otherwise, it turns the LED on and prints moist, OK.

**1. Initialize the soil moisture ADC and LED**

```python
from machine import Pin, ADC
import time

soil = ADC(Pin(34))
soil.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Soil moisture sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `soil`: GPIO34 is connected to the soil moisture sensor, and the ADC range is extended to about 0~3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: determine whether the soil is dry or wet using a threshold of 40**

```python
while True:
    raw = soil.read()
    if raw < 40:
        led.value(0)
        print("Soil: {} -> dry, water me".format(raw))
    else:
        led.value(1)
        print("Soil: {} -> moist, OK".format(raw))
    time.sleep(1)
```

*   `raw = soil.read()` reads the raw value in the range 0~4095.
*   `raw < 40` classify it as dry: `led.value(0)` turn off the light and print `dry, water me`; otherwise `led.value(1)` turn on the light and print `moist, OK`.
*   `time.sleep(1)`: Check once every 1 second.

## Experiment Results
After the upload succeeds, open the **Shell** window at the bottom of Thonny. You will first see `Soil moisture sensor ready!`. After that, one line of readings will refresh every second, for example `Soil: 49 -> moist, OK` (in the actual test, `Soil: 0/22 -> dry, water me` when dry and `46/47 -> moist, OK` when wet):

1. **Measure the “dry” reading**: First hold the module up in the air, with neither probe touching anything, and note the number after `Soil:` in the serial output.
2. **Measure the “wet” reading**: Get a cup, put some soil in it, add water and stir it into wet mud, then insert both probes (bury about two-thirds of each probe). Wait two or three seconds and note the new number. Compare the dry and wet readings; the difference will be obvious at a glance.
3. **Check the light**: When the reading is below 40, the white LED module connected to GPIO2 turns off, and the end of the line displays `-> dry, water me` to remind you that it needs watering. When the reading returns to 40 or above, the small light turns on, and the end of the line changes to `-> moist, OK`.
4. If the number changes and the light turns on and off accordingly, the experiment has succeeded. To adjust the boundary between “dry” and “wet,” change 40 in the condition `raw < 40` and upload the program again. If the dry/wet direction is reversed for your module, change `less than` to `greater than`.

![Thonny Serial Output](../media/p20_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The reading stays at 4095 or always displays 0, and does not change no matter what you do**
Cause: The line `soil.atten(ADC.ATTN_11DB)` has not been written.
Solution: First check whether the attenuation line has been included in the code.

**Problem: The values keep jumping up and down dramatically, making it impossible to see a trend**
Cause: First, the probe may not be making good contact.
Solution: Push the probe a little deeper into the soil.

**Problem: The soil is clearly very dry, but the serial output keeps printing `Soil: xxx -> moist, OK`, or the reverse happens**
Cause: The output ranges vary greatly between different modules and types of soil, so the threshold needs to be checked using the actual soil sample.
Solution: First, place the sensor in the air and then insert it into wet soil, checking the raw value in each case. The program's condition is `raw < 40` (that is, a raw value below 40 is considered dry). If the direction is reversed, change `<` to `>`.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
