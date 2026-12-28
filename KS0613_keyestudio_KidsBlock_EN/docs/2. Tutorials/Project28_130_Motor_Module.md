# Project 28: 130 Motor Module

## Overview

In this project, we’ll also make a small motor device and have it run at low speed for a while, then at full speed for a while, and then stop, repeating continuously. We just need to connect the motor module to the ESP32 PLUS controller board and run the program. You’ll see the motor shaft turn round and round, and if you move closer, you can hear a faint “whirring” sound. The computer screen will also print whether it is currently running at low speed, full speed, or stopped.

## Required Components

Before getting started, one thing: **Do not plug in the Type-C USB cable yet**. Connect all the wires, check them one by one against the table below, and only power the controller board after confirming everything is correct. Don’t think this step is a hassle—when doing experiments, the thing we fear most is wiring while the power is on.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![130 motor module](../media/KS6038.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×4 | Type-C USB cable ×1 | 130 motor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board; this project mainly uses the 130 motor module. The module is powered directly by the V (5V) pin on the controller board’s DIGITAL header; no external power supply is needed.

## Get to Know the Components

In the previous lessons, we played with components such as LEDs, buzzers, and buttons. They either emit light, make sounds, or collect signals. The 130 motor module in this project is different: it is a component that “moves,” and belongs to the actuator category.

First, let’s look at what it looks like: a small square motor is fixed to a black circuit board, with four pins extending from one side of the board. The labels IN+, IN-, V, and G are printed beside them. A small plastic part is usually fitted onto the motor shaft so that you can attach a fan blade or a small wheel.

![ Pinout](../media/KS6038_pinout.png)

Let’s identify these four pins using the pin diagram: IN+ is the speed-control pin, which receives the PWM signal sent by the controller board to determine how fast the motor turns. IN- is the direction pin, which works with IN+ to determine the direction of rotation (this project keeps it LOW for forward rotation). V is the power pin, which supplies energy to the motor. G is the ground pin, the path for current to return. Here’s an especially important reminder: never reverse the V and G connections on the module. Connect V to power and G to ground. If they are connected in reverse, the driver components on the module may burn out as soon as power is applied. For module-type components, always identify the pins by the IN+ / IN- / V / G silkscreen on the actual component; don’t guess which is positive or negative.

### Technical Parameters

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Digital / PWM (forward and reverse rotation available) |
## How It Works

![ Schematic](../media/KS6038.gif)

If you connect the motor directly to a pin on the controller board, two problems arise: first, a controller board pin can only output a current of a few dozen milliamps, while the 130 motor needs several hundred milliamps to start, so it cannot drive it; second, the moment the motor is switched off, its coil produces a high reverse voltage “kickback,” which may damage the controller board.

The controller board can only output two kinds of signal: a 3.3V HIGH level and a 0V LOW level. It cannot directly supply the motor with “half the power.”

But we can use PWM: have the IN+ pin repeatedly output HIGH and LOW levels at an extremely fast rate, such as switching on and off a thousand times per second.

This “proportion of the total time spent at the HIGH level” is called the duty cycle.

The first step is to set the pin as an output, telling the controller board, “I want this pin to send out a signal, not read anything.”

The second is analogWrite(pin, value), which generates PWM. The second parameter ranges from 0 to 255 and is the key to speed control.

The H-bridge is built in, and the two control pins determine the direction of rotation; the motor is a 5 V device and must be powered by 5 V. Supplying less than the rated voltage (such as 3.3 V) is non-rated power supply; the H-bridge drive voltage is also insufficient, which may result in the motor not starting at all, weak rotation, or shaking—not just slower speed. The stall current is far greater than 200 mA; do not stall the motor for a long time.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire and power on only after confirming that everything is correct.

| Module pin | Controller board GPIO / power pin | Description |
| --- | --- | --- |
| IN+ (speed control) | GPIO25 | The controller board outputs a PWM signal from this pin to control the speed |
| IN- (direction) | GPIO26 | Keep LOW for forward rotation |
| V (power) | V (5V on the DIGITAL header) | The motor is rated for 5V; connect it to V (5V) on the DIGITAL header, not 3V3 |
| G (ground) | GND | Must share a common ground with the controller board to complete the current loop |

![Wiring diagram](../media/p28_wiring.png)

The ESP32 PLUS board has both 3.3V and 5V pins. Do not use 3.3V as a substitute for 5V for this module: 3.3V is a non-rated power supply, and the module’s drive voltage will be insufficient. The motor may not start at all, or may only shake/turn very weakly; it is not “just a little slower.” If you cannot find the 5V pin right away, check the board’s silkscreen for a pin labeled V / 5V. Do not connect V to 3V3 as a workaround.

## Example Program

The program blocks are shown below:

![Program block diagram](../media/p28_program.png)

## Program Explanation

![Program block sections](../media/p28_part01.png)

- Startup initialization: Set digital pin GPIO26 to output LOW, set the serial baud rate to 115200, and print `130 motor ready!`.

![Program block sections](../media/p28_part02.png)

- Low-speed section of the main loop: PWM pin GPIO25, channel CH2 (LT1), outputs 120; print `Low speed (PWM 120)` and wait 2 seconds.

- GPIO25 is assigned to LEDC channel **CH2 (LT1)** using the “PWM pin output” block; GPIO26 is set directly to LOW using the “Digital pin output” block, so there is no need to add a “Set pin mode” block. If you use another channel (for example, CH0), each of the three outputs must use a different channel, without conflicts.

![Program block sections](../media/p28_part03.png)

- Main loop full-speed section: Output 255 on the same channel, print `High speed (PWM 255)`, and hold for 2 seconds.

![Program block sections](../media/p28_part04.png)

- Main loop stop section: Output 0, print `Stop (PWM 0)`, hold for 1 second, then return to low speed.

## Observed results

![Experimental results](../media/p28_result.gif)

*Figure: Actual results while the program is running (animated)*

After the program uploads successfully, you will see the motor cycle through a fixed sequence:

1. **First 2 seconds**: The motor runs at low speed (PWM 120), with a quieter sound and slower rotation; the serial monitor prints `Low speed (PWM 120)`.
2. **Next 2 seconds**: The motor runs at full speed (PWM 255), with a louder buzzing sound and the fastest rotation; the serial monitor prints `High speed (PWM 255)`.
3. **Last 1 second**: The motor stops, the sound disappears, and the serial monitor prints `Stop (PWM 0)`.
4. The process then repeats automatically.

You can gently bring your finger near the edge of the module to feel the vibration, but **do not hold the shaft**, and do not insert foreign objects into the rotating parts. The experiment is successful if the motor turns, its speed changes noticeably between low and high, and it stops on schedule. If the motor only “twitches” at low speed without rotating continuously, change the low-speed value in the program from 120 to 160 and try again; some motors need more force to start.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p28_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: The program uploads, but the motor does not turn**
Cause: Adding “Set pin mode → OUTPUT” to GPIO25 unbinds PWM.
Solution: Delete the mode block for GPIO25 and keep only GPIO26 (direction pin).

**Problem: The serial monitor shows no output at all, but the motor still cycles through “low speed for 2 seconds → full speed for 2 seconds → stop for 1 second”**
Cause: The motor turning indicates that the program is running. The problem is only with the serial monitor settings (incorrect baud rate, wrong port selected, or a USB cable that cannot transmit data), not a fault in the motor signal wires.
Solution: Set the baud rate to 115200 and select the serial port connected to the controller board. If there is still no output, replace the USB cable with one that can transmit data.

**Problem: The serial monitor prints speed prompts, but the motor does not turn, only vibrates, or its speed does not change**
Cause: V is not connected to the DIGITAL header 5V (connecting it to 3V3 by mistake may prevent startup or cause weak vibration), IN+ is not connected to GPIO25, IN- is not connected to GPIO26, or G does not share a common ground; if the low-speed value of 120 is insufficient to start the motor, it may also only vibrate without rotating continuously.
Solution: Disconnect the power and check IN+→GPIO25, IN-→GPIO26, V→DIGITAL header V (5V), and G→GND; if it vibrates at low speed, change 120 in the program to 160 and try again. Under normal operation, the serial monitor prints `Low speed (PWM 120)`, `High speed (PWM 255)`, and `Stop (PWM 0)` in order, and the motor sound and speed change accordingly from slow to fast and then stop: if the serial monitor output changes but the motor does not move, check the wiring and power supply; if the motor works normally but the serial monitor shows no text, check only the serial monitor settings.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse the V and G connections, and do not connect signal wires to the positive power supply.
