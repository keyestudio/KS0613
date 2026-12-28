# Project 08: Capacitive Touch Module

## Overview

In this project, we connect the capacitive touch module to the ESP32 PLUS controller board to make a small “press to turn on, release to turn off” switch: when a finger touches the sensing area, the LED on the white LED module lights up; when the finger moves away, it turns off. The serial monitor prints a message only when the state changes. Connect the six wires and run the program to see the module LED turn on and off in sync with your finger.

## Required Components

Before you begin, disconnect power to the controller board. Connect all the wires and check them against the wiring table, then power the controller board using a Type-C USB cable. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Capacitive touch module](../media/KS6013.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Capacitive touch module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the capacitive touch module and the white LED module from Lesson 1 (the module LED's S pin connects to GPIO2). Both modules are powered directly from the controller board's pin headers; no external power supply is needed.

## Get to Know the Components

The capacitive touch module is a small board that “turns touch into an electrical signal.” The front of the board has a sensing area that can be touched (some versions have a pad, while others have a copper-clad area), and the back has a capacitive touch detection chip such as the TTP223.

![Capacitive touch module pinout](../media/KS6013_pinout.png)

It has only three pins: S, V, and G. S is the signal output and switches between HIGH and LOW levels according to the touch state; V connects to the positive power supply; G connects to ground.

The module outputs a “switch state,” not a “voltage level”: when untouched, the output is LOW (close to 0 V); when touched, it becomes HIGH (close to the voltage at V; in this project, V connects to 3V3, so it is about 3.3 V). This is important because it determines why our program uses the `read digital pin` block rather than the `read analog pin` block.

### Technical Parameters

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital |
| Sensing method | Capacitive; triggered when a finger or metal object comes close |

It can sense through thin fabric or paper; the thicker the insulating layer, the lower the sensitivity. There is a brief self-calibration process after power-on.
## How It Works

![Capacitive touch module schematic](../media/KS6013.gif)

The diagram above illustrates how touch sensing works: when a finger approaches the sensing area, the equivalent capacitance changes, and the detection circuit inside the chip converts this change into a switch signal.

The TTP223 uses a method called charge transfer: it repeatedly charges and discharges the sensing area with a very small current, then counts how much charge can be transferred within a fixed period.

Also, the module's ground (G) must be connected to the controller board's ground; otherwise, the two sides have no shared reference point, the sensed value will fluctuate, and unexpected automatic triggering may occur.

First is reading the data: use the `read digital pin` block to read the level on pin S, giving 1 (HIGH) or 0 (LOW).

In this project, we connect the capacitive touch module to the ESP32 PLUS controller board to make a small “press to turn on, release to turn off” switch: when a finger touches the sensing area, the LED on the white LED module lights up; when the finger moves away, it turns off. The serial monitor prints a message only when the state changes.

When a finger approaches the sensing pad, the human body introduces coupling capacitance, increasing the total capacitance and changing the charging and discharging time. Once the chip's threshold is exceeded, the level on pin S switches. A metal enclosure or large copper-clad area can affect sensitivity. During debugging, the finger should touch the sensing area, and the module and controller board must share a common ground.
## Wiring Instructions

With the power off, connect the wires according to the table below, checking each one carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Capacitive touch module S | GPIO33 | Signal wire; the program reads the HIGH or LOW level from here |
| Capacitive touch module V | 3V3 | Positive power; connect directly to the 3V3 pin in the POWER area. Do not connect to 5V; no voltage divider is needed |
| Capacitive touch module G | GND | Ground wire; it must share a common ground, or the reading will fluctuate |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive power for the module; connect to the V column in the io2 row of the ANALOG pin header area (3.3 V) |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p08_wiring.png)

The touch module V must connect directly to 3V3: the TTP223's HIGH output level on S follows the voltage at V. If V is connected to 5V, S will be close to 5V when touched, exceeding the ESP32 GPIO's 3.3V tolerance. Therefore, do not connect S directly to GPIO33 when using a 5V supply, and do not try to fix this with a voltage divider—the safest solution is to switch to a 3.3V supply. The touch module has three wires—power, ground, and signal: connect V to 3V3 on the controller board (directly, with no voltage divider, and do not connect to 5V), G to GND, and S to GPIO33.

## Example Program

The program blocks are shown below:

![Program blocks](../media/p08_program.png)

## Program Explanation

![Program blocks, sections](../media/p08_part01.png)

- Startup initialization: Set GPIO33 as input (touch signal), GPIO2 as output (LED), and the serial baud rate to 115200; print `ready, touch the pad...`, `lastState = 0`.

![Program blocks, sections](../media/p08_part02.png)

- When the main loop detects HIGH on GPIO33 (being touched): GPIO2 outputs a HIGH level to light the LED; print `Touched - LED ON` once only when `lastState = 0` (just touched), and set `lastState` to 1.

![Program blocks](../media/p08_part03.png)

- Otherwise (not touched): GPIO2 outputs a LOW level, turning off the LED; print `Released - LED OFF` only when `lastState = 1` (just released), and clear `lastState` to 0; wait 0.02 seconds each cycle.

- `lastState` is used only to determine whether the state has just changed and whether to print a prompt once; it does not participate in LED latching: the LED stays on while your finger remains on the sensor and turns off only when you release it.

## Observed Results

![Experimental results](../media/p08_result.gif)

*Figure: Actual results while the program is running (animated image)*

**Power-on self-calibration (do this first)**: After the module is powered on, it needs a very brief period to complete self-calibration, so before plugging in the USB cable (or pressing Reset), make sure your finger is away from the sensing area and there are no metal objects nearby in close contact. After powering on, do not touch it for about 1–2 seconds. Wait until the serial monitor shows only the startup line `ready, touch the pad...`, the white LED remains off, and `Touched - LED ON` is not printed; this indicates it is stable and ready for touch testing. If the LED stays on as soon as power is applied or `Touched - LED ON` is printed repeatedly, unplug the USB cable, wait 2–3 seconds, move your hand away from the sensing area, and power it on again to let it recalibrate. Use the same power-off and restart procedure when changing panels, when there is strong environmental interference, or when false triggering occurs.

After uploading the program, first check the white LED module: the LED on the module should be **off**, because your hand is not touching the touch module.

Now gently place the pad of your finger on the module's sensing area (do not press; just rest it there), and you will see:

1. When your finger touches the sensing area, the LED on the white LED module connected to GPIO2 **lights up immediately**; when your finger leaves the sensing area, the LED **turns off immediately**.
2. If your finger stays on the sensing area, the LED **stays on**; it turns off when you release it—you do not need to “touch it again to turn it off.”
3. The serial monitor prints one line, `Touched - LED ON` or `Released - LED OFF`, only when switching between “touched/released”; it will not flood the window with messages.
4. Touch and release repeatedly; the LED turns on and off in sync with your finger, and the serial monitor prints one prompt line each time the state changes.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p08_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and Safety Tips

**Problem: The LED lights up briefly when touched, then turns off; it does not stay on**
Cause: The program is still using “edge-toggle” logic, or the touch module's output signal is unstable.
Solution: Confirm that you are using this version's “hold to turn on, release to turn off” program. If it still flashes briefly, check that S→GPIO33 and V/G are securely connected.

**Problem: The serial monitor shows no output at all (not even the startup line `ready, touch the pad...`), but the white LED still turns on and off normally when touched**
Cause: The LED responding to touch indicates that the program is running and the touch module signal and LED wiring are working correctly. The problem is only with the serial monitoring settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault with the touch signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, use a USB cable that can transmit data.

**Problem: Touching has no effect and the LED stays off; or the LED stays on as soon as power is applied and the serial monitor repeatedly prints `Touched - LED ON`**
Cause: The LED staying off is usually due to the signal or power not being connected (S is not connected to GPIO33, V is not connected to 3V3, G does not share a common ground, or the module has not completed self-calibration at power-on). Immediate triggering at power-on is usually caused by a hand being near the sensing area or metal interference nearby at the moment of power-on, causing self-calibration to treat the abnormal state as the baseline.
Solution: First disconnect power and check the wiring against the wiring table: S→GPIO33, V→3V3 (direct connection, not 5V), G→GND, and the white LED module connections S→GPIO2, V→3V3, G→GND. Confirm that they share a common ground and are firmly connected. Follow the “Power-on self-calibration” steps: keep your hand away from the sensing area and wait 1–2 seconds before testing. If the issue persists, disconnect power for 2–3 seconds and then power on again. Then use a multimeter to measure S relative to GND: it should be close to 0V when untouched and about 3.3V when touched. If S is close to 5V when touched, V is connected to 5V by mistake; you must disconnect power and reconnect it to 3V3 before testing again. Note: This lesson uses digital input and has no analog readings, so do not troubleshoot it based on the idea that “the reading is always 0.”

Safety tip: Always disconnect power before wiring or changing connections. The touch module's V must be connected to 3V3, not 5V when connected directly to GPIO. Do not reverse the V and G connections, and do not connect the signal wire to the positive power terminal.
