# Project 29: 9G Servo

## Overview

In this project, we’ll make a 9G servo do what we tell it: first turn to 0 degrees and pause, then turn to 180 degrees and pause, as if nodding hello from side to side. It’s simple: connect the servo’s three wires to the ESP32 PLUS controller board, then run the program we’ve written. You’ll see the servo’s small arm turn from one end to the other, pause, and then turn back, while the serial monitor on your computer displays the angle where it is currently stopped.

## Required Components

Before you begin, one reminder: **do not plug in the Type-C USB cable yet**. Connect all the wires and check them one by one against the table below. Once you’ve confirmed they’re correct, power on the controller board. Components with motors, such as servos, are especially vulnerable to damage if you unplug or connect wires while powered.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![9G servo](../media/67800230.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×3 | Type-C USB cable ×1 | 9G servo ×1 |

**Component description**: The controller board is an ESP32 PLUS controller board. This project mainly uses a 9G servo. The servo draws power directly from the controller board: connect the red wire V to the board’s V (5V), the brown wire G to the board’s GND, and the orange wire S to GPIO13. No external power supply is needed.

About choosing jumper wires: The three-pin connector supplied with the 9G servo has a **female housing** (with three small holes inside). If the corresponding connection on your controller board is a **male pin header**, you can plug the connector directly onto it. If that row on your controller board has **female headers**, you’ll need to use jumper wires as an adapter—insert the male end into the female header and connect the female end to the servo connector (or bring out the signal wire separately). First check the actual connectors on your board, then decide which method to use.

## Get to Know the Components

We’ve used the ESP32 PLUS controller board, jumper wires, and Type-C USB cable in previous lessons, so we won’t explain them again. There’s only one new component in this project: the **9G servo**.

Hold it in your hand and you’ll see a small blue (or black) square with a white plastic arm on top and three connected wires extending from the side. This small square actually contains four things: a tiny DC motor, a set of plastic reduction gears, a potentiometer (a miniature version of a small “rotary potentiometer”), and a small control circuit board. The motor has little power and a high speed. The gear set reduces the speed and increases the force, which is then delivered through the output shaft. The potentiometer closely tracks the current angle of the output shaft and “reports” its position to the control circuit. So a servo isn’t a simple motor that just “turns when powered”; it can tell where it has turned to. That is the fundamental difference between a servo and an ordinary motor.

![ Pinout diagram](../media/67800230_pinout.png)

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 4.8 – 6 V |
| Control signal | PWM, pulse width 1000 – 2000 µs |
| Rotation angle | 0° ~ 180° |
## How It Works

The control circuit inside the servo receives commands while measuring the actual angle of the output shaft using the potentiometer.

The control signal is a square wave with a fixed frequency: it arrives once every 20 milliseconds, or 50 times per second (this is the 50Hz listed in the specifications table).

What really matters is how long the “HIGH level lasts” in each pulse—that is, the pulse width.

You don’t need to calculate the pulse width yourself in the program: use the “Set servo pin 13 to output angle using channel 0” block to specify the target angle (0–180 degrees). The block automatically converts it to the corresponding pulse width to drive the motor.

![ Schematic](../media/67800230.gif)

The diagram above shows the loop “command pulse width → control circuit → motor rotation in either direction → gear reduction → output shaft → potentiometer feedback.” You can see an arrow looping from the output shaft back to the control circuit—that’s what “closed loop” means.

Another concept is PWM (pulse-width modulation): the controller board switches the pin on and off at a very high speed, controlling the proportion of time it is “on” to produce different pulse widths.

The diagram above shows the pin assignments. The orange, red, and brown wires each have a different function. If connected incorrectly, the servo may either fail to respond or stop working altogether.

Gear reduction increases torque, but the stall current can rise sharply, so test without a load first to find a safe angle.
## Wiring Instructions

With the power off, connect the wires according to the table below: orange wire to GPIO13, red wire to 5V, and brown wire to GND.

| 9G servo lead | Controller board GPIO / power | Description |
| --- | --- | --- |
| Orange wire (signal S) | GPIO13 | The pulse signal enters the servo here; this is servoPin in the program |
| Red wire (positive power V) | V | The servo requires 4.8V~6V. The controller board’s 5V pin is suitable; insufficient voltage can cause weak movement or erratic shaking (the DIGITAL V pin) |
| Brown wire (ground G) | GND | It must share a common ground with the controller board; otherwise, the signal has no reference and the servo may turn erratically or not move |

⚠️ Never reverse the three wires. Reversing the red and brown wires will burn out the servo. Make sure the signal wire is connected to GPIO13. Do not hot-plug; unplug the Type-C cable before changing the wiring.

![Wiring diagram](../media/p29_wiring.png)

The image shows the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this document.

## Example Program

The program blocks are shown below:

![Program blocks](../media/p29_program.png)

## Program Explanation

![Program blocks, segmented](../media/p29_part01.png)

- Startup initialization: Open the serial monitor at 115200 and print `9G Servo ready!`.

![Program blocks, segmented](../media/p29_part02.png)

- First half of the main loop: Set servo pin GPIO13 (channel 0) to output 0°, print `Servo: 0 deg`, and hold for 1 second.

![Program blocks, segmented](../media/p29_part03.png)

- Second half of the main loop: Turn the servo to 180°, print `Servo: 180 deg`, hold for 1 second, then return to 0°.

## Observed Results

![Experiment results](../media/p29_result.gif)

*Figure: What actually happens while the program is running (animated image)*

After the upload succeeds, you should see the following:

1. **When powered on**, the servo first moves to the 0-degree end, with the arm pointing to the starting point, while the serial monitor prints `Servo: 0 deg`.
2. **After about 1 second**, the arm moves to the other end at 180 degrees, and the serial monitor prints `Servo: 180 deg`.
3. **After about another second**, the arm moves back to 0 degrees, repeating this cycle: “turn over—wait 1 second—turn back—wait 1 second.”
4. You can tape a small piece of paper to the arm to make its swing angle easier to see. When you gently touch the arm, you will feel it pushing back; this is the servo holding its position and is normal.

To make it stop at another angle, change the numbers in the program for “move to 0 degrees” and “move to 180 degrees” to any values between 0 and 180, then upload the program again.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p29_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Issue: Serial output is normal, but the servo does not move or jitters**
Cause: The servo power is connected to 3.3V, or GND does not share a common ground.
Solution: After disconnecting the power, connect the red wire to 5V, the brown wire to GND, and the orange wire to GPIO13. Check the connections before powering on again.

**Issue: No output in the serial monitor**
Cause: The baud rate is incorrect, the wrong serial port is selected, or the USB cable can supply power but cannot transmit data.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Issue: The angle command changes, but the servo does not move**
Cause: The signal pin is not connected to GPIO13, the servo power is connected to 3.3V, GND does not share a common ground, or the arm is stuck. `Servo: 0 deg` / `Servo: 180 deg` printed in the serial monitor are target angle commands sent by the program, not position feedback; printing 0 degrees is a normal startup command, not a sensor fault.
Solution: After disconnecting the power, check that the red wire is connected to 5V, the brown wire to GND, and the orange wire to GPIO13. Confirm they share a common ground before powering on again.

Safety tip: Always disconnect the power before connecting or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
