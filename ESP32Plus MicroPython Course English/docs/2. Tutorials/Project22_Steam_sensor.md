# Project 22: Steam Sensor

## Overview

The steam sensor can detect the white vapor coming from a kettle spout when water is boiling. In this project, connect the steam sensor to GPIO34 and the white LED module to GPIO2: the program prints the raw reading `Steam: value -> ...` every 0.5 seconds; when the reading is greater than 500, the white LED module turns on and `STEAM DETECTED` is printed; when dry, it turns off and `dry` is printed.

## Required Components

First, neatly arrange the items you will use for this project on your desk. The steam sensor has only 3 pins, and if even one is inserted incorrectly, you will not get a reading, so check the silkscreen next to the pins before starting. The development board, jumper wires, and USB cable have all been used in previous lessons, so they will not be introduced again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Steam sensor module](../media/KS6048.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Steam sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The main control board is an ESP32 PLUS development board; this project mainly uses the steam sensor module. For long-term operation, it is recommended that you add an external power supply, connected to the main control board. The white LED module from Lesson 1 is also used (connect the module LED's S to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

![KS6048 Pinout Diagram](../media/KS6048_pinout.png)

The image above shows the pin locations of the steam sensor. Check the silkscreen on your module to confirm once more: the three pins are S, V, and G, in that order. This small part is its “nose”—moisture must reach this area for it to respond. - V (VCC): The positive power pin, which supplies power to the circuitry inside the module. - G (GND): The ground pin. It must share a common ground with the development board; otherwise, the measured voltage has no reference point and the readings will be erratic. The pin order may be S/V/G or G/V/S, depending on the manufacturer and production batch. If you connect it backward, you may get no readings at best, or burn out the module at worst.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module Model | Steam Sensor |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Detection Target | Moisture / mist condensation; increased conduction between parallel traces |
| Output Characteristic | The more moisture there is, the higher the output voltage |

Water droplets condensing can cause the reading to saturate. Simply wipe it dry after measuring to restore normal operation; it is not suitable for corrosive gases.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6048 Schematic](../media/KS6048.png)

The image above illustrates the detection principle of the steam sensor: moisture condenses on the moisture-sensitive layer, making the “path” between the two electrodes easier to conduct through.

There is also a fixed resistor inside the module, connected in series with this “variable resistor” to form a voltage divider.

The development board only needs to measure this voltage to determine how much moisture has collected on the humidity-sensitive layer—that is the whole secret behind “how it can measure.”

Why use V for power: ESP32 GPIO pins can only withstand 3.3V. If the module is powered by 5V, the output voltage on the S pin may approach 5V, and connecting it directly to a GPIO pin risks burning it out. Using V for power naturally limits the voltage on the S pin to a safe range.

What is a 12-bit ADC: The ESP32 has an internal “analog-to-digital converter” that divides the continuous voltage from 0 ~ 3.3V into 4096 levels (0 ~ 4095). The level number is the value read by `steam.read()`. The finer the divisions, the smaller the changes it can distinguish. Each level is about 3.3V ÷ 4095 ≈ 0.0008V.

`steam = ADC(Pin(34))`: Have the ESP32 measure the voltage on GPIO34 and return an integer from 0 ~ 4095. Note that GPIO34 belongs to ADC1 and can only be used as an input, not an output.

The program's condition is `raw > 500` (that is, the raw value is greater than 500): if true, turn on the white LED module connected to GPIO2 and print `Steam: xxx -> STEAM DETECTED`; otherwise, turn it off and print `Steam: xxx -> dry`. Take a measurement every 500 milliseconds.

The white vapor coming from a kettle spout while water is boiling can be detected by the steam sensor.

The exact values will vary depending on the room's humidity and the module's position; the key is to observe the “change.”
## Wiring Instructions

With the power off, connect the wires as shown in the table below: S to GPIO34, V to 3V3 in the POWER area, and G to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| S (signal output) | GPIO34 | Analog signal input; the development board reads values from 0 ~ 4095 here |
| V (positive power) | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| G (ground) | GND | Must share a common ground; otherwise, readings may fluctuate or remain at 0 |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Never mix up S / V / G, especially since connecting V to GND and G to 3.3V will damage the module. Push the jumper wires all the way in; do not insert them at an angle.

![Wiring diagram](../media/p22_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the raw value from the steam sensor (GPIO34): when it is greater than 500, it turns on the white LED module (GPIO2) and prints STEAM DETECTED; otherwise, it turns it off and prints dry.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: steam_sensor
# Function: Read steam level; LED on when raw > 500
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Steam sensor ready!")
while True:
    raw = steam.read()
    if raw > 500:
        led.value(1)
        print("Steam: {} -> STEAM DETECTED".format(raw))
    else:
        led.value(0)
        print("Steam: {} -> dry".format(raw))
    time.sleep_ms(500)
```

## Code Explanation





This program reads the raw value from the steam sensor (GPIO34): when it is greater than 500, it turns on the white LED module (GPIO2) and prints STEAM DETECTED; otherwise, it turns it off and prints dry.

**1. Initialize the steam sensor and LED**

```python
from machine import Pin, ADC
import time

steam = ADC(Pin(34))
steam.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Steam sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `steam`: GPIO34 connects to the steam sensor; `atten()` expands the measurement range to approximately 0–3.3 V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: Determine whether steam is present using a threshold of 500**

```python
while True:
    raw = steam.read()
    if raw > 500:
        led.value(1)
        print("Steam: {} -> STEAM DETECTED".format(raw))
    else:
        led.value(0)
        print("Steam: {} -> dry".format(raw))
    time.sleep_ms(500)
```

*   `raw = steam.read()` reads the raw value from 0–4095.
*   `raw > 500` indicates that steam has been detected: `led.value(1)` turns on and prints `STEAM DETECTED`; otherwise, `led.value(0)` turns off and prints `dry`.
*   `time.sleep_ms(500)`: Check once every 0.5 seconds.

## Experiment Results
After the upload succeeds, `Steam sensor ready!` will appear first in the serial window, followed by a reading every half second, for example, `Steam: 210 -> dry` (actual readings were `0/6/7 -> dry` when dry and `1703/1607 -> STEAM DETECTED` when breathing on it):

1. **On a dry desktop**: The value is fairly stable, usually below 500. The white LED module connected to GPIO2 stays off, and the line ends with `-> dry`.
2. **Gently breathe onto the sensor’s metal detection surface** (do not spit): The value after `Steam:` rises noticeably. When the reading exceeds 500, the line ends with `-> STEAM DETECTED`, and the small light turns on at the same time.
3. **After you stop breathing on it**: The moisture on the detection surface gradually dissipates, the value gradually drops, and the small light turns off accordingly.
4. Pour warm water into a cup, then place the sensor some distance above the cup’s opening so the steam can slowly drift toward it. You can see the same changes.

The exact values will vary depending on the room's humidity and the module's position; the key is to observe the “change.”

> View the steam readings `Steam: xxx -> dry / STEAM DETECTED` in the Shell at the bottom of Thonny.

![Thonny serial output ](../media/p22_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The serial monitor keeps printing `Steam: 0` or `Steam: 4095`, and breathing on it has no effect**
Cause: The S pin is connected incorrectly (it is connected to a non-ADC pin).
Solution: Check the positions of all three wires again.

**Problem: The numbers fluctuate wildly, jumping from 300 to 3000**
Cause: Poor contact at the pin headers or a broken wire inside a jumper wire.
Solution: Reinsert all three jumper wires firmly.

**Problem: The number barely changes after breathing on it**
Cause: Moisture is not reaching the humidity-sensing surface—the distance is too great.
Solution: Move closer, to about 5 cm.

Safety tip: Connect wires with the power off. Before plugging in or unplugging jumper wires, disconnect the USB cable first to avoid accidentally shorting V to G and damaging the module or development board.
