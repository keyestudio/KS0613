# Project 07: Button Module

## Overview

In this project, we connect the button module to the ESP32 PLUS controller board to make a small switch that turns on when you press it once and turns off when you press it again. Each time you press the button, the LED on the white LED module toggles and latches its state, while the serial monitor records the number of button presses. Just connect the six wires and run the program, and you will see the module LED turn on and off with each press of your finger.

## Required Components

Before getting started, disconnect power from the controller board. Insert all the wires and check them against the wiring table, then power the controller board with a Type-C USB cable. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×6 | Type-C USB cable ×1 |

| ![Button module](../media/KS6012.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Button module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the button module and the white LED module from Lesson 1 (the module LED's S pin connects to GPIO2). Both modules are powered directly from the controller board's pin headers, so no external power supply is needed.

## Get to Know the Components

![Button module pinout](../media/KS6012_pinout.png)

V is the power pin; it needs 3.3V to operate. G is the ground pin and must be connected to the same GND as the controller board so both sides share a common “zero potential” reference. A resistor is visible on the module circuit board between S and V (marked 472, or 4.7 kΩ); it is a “built-in pull-up” that pulls S to the voltage at V by default when the button is released. The built-in pull-up may vary slightly between module batches, but this lesson's program explicitly sets GPIO33 to `INPUT_PULLUP`, enabling the ESP32's internal pull-up. Therefore, even if the built-in pull-up is absent, S is pulled up internally to about 3.3V when the button is released, and the button logic still works.

### Technical Parameters

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |

According to the schematic and the actual product markings, a 472 (4.7 kΩ) pull-up resistor is built into the module between S and V (refer to the actual product for this batch). At the same time, **this lesson's program sets GPIO33 to `INPUT_PULLUP`** (internal pull-up, tens of kilo-ohms). The module must be powered at 3.3V (V connected to 3V3, G connected to GND): this way, whether or not the built-in pull-up is present, S is about 3.3V when the button is released, within the safe voltage and logic HIGH level range of the ESP32 GPIO. If V is connected to 5V and the built-in pull-up is present, the external 4.7 kΩ pull-up will raise S to close to 5V, exceeding the GPIO's voltage tolerance; `INPUT_PULLUP` in the program is an internal pull-up and cannot counteract the 5V from the built-in external pull-up.
## How It Works

![Button module schematic](../media/KS6012.gif)

The diagram above illustrates a button that conducts when pressed and disconnects when released. The actual module also has a 472 (4.7 kΩ) pull-up resistor soldered between S and V (see the pinout diagram and product markings; refer to the actual product for the batch). When wiring, connect V to 3V3, G to GND, and S to GPIO33, then set GPIO33 to `INPUT_PULLUP` in the program.

When pressed: The button closes, and S is connected directly to G by a wire with almost zero resistance. The 3.3V is “pulled” down to 0V, and the controller board reads a LOW level (0).

Whether or not the built-in pull-up is present, `INPUT_PULLUP` on GPIO33 acts as a pull-up (when the internal and built-in pull-ups are in parallel, the total resistance is lower and the HIGH level is stronger). The key to safety is still to connect V to 3V3, not 5V; do not rely on the internal pull-up to “counteract” the built-in external 5V pull-up.

The GPIO inputs on the ESP32 PLUS use 3.3V logic. HIGH and LOW levels are determined by the **input specification ranges**, not by a fixed 1.65V: the datasheet specifies that when VDD=3.3V, an input HIGH level of `VIH ≥ 0.75 × VDD` (about 2.48V) is guaranteed to be read as 1, and an input LOW level of `VIL ≤ 0.25 × VDD` (about 0.83V) is guaranteed to be read as 0. Voltages between these two levels fall within a transition region where the logic state is not guaranteed. The actual switching threshold varies slightly with the chip, supply voltage, and temperature, and is not equal to half the supply voltage. In this lesson, when pressed, S is close to 0V (far below VIL); when released, it is pulled up to about 3.3V (above VIH), so 0/1 can be read reliably. The program uses `read digital pin 33 = 0` to determine whether the button is pressed and does not compare specific voltage values.

Note that the ESP32 GPIO uses 3.3V logic. A voltage close to 5V on a pin may damage the chip; use a multimeter after powering on to measure and confirm the actual signal voltage.

## Wiring Instructions

With the power off, wire the components according to the table below. Check each wire carefully before powering on.

| Module pin | Controller board GPIO | Description |
| --- | --- | --- |
| S (signal) | GPIO33 | The level changes with the button; the program reads the state here |
| V (power) | 3V3 | Connect to the 3V3 pin in the POWER area. When the button is released, the program uses the internal pull-up on GPIO33; if the module has a built-in 4.7 kΩ pull-up, it pulls up to V. V must be 3.3V to prevent S from exceeding the safe voltage |
| G (ground) | GND | Must share a common ground; otherwise, the level has no reference |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive power pin for the module; connect to the V column of the io2 row in the ANALOG pin header area (3.3V) |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p07_wiring.png)

If the module has an onboard 472 (4.7 kΩ) pull-up between S and V (depending on the actual unit in this batch), V must be 3.3V—if V is mistakenly connected to 5V, S will be pulled up externally to close to 5V when the button is released, and the internal `INPUT_PULLUP` cannot eliminate this external 5V pull-up. Whether or not there is an onboard pull-up, power on and use a multimeter to verify the actual signal voltage.

## Example Program

The program blocks are shown below:

![Program block diagram](../media/p07_program.png)

## Program Explanation

![Program blocks by section](../media/p07_part01.png)

- Startup initialization: Set GPIO33 as an input with an internal pull-up (button), GPIO2 as an output (LED), and the serial port to 115200; print `Button test start`. Declare the global variables `lastState = 1` (previous button level) and `pressCount = 0` (press count).

![Program blocks by section](../media/p07_part02.png)

- Main-loop button detection: When GPIO33 is LOW and `lastState` is 1 (new press), increment `pressCount` by 1.

![Program blocks by section](../media/p07_part03.png)

- Odd/even check: When `pressCount % 2 = 1` (odd-numbered press), output a HIGH level on GPIO2 to turn on the LED and print `LED ON`; otherwise, output a LOW level to turn it off and print `LED OFF`.

![Program blocks by section](../media/p07_part04.png)

- While the button is held down, `lastState` remains 0, so it will not trigger repeatedly; after release, `lastState` returns to 1, and the next press will toggle it again.

## Observed Results

![Experiment results](../media/p07_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

1. Immediately after power-on, before your finger touches the button, the LED on the white LED module connected to GPIO2 is **off**.
2. Press and release the button once; the LED **turns on and stays on**. It does not turn off when you release the button.
3. Press and release it again; the LED **turns off and stays off**.
4. Printing is triggered only by a new press (transition from released to pressed). Holding the button down does not increment the count or print repeatedly. The serial output order for each trigger is fixed: first print `LED ON` or `LED OFF`, then print `Press times:`, followed on the next line by the cumulative button-press count (for example, in the screenshot, the 19th press first prints `LED OFF` and then `Press times:` / `19`, while the 20th press first prints `LED ON` and then `Press times:` / `20`)

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p07_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and Safety Tips

**Problem: Nothing appears in the serial monitor (not even the startup line `Button test start`), but the LED still toggles normally when the button is pressed**
Cause: If the LED toggles with the button, the program is running and the button signal and LED wiring are both working. The problem is only with the serial monitoring settings (baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault in the button signal wire.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: The button does not respond, the LED does not toggle, the count does not increase, or one press increments the count multiple times**
Cause: The button circuit is not connected or the signal level is unstable. With the power off, check whether S on the button module is connected to GPIO33, V to 3V3 in the POWER section, and G to GND. If G does not share a common ground, a stable LOW level cannot be read. If V is mistakenly connected to 5V, the onboard 4.7 kΩ pull-up will raise S to close to 5V, exceeding the GPIO's voltage tolerance and potentially causing an abnormal input state. Multiple increments from one press are usually caused by contact bounce or a loose jumper wire (the program checks for edges at 20 ms intervals and does not use additional software debouncing).
Solution: With the power off, compare the wiring against the wiring table and check S→GPIO33, V→3V3, G→GND, as well as S→GPIO2, V→3V3, G→GND on the white LED module. Confirm that they share a common ground and push the jumper wires firmly into place. After powering on, first check whether the serial monitor prints `Button test start`, then press the button once. Normally, you should see `LED ON` (or `LED OFF`) → `Press times:` → the count, in that order. If the LED toggles but nothing appears in the serial monitor, check only the serial settings; if the serial monitor shows the count but the LED does not change, check the LED connections S→GPIO2, V→3V3, G→GND. Note: This lesson uses digital input and has no analog readings, so do not troubleshoot it as a case where “the reading is always 0.”

Safety tip: Always disconnect the power before wiring or changing connections. The button module's V must be connected to 3V3, not 5V. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
