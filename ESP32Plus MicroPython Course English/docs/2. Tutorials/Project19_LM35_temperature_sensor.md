# Project 19: LM35 Temperature Sensor

## Overview

Air conditioners and water heaters use temperature sensors to detect room temperature. In this project, connect the LM35 temperature sensor to GPIO35: the program reads the pin voltage once per second, then converts it to degrees Celsius using the LM35’s 10mV/℃ scale and prints `Temperature: xx.xx C`. Hold the sensor in your hand or breathe on it, and the reading will rise; let go, and it will slowly return to room temperature.

## Required Components

First, neatly arrange everything you will need for this project on your desk. The LM35 module has only 3 pins, and if even one is connected incorrectly, you won’t get the correct reading, so check the silkscreen next to the pins before you begin. We have used the development board, jumper wires, and USB cable in previous lessons, so we won’t introduce them again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![LM35 temperature sensor module](../media/KS6035.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | LM35 temperature sensor module ×1 |

**Component Description**: The main controller is the ESP32 PLUS development board; this project mainly uses the LM35 temperature sensor module. For long-term operation, we recommend adding an external power supply yourself and connecting it to the development board. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

The LM35 temperature sensor is a linear temperature-measuring chip that converts temperature directly into voltage: for every 1 °C increase in temperature, the output increases by 10 mV; at 0 °C, the output is 0 V. No lookup table or calibration is needed. The module has three pins: S is the signal (analog voltage output), V is the power supply, and G is ground. It is small and responds quickly, making it suitable for collecting ambient temperature data and simple temperature alarms.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module Model | LM35 Temperature Sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control Signal | Analog (10 mV/℃ linear output) |
| Temperature measurement range | −40 ℃ ~ +110 ℃ |
| Measurement accuracy | ±0.25 ℃ (at 25 ℃) |
| Operating temperature | −10 ℃ ~ +50 ℃ (module level) |
| Module dimensions | 32 × 24 mm, 2.6 g |

Output voltage = temperature × 10 mV/℃, with no calibration required; when converting analog readings, note the differences in ADC bit width among development boards.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![LM35 Temperature Sensor Schematic](../media/KS6035.png)

![LM35 Pin Diagram](../media/KS6035_pinout.png)
The LM35 uses the physical properties of a semiconductor PN junction: the base-emitter voltage drop of a silicon transistor decreases steadily as the temperature rises.

Inside the chip, the voltage drops of two transistors operating at different current densities are subtracted to obtain a voltage that is proportional only to absolute temperature and is almost unaffected by process variations; the internal circuitry then removes the bias.

The result can be summed up in one easy-to-remember sentence: at 0℃, the output is 0V; for every 1℃ increase, the output increases by 10mV.

That is why the LM35 has been used as an educational sensor for so many years—it is linear and straightforward.

So, as long as we can accurately measure the voltage on the S pin, dividing it by 0.01V/℃ (that is, multiplying by 100) gives us the temperature in degrees Celsius.

The analog input pins on the ESP32 PLUS have an ADC (analog-to-digital converter) inside.

It works much like an electronic ruler: it divides the voltage range from 0 to 3.3V into 4096 equal parts (12 bits). Each part is about 3.3V ÷ 4095 ≈ 0.8mV. It then tells you “which part the current voltage falls into”; this part number is the raw value we read back with `adc.read()`.

Air conditioners and water heaters use temperature sensors to detect room temperature. In this project, connect the LM35 temperature sensor to GPIO35: the program reads the pin voltage once per second, then converts it to degrees Celsius using the LM35’s 10mV/℃ scale and prints `Temperature: xx.xx C`. Hold the sensor in your hand or breathe on it, and the reading will rise; let go, and it will slowly return to room temperature.
## Wiring Instructions

The overall idea is simple: one wire supplies power, one wire connects to ground, and one wire carries the signal. Connect S on the module to a pin on the development board that can read analog voltage, V to V, and G to GND. **The development board must be powered off when wiring**; after connecting everything and checking it, plug in the USB cable.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| LM35 S (signal) | GPIO35 | ADC1 channel; input only; reads analog values from 0 to 4095 |
| LM35 V (power) | 3V3 in the POWER section | Connect to 3V3 in the POWER section (3.3V) as shown in the wiring diagram, matching the GPIO logic level |
| LM35 G (ground) | GND | Must share a common ground; otherwise, readings may jump around or stay at 0 |

Wiring note: Check the labels printed on the module and **never mix up the S, V, and G positions**. Connecting V to GND and G to 3.3V will make the module heat up or even burn out. All GPIO pins on the development board use 3.3V logic; **do not connect 5V directly to GPIO35**. The LM35 output is at most 1.0V over the 0–100℃ range, which is well below 3.3V, so connecting it directly is safe. If your reading stays at 0 or is obviously unreasonable, first check whether V is receiving power. As shown in the wiring diagram, connect V to 3V3 in the POWER area. If the reading is low, first check the module specifications and power supply; do not connect it to a 5V pin without authorization. Push the jumper wires all the way in, not just halfway; poor contact can cause the readings to fluctuate dramatically.

![Wiring diagram](../media/p19_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the voltage from the LM35 (GPIO35) and converts it to degrees Celsius. It prints one line per second in the format Temperature: xx.xx C.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: lm35
# Function: Read the ambient temperature from LM35
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

lm35 = ADC(Pin(35))
lm35.atten(ADC.ATTN_11DB)

print("LM35 temperature sensor ready!")
while True:
    raw = lm35.read()
    temp = raw * 3.3 / 4095 * 100      # LM35: 10mV/C
    print("Temperature: {:.2f} C".format(temp))
    time.sleep(1)
```

## Code Explanation





This program reads the voltage from the LM35 (GPIO35) and converts it to degrees Celsius. It prints one line per second in the format Temperature: xx.xx C.

**1. Initialize the LM35 analog input**

```python
from machine import Pin, ADC
import time

lm35 = ADC(Pin(35))
lm35.atten(ADC.ATTN_11DB)

print("LM35 temperature sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `lm35`: Connect GPIO35 to the LM35 output pin. `atten()` expands the measurement range to about 0~3.3V.
*   Print a ready message when the device starts.

**2. Main loop: Convert voltage to temperature and print it**

```python
while True:
    raw = lm35.read()
    temp = raw * 3.3 / 4095 * 100      # LM35: 10mV/C
    print("Temperature: {:.2f} C".format(temp))
    time.sleep(1)
```

*   `raw = lm35.read()` reads a raw value from 0 to 4095.
*   The LM35 outputs 10 mV per degree Celsius, so `raw * 3.3 / 4095` obtains the voltage (V), then multiplies it by 100 to get the temperature in degrees Celsius.
*   `{:.2f}` prints the temperature to two decimal places.
*   `time.sleep(1)`: Sample and print once per second.

## Experiment Results
After the upload succeeds, open the serial window and set the baud rate to 115200. You will first see a ready message `LM35 temperature sensor ready!`.

Then a line of temperature readings will appear every second, for example `Temperature: 24.61 C` (the value will vary with the environment):

1. **At room temperature**: The number depends on the surroundings and fluctuates slightly (the actual reading was 14.26–17.89 ℃, and the fluctuation is usually no more than 0.5℃).
2. **Pinch the small black tube of the LM35 with your fingers** (for about 10 seconds): The temperature reading will slowly rise, usually to around 30℃, because it takes a little time for the heat from your fingers to reach the chip.
3. **Breathe on it**: The reading will rise noticeably faster.
4. **Release it**: The reading will slowly fall back to around room temperature over several dozen seconds. This process of “rising first, then slowly falling” shows that the sensor is truly following changes in its surroundings.

> View the temperature readings `Temperature: xx.xx C` in the Shell at the bottom of Thonny; there is no need to set a separate serial baud rate.

![Thonny serial output ](../media/p19_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The reading is always 0, or stays stuck at 4095, and the temperature shows 0℃ or above 100℃**
Cause: In most cases, this is a wiring problem—the S and V pins are swapped, V is not connected to 3V3 in the POWER section and is instead left unconnected, or G is not connected to a common ground.
Solution: Check the wiring table and reconnect each wire one by one.

**Problem: The temperature is several degrees higher or lower than the actual room temperature, for example, it shows 28℃ when the room is 22℃**
Cause: The ESP32 ADC itself has nonlinear errors.
Solution: A high reading is often caused by the module being near a heating element or the development board. Move it farther away first; you can also pinch the sensor with your fingers and see whether the reading rises noticeably.

**Problem: The value fluctuates wildly, jumping between 24℃ and 31℃**
Cause: Poor contact in the jumper wires or pin headers.
Solution: Unplug and reconnect all three jumper wires.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
