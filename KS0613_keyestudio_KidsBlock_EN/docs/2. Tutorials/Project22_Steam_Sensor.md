# Project 22: Steam Sensor

## Overview

When water boils in the kitchen, a plume of white vapor rises from the kettle spout; in winter, when you take a hot shower, a layer of fog quickly forms on the mirror. This invisible water vapor can actually be “felt” with a small sensor. In this project, we connect a steam sensor to the ESP32 PLUS controller board to make a small detector whose readings change when someone approaches water vapor.

## Required Components

Before you begin, do not plug in the Type-C USB cable. Connect all the wires, check each one against the wiring table, and make sure nothing is connected incorrectly. Only then power the controller board—do not skip this step. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![steam sensor](../media/KS6048.jpg) | ![white LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Steam sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board; this project mainly uses the steam sensor. For extended operation, we recommend adding an external power supply and connecting it to the controller board. This project also uses the white LED module from Lesson 1 (connect the module LED's S pin to GPIO2).

> Status notes (based on the module, wiring, and program shown in this lesson): **The reading is low when dry and rises as water vapor increases**—the dry baseline measured in the demonstration was `Steam: 0`, and the reading rose to 4095, 3559, 2203, and other values when breathing onto it or bringing steam close. If the module you have is from a batch with the opposite response (the reading decreases as water vapor increases), first record the readings in both dry and humid conditions, then adjust the comparison direction and threshold in the program. Do not copy this lesson's `>` judgment without checking.

## Get to Know the Components

When you hold it in your hand, you will see a small green circuit board. On the front is a raised sensing element with a mesh cover or slots; this is the part that actually “senses” the water vapor. Three pins extend from one side of the board, labeled S, V, and G. Remember this order—S is the signal wire, V is the power wire, and G is the ground wire. When connecting the wires, check the labels before plugging them in; do not count from the edge by guesswork.

![ Pin diagram](../media/KS6048_pinout.png)

The image above shows the pin positions on the module used in this project. The labels S, V, and G correspond exactly to the markings on the board. Also, some modules may be marked only S/V/G, without GND or VCC labels. This is not a printing error; it is simply the manufacturer's labeling convention, and the meanings are the same.

One more point to clarify in advance: **this module does not require any library files to be installed**. It outputs an analog voltage, which can be read with the controller board's built-in analogRead. So, for this project, you do not need to go to “Tools → Manage Libraries” in KidsBlock to search for and install anything; you can use it directly. If you have installed libraries for other sensor lessons, those libraries do not affect this project.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Detection target | Water vapor / fog condensation; conductivity between parallel traces increases |
## How It Works

The core of the steam sensor is a moisture-sensitive sensing layer.

You can imagine it as a dry sponge biscuit: when the air is dry, there are almost no conductive “bridges” inside it, so its resistance is very high and it conducts almost no electricity. When there is more water vapor in the air, water molecules are adsorbed onto and into the surface of the sensing layer. The water molecules themselves are polar, which allows ions in the sensing layer to move, increasing its conductivity and significantly reducing its resistance.

So, inside the module, the sensing layer is connected in series with a fixed resistor to form a voltage divider: the power supply (V, 5V) enters through the V pin, passes through the sensing layer, and then through the fixed resistor to GND. The S pin is connected between the two.

This is why the voltage output from the S pin changes when the amount of water vapor changes: with the module used in this lesson and as shown in the demonstration, **the reading is low when dry (measured as 0) and rises as water vapor increases (up to around 4095)**; if your module batch has the opposite response, use measurements from both conditions as your guide.

![ Schematic](../media/KS6048.png)

Also, some pins on the controller board can only be used as outputs, while others determine the startup mode when powered on. We will not use them.

When water boils in the kitchen, a plume of white vapor rises from the kettle spout; in winter, when you take a hot shower, a layer of fog quickly forms on the mirror. This invisible water vapor can actually be “felt” with a small sensor.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Notes |
| --- | --- | --- |
| S (signal output) | GPIO34 | Analog signal input; the controller board reads values from 0 ~ 4095 here |
| V (positive power) | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO logic level |
| G (ground) | GND | They must share a common ground; otherwise, readings may fluctuate or remain at 0 |
| White LED module S | GPIO2 | Signal pin of the LED module |
| White LED module V | 3V3 | Positive power pin of the module; connect to the V column of the io2 row in the ANALOG area (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

![Wiring diagram](../media/p22_wiring.png)

Before connecting the power, check the wiring against the actual wiring diagram shown above.

## Example Program

The program blocks are shown below:

![Program blocks diagram](../media/p22_program.png)

## Program Explanation

![Program blocks, section](../media/p22_part01.png)

- Startup initialization: Set GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Steam sensor ready!`.

![Program blocks, section](../media/p22_part02.png)

- The main loop reads the raw value from the steam sensor on GPIO34 and prints `Steam: value`.

![Program blocks, section](../media/p22_part03.png)

- If the original reading multiplied by 0.1 is greater than 50 (approximately equivalent to an original reading above 500, indicating that steam has been detected): GPIO2 outputs a HIGH level and prints ` -> STEAM DETECTED`; otherwise, it outputs a LOW level and prints ` -> dry`; wait 0.5 seconds each cycle.

- **Threshold 500 and baseline adjustment**: `50` (approximately equivalent to an original reading of 500) is only a fixed example threshold; it is not guaranteed to be stable across all modules and environments. Room humidity, module batches, power supply, and placement can all raise or lower the dry baseline. Adjustment steps: ① First, observe the original readings over a period of time in the **dry state** and note the maximum value B; ② Then measure the reading when **breathing onto the sensor or bringing water vapor near it**, and note the response value W; ③ Set threshold T between B and W, with some margin (for example, if B≈100 and W≈3000, you can set T≈1000); ④ Change the `50` on the right in the block to `T × 0.1` (because the condition is `raw reading × 0.1 > threshold`). If the dry baseline B is already close to or above 500, a fixed threshold of 500 will make it print `STEAM DETECTED` continuously. You must first raise the threshold or recalibrate the comparison condition based on the measured baseline.

## Observed results

After the upload succeeds, `Steam sensor ready!` first appears in the serial monitor, followed by one line of readings every half second, for example, `Steam: 0 -> dry`:

1. **On a dry tabletop (baseline from this lesson's actual test)**: The reading is `Steam: 0`, and after `× 0.1` it is below 50. The white LED module connected to GPIO2 remains off, and the end of the line is `-> dry`. This 0 is the baseline under the actual test conditions; it does not mean that all modules and rooms will consistently start at 0. If your dry baseline is high, retest and reset the threshold using the method in “Program explanation.”
2. **Gently breathe onto the sensor's metal detection surface** (do not spray saliva onto it): The value after `Steam:` rises significantly (the screenshot shows actual readings jumping from 0 to 4095, 3559, 2203, and so on); when the reading `× 0.1` exceeds 50, the end of the line changes to `-> STEAM DETECTED`, and the small light turns on at the same time.
3. **After you stop breathing onto it**, the water vapor on the detection surface gradually dissipates, and the value gradually falls (dropping back to `0` at the end of the screenshot); the end of the line changes back to `-> dry`, and the small light turns off.
4. Pour warm water into a cup and place the sensor some distance above the rim, allowing the steam to drift toward it. You can see the same changes.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p22_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: No output in the serial monitor, or the reading is always 0**
Cause: The baud rate is incorrect, the wrong serial port is selected, or the module's S pin is not connected to the GPIO specified in the program.
Solution: Set the baud rate to 115200 and select the correct serial port; disconnect the power, then check the module wiring and ensure the components share a common ground.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse-connect V and G, and do not connect the signal wire to the positive power terminal.
