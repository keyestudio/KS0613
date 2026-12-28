# Project 18: Temperature and Humidity Sensor

## Overview

There’s a small screen on the air conditioner remote at home. When the rainy season arrives, it warns that the room is too damp. When a flowerpot on the balcony dries out, someone might stick a moisture meter into the soil to check whether it needs water. How do these devices know “how much water is in the air and how hot it is”? In this project, we’ll connect a temperature and humidity sensor to the ESP32 PLUS controller board to make a small instrument that can read both temperature and humidity.

## Required Components

Before getting started, disconnect power from the controller board. Connect all the wires, check them against the wiring table, and only then power the controller board with a Type-C USB cable. The list below includes only the hardware and wires supplied in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Temperature and humidity sensor](../media/KS6033.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×3 | Type-C USB cable ×1 | Temperature and humidity sensor ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board; the main component used in this project is the temperature and humidity sensor. According to the wiring diagram, connect V to 5V in the POWER area, G to GND, and S to GPIO33. No external power supply is needed.

## Get to Know the Components

![Temperature and humidity sensor pinout](../media/KS6033_pinout.png)

When you get the module, don’t rush to connect the wires. Turn it over and look at the silkscreen in the light to confirm that the letter order matches the module you have. The temperature and humidity sensor is a module that combines temperature and humidity measurement. The board has only one surface-mount pull-up resistor and a small capacitor; temperature and humidity sensing and digitization are all performed inside the sensor. The S pin of the temperature and humidity sensor outputs a digital signal (single-wire bus). The DHT library handles the timing and conversion, and the program directly reads the temperature and humidity values.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | Nominal DC 5 V (in this lesson, connect to 5V according to the wiring diagram) |
| Control signal | Digital (single-wire bus) |
| Temperature measurement range | 0 – 50 ℃ (typical specification) |
| Humidity measurement range | 20 – 90 %RH (typical specification) |
| Sampling interval | Recommended ≥ 1 s (this lesson reads once every 2 s) |

The accuracy, response time, and other parameters given in the official documentation are typical reference values only and are not guaranteed. Actual readings are affected by individual component variations, supply voltage, ambient airflow, and installation location. Use 5V for the power supply as specified in the wiring diagram; operation with a 3.3V supply or the data line’s HIGH level is not guaranteed. See the wiring instructions for how to check the data-line pull-up and logic level.
## How It Works

![Temperature and humidity sensor schematic](../media/KS6033.png)

The image above is a schematic illustration of how the temperature and humidity sensor works. The sensor consists of a humidity-sensitive element, a temperature-measuring element, and a processing circuit.

Inside the sensor, the humidity-sensitive element and a resistor form a voltage-divider/measurement circuit. When the air humidity changes, the corresponding electrical signal changes as well.

The internal chip detects this voltage change and uses it to calculate the relative humidity of the air.

The processing circuit built into the sensor does three things: converts the measurement into digital form, adds a check byte, and then outputs the data one bit at a time according to the single-wire protocol.

The chip operates with typical timing: it distinguishes 0 from 1 by the duration of the HIGH level—after holding the signal LOW for about 50 microseconds, a HIGH level of about 26~28 microseconds indicates 0, while about 70 microseconds indicates 1.

Digital reading: a series of HIGH and LOW levels is read from the S pin and then parsed into temperature and humidity values. This process is handled in the background by the DHT extension/library: the block program uses the read temperature/humidity block (`KE_dht`, with MODE set to temperature/humidity), and the extension generates Arduino code that calls `dht.readTemperature()` and `dht.readHumidity()`.

There’s a small screen on the air conditioner remote at home. When the rainy season arrives, it warns that the room is too damp. When a flowerpot on the balcony dries out, someone might stick a moisture meter into the soil to check whether it needs water. How do these devices know “how much water is in the air and how hot it is”?
## Wiring Instructions

With the power disconnected, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Notes |
| --- | --- | --- |
| G | GND | Ground wire; it must be connected, or the signal will have no reference level |
| V | 5V in the POWER area | Connect to 5V in the POWER area according to the wiring diagram (5V), matching the module’s 5V power supply |
| S | GPIO33 | Single-wire data line, matching the pin (IO33) in the program’s “DHT initialization” block |

![Wiring diagram](../media/p18_wiring.png)

If it exceeds 3.3V, do not connect it directly to GPIO33. Add a voltage-divider resistor or a level converter, or switch to a 3.3V supply and retest before connecting. There is a surface-mount pull-up resistor on the board, but verify the resistor value, which power rail it pulls up to, and the actual idle HIGH level of S by testing the module you have: when powering it on for the first time, you can leave S disconnected and use a multimeter to measure the idle voltage from S to G.

## Example Program

The program blocks are shown below:

![Program block diagram](../media/p18_program.png)

## Program Explanation

![Program block breakdown](../media/p18_part01.png)

- Startup initialization: open the serial monitor at 115200, initialize the sensor using the “DHT initialization” block (select DHT11 as the type and IO33 for the pin), and print `DHT11 ready!`.

![Program block breakdown](../media/p18_part02.png)

- The main loop reads the DHT11 temperature and humidity and prints them in five parts in the serial monitor as `Temp: temperature C  Humidity: humidity %RH`, refreshing every 2 seconds.

- The program reads once every 2 seconds, which is more conservative than the common sampling interval of ≥1 s, giving the sensor time to convert the readings.

## Observed Results

After uploading the program, open the serial monitor in KidsBlock and change the baud rate in the lower-right corner to **115200**. If the first line appears garbled or incomplete when the window first opens, press the EN reset button on the development board (or upload the program again) to display everything correctly starting from `DHT11 ready!`.

If everything works correctly, a line of temperature and humidity readings will appear every 2 seconds:

> **How to interpret the readings**: The DHT11 temperature and humidity resolution is typically 1 ℃ / 1 %RH. Even if the serial monitor prints decimals such as `25.80`, these are only due to the library's return value and display format; they **do not represent an effective resolution of 0.01 ℃ / 0.01 %RH**. Interpret changes as integer-level changes. How quickly readings change depends on the individual component, ambient airflow, and installation position. This lesson does not guarantee a fixed response time or a fixed amount of change; observe the trend.

A few hands-on experiments you can try:

1. **Breathe on it**: Bring your mouth close to the module (without touching it) and gently breathe on it. The humidity reading will rise over the next few refreshes (the amount depends on the humidity of your breath and the distance, and no fixed value is guaranteed). After you stop, it will slowly fall as air circulates.
2. **Hold the module**: Gently hold the blue casing on the front of the module between two fingers. The temperature reading will slowly rise over a period of time, then slowly fall back down after you let go. The amount and time depend on room temperature, hand temperature, and how firmly you hold it; no fixed number of seconds or fixed amount of change is guaranteed.
3. **Place it near a window or air outlet**: Leave it in place for a while and see whether the **direction and trend** of the temperature and humidity changes follow the environment. Do not focus on a fixed number in any one row.

One line refreshes every 2 seconds; the commonly required sampling interval for the DHT11 is ≥1 s, so the reading interval in this lesson is sufficiently conservative. It is normal for readings to stay the same or change slowly. The screen should consistently display the complete `Temp: xx C Humidity: xx %RH` line (screenshot example `Temp: 25.80 C Humidity: 54.80 %RH`); the decimal places are for display only.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p18_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: The serial monitor shows `DHT11 ready!`, but the readings stay at 0, do not change, or show `nan`**
Cause: S is not connected to GPIO33 or the connection is poor, V/G are connected incorrectly, or the sensor is not ready because it is read too soon after power-up.
Solution: Turn off the power and check S→GPIO33, V→POWER 5V, and G→GND; push the jumper wires all the way in. After powering up, wait 1–2 seconds before checking the readings; do not use a reading interval shorter than 1 second.

**Problem: The serial monitor window has no output at all**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; if garbled text appears at startup, press EN to reset.

Safety tip: Always disconnect the power before connecting or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
