# Project 14: Infrared Receiver Module

## Overview

In this project, we’ll make an “infrared signal assistant” by connecting the infrared receiver module to the ESP32 PLUS controller board. Connect the wires, run the program, then point a remote control at the module and press a button. A message will print in the serial monitor on the computer screen, and the white LED module connected to GPIO2 will flash once—this means the module has received an infrared signal from the remote control. This project only detects “whether a signal has been received”; it does not decode which specific button was pressed.

## Required components

Before you begin, disconnect power from the controller board. Plug in all the wires and check them against the wiring table. Only then power the controller board with a Type-C USB cable. The list below includes only the hardware and cables supplied in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Infrared receiver module](../media/KS6036.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Infrared receiver module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses the infrared receiver module and the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). The two modules **are powered separately, not from the same power supply**: connect the infrared receiver module’s V pin to 5V in the POWER area, and the white LED module’s V pin to 3V3.

## Get to know the components

The front of the infrared receiver has a small, rounded lens. It focuses infrared light from all directions onto the photosensitive chip and blocks most visible light, preventing fluorescent lights and sunlight from overwhelming the signal.

The small black square is enclosed in a metal shell to shield it from electromagnetic interference and stray light. Three pins, S, V, and G, extend from the back.

![Infrared receiver module pinout](../media/KS6036_pinout.png)

S is the signal output and connects to a digital input pin; V connects to 5V in the POWER area, and G connects to GND. Do not reverse these connections, or the module may be damaged when powered on. With a 5V supply, the S output level must be compatible with ESP32 3.3V logic. Please measure and confirm before connecting it to GPIO33.

### Technical specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital (demodulated output) |
| Carrier frequency | 38 kHz |

It only receives and demodulates signals; decoding the data requires a program (the NEC protocol is the most common). It is susceptible to interference under bright light or fluorescent lighting.
## How it works

A remote control contains a small chip and an infrared LED.

When you press “Volume +,” the chip translates that button press into a sequence of 0s and 1s, then controls the infrared LED to turn on and off rapidly according to that sequence.

Detection and demodulation translate “whether there is a 38 kHz signal” into “HIGH or LOW level.” Note that the output is inverted: when a 38 kHz carrier is present, the output is LOW; when there is no carrier, the output is HIGH.

![Infrared receiver schematic](../media/KS6036.png)

Leading code: first a 9ms LOW level, then a 4.5ms HIGH level, telling the receiver that “a frame is starting.”

Data bit 0: 0.56ms LOW level + 0.56ms HIGH level.

Data bit 1: 0.56ms LOW level + 1.69ms HIGH level.

If the module is quiet when no button is pressed, and a message appears and the small LED flashes once when a button is pressed, the module and program are working properly.

The receiver contains a photodiode, amplifier, band-pass filter, and demodulation circuit. It responds only to a carrier of about 38kHz, filtering out infrared interference from sunlight and lamps. The demodulated signal is inverted, so the output is LOW when a carrier is present. After the leading code, an NEC frame contains the address, address inverse, command, and command inverse in sequence. The receiver checks the inverse codes and discards the entire frame if an error is detected. Decoding first looks for the leading code of 9ms LOW followed by 4.5ms HIGH, then distinguishes 0 and 1 by the duration of the HIGH level. The address and its inverse, and the command and its inverse, must each be bitwise complements for the frame to be valid. When a button is held down, the same frame is retransmitted periodically.
## Wiring instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Notes |
| --- | --- | --- |
| Infrared module S (signal output) | GPIO33 | Digital input; receives the demodulated infrared encoded waveform |
| Infrared module V (positive power) | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| Infrared module G (power ground) | GND | Must share a common ground with the controller board; otherwise, the signal has no reference level |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | The white LED module uses 3.3V power. Connect it to the V column in the io2 row of the ANALOG area (3V3); do not connect it to 5V |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p14_wiring.png)

After plugging in the wires, don’t power on the board just yet. Check the table above once more: the infrared module’s S pin is at GPIO33, V is at 5V in the POWER area, and G is at GND.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p14_program.png)

## Program explanation

![Program block sections](../media/p14_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), GPIO33 as an input (infrared receiver), and the serial port to 115200; print `IR receiver ready!`.

![Program block sections](../media/p14_part02.png)

- Main loop: When GPIO33 reads a LOW level (an infrared signal is received), print `IR signal detected -> LED ON`, turn on GPIO2 for 0.25 seconds, then turn it off and wait 0.05 seconds. Wait an additional 0.005 seconds after each check.

- The module has already demodulated the 38kHz carrier for us: when there is no signal, the S pin outputs a HIGH level; when it receives a signal from the remote control, it outputs a series of LOW-level pulses. This project only checks “whether there is a signal”; it does not decode which specific button was pressed.

## Observed results

![Experimental results](../media/p14_result.gif)

*Figure: Actual results while the program is running (animated)*

After the upload succeeds, open the KidsBlock serial monitor (baud rate 115200). You will first see `IR receiver ready!`.

1. **When you don't press anything**, the serial monitor remains quiet, and the white LED module connected to GPIO2 stays off.
2. **Take an infrared remote control** (a TV, set-top box, air conditioner, or fan remote will work), point the top of the remote (the end with the small LED) at the module's black receiver, and, from a distance of 5–20 cm, press any button: the serial monitor prints one line, `IR signal detected -> LED ON`, and the small LED flashes once (it turns off automatically after about 0.25 seconds).
3. **Press a different button**, and the serial monitor still prints the same line—this project only detects whether an infrared signal has been received; it does not decode the specific button.
4. **Press several times in a row**, and lines appear one after another in the serial monitor while the small LED flashes each time.

If it is quiet when no button is pressed, and a message appears and the small LED flashes once when a button is pressed, the module and program are both working normally.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p14_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: Pressing the remote has no effect; nothing is printed in the serial monitor, and the small LED does not flash**
Cause: The module's S pin is not connected to GPIO33, the front of the module is not facing the remote, or the distance is too great/direct bright light is shining on the receiver.
Solution: Disconnect the power and check the infrared module connections: S→GPIO33, V→5V in the POWER area, and G→GND; check the white LED module connections: S→GPIO2, V→3V3, and G→GND. Point the receiver directly at the remote, keep it 5–20 cm away, and press a button under normal indoor lighting.

**Problem: The serial monitor shows `IR receiver ready!`, but the small LED does not flash when you press the remote, and there is no `IR signal detected` line**
Cause: The remote is too far away or at an angle, the receiver is blocked/affected by bright light, or the S wire is making poor contact.
Solution: Move the remote 5–20 cm from the receiver and point it directly at the receiver before pressing a button; try a different button or a remote with a working battery; disconnect the power, reconnect the S wire, and check that it is connected to GPIO33.

**Problem: There is no output at all in the serial monitor**
Cause: The serial monitor is not open, the baud rate is incorrect, the wrong serial port is selected, or the USB cable only supports charging and cannot transfer data.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; if there is still no output, try a USB cable that can transfer data. Whether the LED flashes is unrelated to the serial monitor. If nothing appears in the serial monitor, you can first check whether the small LED flashes when you press a button to determine whether the main program is running.

Safety tip: Always disconnect the power before wiring or changing connections; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
