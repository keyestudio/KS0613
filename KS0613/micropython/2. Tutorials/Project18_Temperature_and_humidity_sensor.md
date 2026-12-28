# Project 18: Temperature and Humidity Sensor

## Overview

The temperature and humidity meter hanging on the wall can measure temperature and humidity at the same time. In this project, connect the data pin of the DHT11 temperature and humidity module to GPIO33. The program reads it every 2 seconds and prints one line to the serial port: `Temp: temperature C  Humidity: humidity %RH`. Breathe on it or hold the module in your hand, and the numbers will change.

## Required Components

First, neatly lay out everything you will need for this project on your desk. The temperature and humidity module has only 3 pins, and if even one is plugged in incorrectly, it will not return readings, so check the markings beside the pins before you begin. We have already used the development board, jumper wires, and USB cable in previous lessons, so we will not introduce them again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Temperature and humidity sensor module](../media/KS6033.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | Temperature and humidity sensor module ×1 |

**Component description**: The controller board is an ESP32 PLUS development board; the main component used in this project is the temperature and humidity sensor module. For long-term operation, we recommend adding an external power supply yourself and connecting it to the controller board. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

Hold the module and take a look: the small white casing has a ring of closely spaced tiny holes. These are “breathing holes” that let air in and out. The actual humidity-sensitive element and temperature-sensing element are hidden inside. Turn it over and look at the back. The three pins are labeled S, V, and G, in that order:

- **S** is signal; all data is read through this pin, so one wire is enough;
- **V** is positive power; connect it to V on the development board;
- **G** is ground; connect it to GND.

Note that this is different from the photoresistor, sound, and flame modules in previous lessons: those modules read “continuously varying voltage,” while  sends “a string of digital codes.” So it must be plugged into a regular GPIO pin, and the reading method changes from reading analog voltage to using the DHT-specific read function (after `sensor.measure()`, take `temperature()` / `humidity()`). We will explain this difference in the next section.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Temperature and humidity sensor (DHT11) |
| Operating voltage | DC 5 V |
| Control signal | Digital (single-wire bus) |
| Temperature range | 0 – 50 ℃, accuracy ±2 ℃ |
| Humidity range | 20 – 90 %RH, accuracy ±5 %RH |
| Sampling period | ≥ 1 s (DHT11 can be read at most once per second) |

DHT11 actually supports 3.3–5.5 V and can be driven directly by a 3.3 V board. Single-wire bus timing is sensitive to delays, so the interval between two readings must be ≥1 s; otherwise, a failure value is returned.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6033 schematic](../media/KS6033.png)

The figure above is an equivalent schematic of the inside of this module: it is actually a combination of two components and a small chip.

Inside the module, this humidity-sensitive resistor is connected in series with a fixed resistor to form a voltage divider, turning the ambient humidity into a voltage.

Here is the key step: there is also a very small processing chip inside the module. It continuously “translates” each of these two voltages into a number, then packages them into a data frame and sends it out through the S pin.

That’s why sometimes the program reports “Read failed”—it isn’t broken; the checksum didn’t pass.

There’s one more thing: the S wire is bidirectional. Normally, a pull-up resistor keeps it at a HIGH level.

![KS6033 Pinout Diagram](../media/KS6033_pinout.png)

The temperature and humidity meter hanging on the wall can measure temperature and humidity at the same time. In this project, connect the data pin of the DHT11 temperature and humidity module to GPIO33. The program reads it every 2 seconds and prints one line to the serial port: `Temp: temperature C  Humidity: humidity %RH`. Breathe on it or hold the module in your hand, and the numbers will change.

If everything is working properly, a line of temperature and humidity readings will appear every 2 seconds:

A complete line like `Temp: xx C  Humidity: xx %RH` will appear steadily on the screen (for example, `Temp: 24 C  Humidity: 79 %RH` (actual readings: 24～28 ℃, 79～95 %RH)); the numbers will vary slightly with the environment.

If no readings appear on the screen at all, first check the wiring and whether the extension library has loaded, then turn to the next section for troubleshooting.
## Wiring Instructions

With the power off, connect the wires according to the table: G to GND, V to 5V in the POWER area, and S to GPIO33.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| G | GND | Ground wire; this must be connected, or the signal will have no reference level |
| V | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram, matching the module’s 5V power supply |
| S | GPIO33 | Single-bus data wire, corresponding to `#define DHTPIN 33` in the program |

⚠️ Never connect V and G the wrong way around; push the jumper wires all the way in; keep the data wire as short as possible and don’t wrap it around the power wires. (Identify the letters, not the positions.)

![Wiring Diagram](../media/p18_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the DHT11 (GPIO33) every 2 seconds and prints Temp: temperature C  Humidity: humidity %RH to the serial console.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: dht11
# Function: Prints temperature and humidity every 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import dht
import time

sensor = dht.DHT11(Pin(33))

time.sleep(1)
print("DHT11 ready!")
while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print("Temp: {} C  Humidity: {} %RH".format(t, h))
    except OSError:
        pass
    time.sleep(2)
```

## Code Explanation





This program reads the DHT11 (GPIO33) every 2 seconds and prints Temp: temperature C  Humidity: humidity %RH to the serial console.

**1. Initialize the DHT11 and wait for it to stabilize**

```python
from machine import Pin
import dht
import time

sensor = dht.DHT11(Pin(33))

time.sleep(1)
print("DHT11 ready!")
```

*   Import Pin: controls the pin level.
*   Import the dht driver to read the DHT11 temperature and humidity.
*   Import the time module for delays and timing.
*   `sensor`: Connect the DHT11 data pin to GPIO33.
*   First `time.sleep(1)` and wait for the sensor to stabilize after power-on, then print `DHT11 ready!`.

**2. Main loop: Read and print temperature and humidity**

```python
while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print("Temp: {} C  Humidity: {} %RH".format(t, h))
    except OSError:
        pass
    time.sleep(2)
```

*   Use `try ... except OSError` around the reading: if a read fails occasionally, skip this cycle so the program doesn’t crash.
*   `sensor.measure()` triggers a measurement, then `temperature()` and `humidity()` get the temperature and humidity, and `format()` combines them into a line to print.
*   `except OSError: pass`: Ignore read errors and try again in the next cycle.
*   `time.sleep(2)` at the end of the loop: Read once every 2 seconds, meeting the DHT11 sampling interval.

## Experiment Results
After uploading the program, open the **Shell** window at the bottom of Thonny. Change the baud rate in the lower-right corner to **115200**. **Important**: After opening the monitor, be sure to press the EN reset button on the development board once, or upload the program again. Otherwise, you may see a screen full of gibberish—the controller started sending data long ago, and the monitor joined halfway through, so it can’t catch the transmission.

If everything is working properly, a line of temperature and humidity readings will appear every 2 seconds:

Here are a few hands-on experiments you can try:

1. **Breathe on it**: Bring your mouth close to the module (don’t touch it) and gently breathe on it. The humidity reading will rise noticeably, for example, jumping from 48 to above 60, then gradually falling as the air moves around. This shows that the module is really “sensing” the air.
2. **Pinch the module**: Gently hold the component area on the front of the module between two fingers. Your body heat will warm it, and the temperature reading will gradually climb. You can usually see it rise by 1～2 ℃ within a few seconds. Let go, and it will slowly drop again.
3. **Put it by a window**: Move the whole device to a window or near an air conditioner vent and leave it there for a minute or two. You’ll see the temperature and humidity change with the environment.

A complete line like `Temp: xx C  Humidity: xx %RH` will appear steadily on the screen (for example, `Temp: 26.00 C  Humidity: 55.00 %RH`); the numbers will vary slightly with the environment.

If no readings appear on the screen at all, first check the wiring and whether the extension library has loaded, then turn to the next section for troubleshooting.

![Thonny Serial Output](../media/p18_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The serial console keeps printing “Read failed,” and no numbers can be read**
Cause: One of the S, V, or G wires isn’t pushed all the way in.
Solution: Turn off the power, then check the three wires against the wiring table again.

**Problem: Readings are available, but they’re almost exactly the same each time, and breathing on the sensor has no effect**
Cause: Either the interval between readings is too short for the DHT11 to update its data, or the sensor is too far from your mouth.
Solution: This project’s program reads once every 2 seconds (meeting the DHT11 sampling interval of ≥1 second). Breathe on the sensor and wait two or three seconds before checking. Also, the program wraps the read operation in `try / except OSError`, so an occasional failed read is skipped without printing; it’s normal for the Shell to be missing a line.

**Problem: The humidity reading occasionally jumps into the 90s or suddenly becomes 0, and is very unstable**
Cause: The module is too far from the development board, and the long wires introduce interference.
Solution: Place the module as close to the development board as possible.

Safety tip: Always disconnect the power before connecting V and G; reversing V/G will make the module heat up rapidly. Although it generally will not catch fire, the components may be damaged immediately.
