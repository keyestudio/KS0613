# Project 39: Smart Fire-Extinguishing Fan

## Overview

In this project, we’ll use a flame sensor, a small fan, and a color-changing light to make a smart fire-extinguishing fan. We’ll connect these three components to the ESP32 PLUS controller board and run a program we’ve written. When you bring a lighter close to the sensor, the small fan will immediately start spinning and blow air, and the light will change from green to red. Move the flame away, and the fan will stop and the light will turn green again.

## Required Components

Before you start, a reminder: **Do not plug in the Type-C USB cable yet**. Connect all the wires and check them one by one against the table below. Once you’ve confirmed everything is correct, power on the controller board. When plugging or unplugging jumper wires while the board is powered, the wire ends can easily touch adjacent pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Female-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×11 | Type-C USB cable ×1 |
| ![Flame sensor module](../media/KS6020.jpg) | ![130 motor module](../media/KS6038.jpg) | ![RGB module](../media/KS6074.jpg) |
| Flame sensor module ×1 | 130 motor module ×1 | RGB module ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the flame sensor module, 130 motor module, and RGB module. For long periods of operation, we recommend adding an external power supply and connecting it to the controller board.

Here are the key specifications of the three modules. Comparing them with the code later will make things clearer:

| Component | Operating voltage | Measurement range / output | Accuracy / resolution | Interface type | Pin definitions |
| --- | --- | --- | --- | --- | --- |
| Flame sensor  | 3.3V ~ 5.0V | Can detect infrared light in the 760nm ~ 1100nm band; analog output is approximately 0 ~ 3.3V (varies with the power supply and module batch; verify by measurement) | Read by the ESP32’s 12-bit ADC: 4096 raw codes (0~4095) indicate resolution only; assuming a 3.3V full scale, this works out to approximately 0.8 mV/code. This is an uncalibrated estimate, not a guarantee of accuracy | Analog output + digital output | V (power), G (ground), A (analog, may be labeled A0/AO on the actual module), D (digital, not used) |
| 130 motor module  | 3.3V ~ 5V (motor rated for 3 ~ 6V) | Duty cycle of 0 ~ 255 corresponds to stopped through full speed | 8-bit PWM speed control | IN+ for speed control, IN- for direction | V (power), G (ground), IN+ (speed control), IN- (direction) |
| RGB module  | 3.3V ~ 5V | Three independent PWM channels, 0 ~ 255 per channel | 8-bit color levels | Three PWM inputs | GND (common ground), R (red), G (green), B (blue) |

> Tip: If your flame sensor module has only 3 pins (V, G, A), it means that only the analog output is exposed. The wiring is the same: connect A to the controller board and leave pin D unused.

## How It Works

Each of the three modules in this project has its own job: the flame sensor is responsible for “detecting fire,” the motor for “blowing air,” and the RGB light for “indicating status.”

How the flame sensor detects fire: it works using a photodiode that is sensitive to infrared light.

![Flame sensor schematic](../media/KS6020.gif)

The ESP32 PLUS controller board uses PWM (pulse-width modulation) for control: the greater the proportion of time that the signal is HIGH during each cycle, the higher the average voltage supplied to the motor, and the faster it spins.

![130 motor module schematic](../media/KS6038.gif)

How the RGB light indicates status: a standard RGB module has three independent LEDs inside. The R, G, and B wires each control one color. The module has a common cathode, and each LED lights up when given a HIGH level.

Fire detected → red light + fan spinning; no fire → green light + fan stopped. This switching is stable. If it keeps triggering, the threshold of 500 is probably set too high or ambient light is interfering; you can lower 500 a little. If it never triggers, raise 500 a little to make the condition easier to meet.

The flame sensor is sensitive to near-infrared light in flames. Its readings vary with distance and intensity, and daylight and warm light may also cause interference, so the threshold must be tested at the installation site. The 130 motor uses a driver chip and PWM to adjust the average voltage and control its speed. Keep the sensor out of the fan’s direct airflow to prevent the flame from being blown aside and causing the readings to fluctuate repeatedly. Do not touch the fan blades. The motor power supply and the controller board must share a common ground.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Flame sensor V | POWER area 5V | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| Flame sensor G | GND | Share a common ground; the circuit will not work without a ground connection |
| Flame sensor A | GPIO35 | This is an input-only analog pin, making it suitable for connecting to a sensor output |
| Flame sensor D | Not connected | We need specific values to determine distance; a digital pin only has two states, “present/absent,” which is not enough |
| RGB module GND | GND | Common ground |
| RGB module R | GPIO17 | Red brightness, PWM output |
| RGB module G | GPIO25 | Green brightness, PWM output |
| RGB module B | GPIO26 | Blue brightness, PWM output |
| 130 motor module IN+ | GPIO13 | Speed control signal, PWM output |
| 130 motor module IN- | GPIO14 | Direction pin, rotates forward at LOW level |
| 130 motor module V | V | The motor has a high startup current; connect it to 5V for sufficient power (the V pin in the DIGITAL area) |
| 130 motor module G | GND | Common ground |

![Wiring diagram](../media/p39_wiring.png)

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p39_flowchart.png)

**Flow summary**: On start pin 14 is set as output and driven low (fan forward direction); in forever it first prints the flame raw reading and its estimated voltage (reading x 3.3 / 4095, an uncalibrated full-scale estimate); below 500 (raw ADC count, not volts) means fire: PWM 13 (fan) = 255, 17 (red) = 255, 25 (green) = 0, 26 (blue) = 0; otherwise the fan stops and green 60 stands by; each round ends with a 0.2 s wait.

## Example Program

The program blocks are shown in the screenshot below:

![Program blocks](../media/p39_program.png)

## Program Explanation

![Program blocks, split into sections](../media/p39_part01.png)

- Startup initialization: Set GPIO14 as an output and drive it LOW (fan direction), set the serial baud rate to 115200, and print `smart fire-extinguish fan start`.

- Each of the four PWM pins must use a separate LEDC channel: motor 13 → channel 0, red 17 → channel 1, green 25 → channel 2, blue 26 → channel 3. Each ESP32 LEDC channel can drive only one pin. If they are all assigned to channel 0, only the pin bound to channel 0 last can output, and all three RGB colors will remain off.
- **Do not add a “Set Pin Mode: Output” block to these four PWM pins**: only the motor direction pin IO14 needs to be set to output mode. KidsBlock places `ledcAttachChannel(...)` before `pinMode(...)`, and in ESP32 core 3.x, `pinMode` unbinds pins already bound to LEDC, turning them into ordinary GPIOs. This causes all subsequent `ledcWrite` to fail, so neither the RGB LED nor the motor works.

![Program blocks, split into sections](../media/p39_part02.png)

- At the start of the main loop, print: `Flame: ` plus the 12-bit ADC raw code from GPIO35 (0–4095), then print ` voltage: ` plus the estimated voltage of `(reading × 3.3) ÷ 4095`. Note that this is only an **estimated value assuming a 3.3 V full scale**: the default attenuation setting in Arduino-ESP32 is usually 11 dB, and the ADC has zero-point, full-scale, and nonlinearity errors. Without calibration, this cannot be treated as a measured voltage or a guarantee of accuracy; the raw code is the value the program actually uses for its decisions.

![Program blocks, split into sections](../media/p39_part03.png)

- Flame detected branch: when `analogRead(35) < 500`—the **raw code**—is below 500, print `detect flame -> fan ON, Red LED alarm`, and output PWM values of 13=255 (fan), 17=255 (red), 25=0, and 26=0. The threshold 500 is a raw count (estimated at about 0.40 V assuming the stated full scale), not a measured voltage of 500 mV. Adjust it using your own measured raw values for different sensors or ambient light conditions.

![Program blocks, split into sections](../media/p39_part04.png)

- Otherwise branch: print `safe -> fan stop, Green LED standby`, and output PWM values of 13=0 (fan stopped), 17=0, 25=60 (green), and 26=0; wait 0.2 seconds at the end of each loop.

## Observed Results

![Experimental results](../media/p39_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. Under normal conditions, the RGB LED shows green and the motor does not turn. The serial monitor repeatedly prints three lines: `Flame: ~4095`, `voltage: ~3.30`, and `safe -> fan stop, Green LED standby`, about 0.2 seconds apart. `Flame` is the ADC raw code, and `voltage` is the **estimated value of `raw × 3.3 ÷ 4095` assuming full scale** (uncalibrated, so it is not guaranteed to be exactly 3.3 V; the full-scale code may also be 4094, etc.).
2. Bring a lighter flame close to the sensor, and the `Flame` raw code drops rapidly: when the raw code falls below 500 (measured values in the screenshot: 492 and 16), the program detects a flame. The estimated `voltage` value drops in sync to about 0.40 and 0.01, and the third line changes to `detect flame -> fan ON, Red LED alarm`; intermediate raw values such as 2894 and 2800 are still treated as safe. **The trigger condition is raw<500, not voltage<some value**; to make decisions based on actual voltage, first perform a two-point ADC calibration (compare the measured S voltage from a multimeter with the raw code), then change the threshold.
3. At the same time, the RGB LED immediately turns red, and the motor starts with a “buzz” and blows air.
4. Move the flame away. The raw code rises back to about 4095, the estimated value of `voltage` returns to about 3.30, the RGB LED turns green again, and the motor stops.

Flame detected → red light + fan running; no flame → green light + fan stopped. This switching is stable. If it triggers continuously, the threshold of 500 is probably set too high or ambient light is interfering; you can lower 500 a little. If it never triggers, raise 500 a little to make the condition easier to meet.

The output format in the KidsBlock serial monitor (baud rate 115200) is shown below (redrawn for the current program; readings vary with the environment):

![Serial monitor output](../media/p39_serial.png)

*Figure: KidsBlock serial monitor output (illustration)*

## Troubleshooting and Safety Tips


**Problem: The RGB LED does not light up, and the motor does not turn**
Cause: PWM channels are duplicated, or “Set Pin Mode” was added to a PWM pin, unbinding LEDC.
Solution: Set the channels to 13→0, 17→1, 25→2, 26→3; keep the mode setting only for IO14.

**Problem: No serial output or the readings are always 0**
Cause: The baud rate or serial port is incorrect, or the S pin is not connected to the specified GPIO.
Solution: Set the baud rate to 115200 and select the correct serial port; check the wiring and ensure a common ground with the power disconnected.

Safety tip: Always disconnect the power before wiring or changing connections; do not reverse V and G, and do not connect the signal wire to the positive power supply.
