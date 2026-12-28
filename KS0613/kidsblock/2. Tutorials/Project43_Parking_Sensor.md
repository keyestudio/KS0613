# Project 43: Reverse Parking Sensor

## Overview

When backing into a parking space, the last thing you want is a low post or a child behind you that you can’t see—you could easily bump into them. In this project, we’ll make one too: connect an ultrasonic probe, a small display, and a small vibration motor to the ESP32 PLUS so they can work together. Once the wiring is connected and the program is running, slowly move your hand toward the probe. The distance will appear in real time on the 7-segment display, and the number will get smaller as you get closer. When the distance is less than 10 cm, the motor will vibrate intermittently as a warning.

## Required Components

Before you start, one reminder: **Do not plug in the Type-C USB cable yet**. Connect all the wires, check them against the table below one by one, and make sure everything is correct. Only then power the controller board. When connecting or disconnecting jumper wires while the board is powered, the wire ends can easily touch nearby pins and damage the controller board’s pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Female-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×11 | Type-C USB cable ×1 |
| ![Ultrasonic sensor](../media/MD0017.jpg) | ![4-digit 7-segment display module](../media/KS6060.jpg) | ![Vibration motor module](../media/KS6044.jpg) |
| HC-SR04 ultrasonic sensor ×1 | 4-digit 7-segment display module ×1 | Vibration motor module ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board. This project uses an HC-SR04 ultrasonic sensor, a 4-digit 7-segment display module, and a vibration motor module. All three modules draw power from the power pins on the controller board; no external power supply or additional resistors are needed.

The technical specifications of the three modules are as follows. Refer to them when wiring and writing the program:

| Parameter | HC-SR04 ultrasonic sensor | 4-digit 7-segment display module | Vibration motor module |
| --- | --- | --- | --- |
| Operating voltage | 5V (4.5–5.5V recommended) | 3.3–5V | 3.3–5V |
| Measurement range | Approx. 2cm–400cm | Not applicable (display only) | Not applicable |
| Resolution/accuracy | Theoretical accuracy approx. 0.3cm; in actual use, readings are in centimeters | 4 digits; displays 0–9999 | On/off control, no intermediate levels |
| Interface type | 4-wire parallel: Vcc / Gnd / Trig / Echo | 4-wire serial: V / G / DIO / CLK | 3-wire: S / V / G |
| Pin definitions | Vcc=positive power (5V), Gnd=ground, Trig=trigger input, Echo=echo pulse-width output (connect directly to GPIO13 as shown in the wiring diagram) | V=positive power, G=ground, DIO=data, CLK=clock | S=signal input, V=positive power, G=ground |

The HC-SR04 in this kit is the standard 5V version: connect Vcc to 5V on the controller board, and have Gnd share a common ground with the controller board. Connect Echo directly to GPIO13 as shown in the wiring diagram for this lesson. Testing confirmed that it reads distance normally, and no voltage divider resistor is needed.

## How It Works

The three steps—measuring distance, displaying it, and giving a warning—correspond to the three modules.

How the HC-SR04 ultrasonic module measures distance: the probe has two round “eyes”—one transmits ultrasonic waves, and the other receives the echo.

The time that the HC-SR04’s Echo pin remains at a HIGH level is the time it takes for the sound to travel out and back.

![Ultrasonic sensor principle](../media/MD0017-1.gif)

![Ultrasonic echo diagram](../media/MD0017-2.gif)

Each time the program loops, it reads the ultrasonic distance once and stores it in the variable `dist`, prints the distance to the serial monitor, and converts it to a string to send to “7-segment display.” When `dist > 0 and dist < 10`, GPIO33 is set HIGH for 0.1 seconds to make the motor vibrate, then set LOW to stop it. The program then waits another 0.06 seconds at the end of each loop.

The distance is displayed accurately, and the motor vibrates intermittently when the distance is less than 10 cm. If the number keeps jumping around, check the wiring and whether the surface being measured is flat.

After the Trig pin receives a HIGH level lasting more than 10 microseconds, the module sends out 8 ultrasonic pulses at 40kHz. The width of the Echo HIGH level is the round-trip time; distance = time × 340 ÷ 2. It is divided by 2 because the sound wave travels out and back. Soft, slanted, or sound-absorbing surfaces scatter ultrasonic waves, which can cause readings to be too large or fluctuate. The surface being measured should be flat and directly facing the probe. Before triggering, first set Trig LOW, then send a 10-microsecond HIGH level. The Echo pulse width is read using pulse timing. When the target is out of range, the reading stays at the upper limit, indicating that there is no valid echo. The speed of sound changes with air temperature; temperature compensation can be used when greater accuracy is required.
## Wiring Instructions

With the power off, connect the wires according to the table. Connect GND first, then power, and finally the signal wires.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| HC-SR04: Vcc | V | The module needs 5V for stable operation. Connect it to the pin marked 5V / VIN on the controller board (the V pin in the DIGITAL area). |
| HC-SR04: Gnd | GND | Must share a common ground with the controller board |
| HC-SR04: Trig | GPIO5 | The controller board outputs a 3.3V trigger pulse to the module |
| HC-SR04: Echo | GPIO13 | Connect directly to measure the echo pulse width (tested and confirmed to work with the wiring diagram in this lesson; no voltage divider is needed) |
| 4-digit 7-segment display module: V | V | Powered by V (5V) for a sufficiently bright display (V (5V) in the DIGITAL area or V (5V) in the BUS I2C area) |
| 4-digit 7-segment display module: G | GND | Common ground |
| 4-digit 7-segment display module: DIO | GPIO21 | Data line |
| 4-digit 7-segment display module: CLK | GPIO22 | Clock line |
| Vibration motor module: S | GPIO33 | Vibrates when the output is HIGH; stops when LOW |
| Vibration motor module: V | POWER area 5V | Connect to 5V in the POWER area as shown in the wiring diagram (5V), matching the module’s 5V power supply |
| Vibration motor module: G | GND | Common ground |

Connect the HC-SR04’s Vcc to 5V, not 3V3; connect Echo directly to GPIO13 without a voltage divider; never reverse Vcc and Gnd.

![Wiring diagram](../media/p43_wiring.png)

The image shows the physical wiring: connect the HC-SR04’s Vcc to 5V, Gnd to GND, Trig to io5, and Echo directly to io13; connect the 4-digit display to BUS I2C (GND, V to 5V, SDA, SCL); connect the vibration motor’s S to io33, V to 5V in the POWER area, and G to GND. Follow the module’s silkscreen labels and the wiring table in this tutorial when wiring. A total of 11 jumper wires are used.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p43_flowchart.png)

**Flow summary**: On start it sets the TRIG/ECHO/motor pins and prints a prompt; each round of forever calls the ultrasonic block once for dist, prints it and shows it on the display; only when 0 < dist < 10 does it drive pin 33 high for 0.1 s then low, one vibration pulse, and finally waits 0.06 s.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p43_program.png)

## Program explanation

![Program block sections](../media/p43_part01.png)

- Startup initialization: Set the serial baud rate to 115200; configure GPIO5 (Trig) as an output, GPIO13 (Echo) as an input, and GPIO33 (vibration motor) as an output and set it LOW; print `reverse radar start`; declare `dist = 0`.

![Program block sections](../media/p43_part02.png)

- Distance measurement in the main loop: Read the distance in centimeters from the HC-SR04 (Trig=GPIO5, Echo=GPIO13) and store it in `dist`; print `dist` to the serial monitor; display `dist` on the TM1650.

![Program block sections](../media/p43_part03.png)

- Distance check: When `dist > 0 and dist < 10` (within 10 centimeters), GPIO33 outputs a HIGH level to vibrate for 0.1 seconds, then is set LOW; wait 0.06 seconds at the end of each cycle.

- Note that the vibration here has only two states, “on/off”: when `dist > 0 and dist < 10`, GPIO33 outputs a HIGH level for 0.1 seconds, then is set LOW. Therefore, it vibrates once per cycle only when the distance is within 10 centimeters; the vibration strength is not adjusted using a duty cycle.

## Observed results

![Experiment results](../media/p43_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

After the upload succeeds, you should see the following:

1. When there is no obstacle in front of the sensor, the serial monitor prints a large distance value (or 0), the display shows the same distance, and the motor does not rotate.
2. Hold your palm in front of the probe and slowly move it closer from a distance. The numbers on the display and in the serial monitor gradually decrease (for example, 60, 20, 9…).
3. When the distance is less than 10 centimeters (and greater than 0), the motor starts vibrating intermittently (each vibration lasts 0.1 seconds, with an interval of about 0.06 seconds).
4. Move your hand away. The number increases, and the motor stops vibrating once the distance returns to 10 centimeters or more.

The distance should display accurately, and the motor should vibrate intermittently when the distance is less than 10 centimeters. If the numbers keep jumping around, check the wiring and make sure the surface being measured is flat.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p43_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: No output in the serial monitor, or the distance is always 0**
Cause: The baud rate is incorrect or the wrong serial port is selected; or the HC-SR04’s Trig is not connected to GPIO5, Echo is not connected to GPIO13, Vcc is not connected to 5V, or Gnd does not share a common ground.
Solution: Set the baud rate to 115200 and select the correct serial port. With the power off, check the HC-SR04 connections: Vcc→5V, Gnd→GND, Trig→GPIO5, Echo→GPIO13.

Safety tip: Always disconnect the power before wiring or changing connections; do not reverse V and G, and do not connect signal wires to the positive power terminal. Wire the HC-SR04 according to this lesson’s wiring diagram (Vcc→5V, Gnd→GND, Trig→GPIO5, Echo→GPIO13).
