# Project 12: Rotary Encoder Module

## Overview

In this project, we’ll connect a rotary encoder module to the ESP32 PLUS controller board to make a “knob counter” that counts clicks. After wiring it according to the table and running the program, slowly turn the knob to see the number increase or decrease one click at a time in the serial monitor: with the wiring in this lesson, the number increases when turned clockwise and decreases when turned counterclockwise.

## Required Components

Before getting started, disconnect power from the controller board. Insert all the wires, check them against the wiring table, and only then power the controller board using a Type-C USB cable. Only the hardware and cables included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![Rotary encoder module](../media/KS6049.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×5 | Type-C USB cable ×1 | Rotary encoder module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board. This project mainly uses a rotary encoder module, which is powered directly from the controller board’s header pins and does not require an external power supply.

## Get to Know the Components

The rotary encoder module looks much like a rotary potentiometer module; both are things you “turn,” but they work completely differently inside. A potentiometer is a variable resistor. It stays at the resistance corresponding to its current position, and the controller board reads a continuously varying voltage. The encoder, however, contains **switches**. It only detects “you just turned one click, and which direction you turned”; it does not tell you the exact angle at which it is currently stopped.

![Rotary encoder module pin diagram](../media/KS6049_pinout.png)

As shown by the pin labels in the image above, the CLK, DT, and SW signal pins all have a structure in which one side of the “switch contact” is connected to ground. No pull-up resistors are visible on the module itself. When using the “Initialize Encoder” block in the program, you only need to enter the DT and CLK pins. The block interface has no separate pull-up or pull-down option: whether the ESP32’s internal pull-ups are enabled depends on the extension’s default implementation and must be verified by testing (after powering on, check whether CLK and DT are at a stable HIGH level when idle and whether they change between high and low while turning). If neither an external pull-up is connected nor the extension enables the internal pull-ups, the pins will float and the readings will jump around.

| Parameter | Value |
| --- | --- |
| Module model | Rotary encoder module (EC11) |
| Operating voltage | DC 5 V |
## How It Works

![Rotary encoder module schematic](../media/KS6049.gif)

When a signal pin is disconnected, a resistor is needed to pull it to a defined HIGH level: if the controller side (or the extension’s default implementation) enables the ESP32 internal pull-up (approximately tens of kilohms), the pin will be pulled up to 3.3V when disconnected; without a pull-up, the pin will float when disconnected and its readings will be unstable. When connected, the signal pin is shorted directly to ground by the contact, becoming 0V.

Therefore, the key to this project is not explicitly writing `set pin mode`, but confirming that the pull-up is effective and that the signal HIGH level is within a safe range—the `initialize encoder` block only accepts the DT and CLK pins and initializes them; it has no separate pull-up or pull-down switch. Verify this step using the “Power-On Measurement” procedure below.

`wait` block: Pauses the program briefly before continuing. In this project, it sets the “Check Encoder” interval to once every 0.01 seconds: this avoids missing clicks when turning slowly and prevents the program from spinning idly and flooding the serial monitor.

At high rotation speeds, polling the A/B phases in the main loop may not sample fast enough, causing missed steps. The program in this lesson does not use interrupts; it polls once every 0.01 seconds in the main loop, which is suitable for turning slowly. Turning quickly may cause counts to be skipped. The button is an independent third digital input and is not used in this lesson’s program.

Each click increases (or decreases) the count by **1**: the number increases clockwise and decreases counterclockwise.
## Wiring Instructions

With the power off, wire the components according to the table below. Check each wire carefully before powering on.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| GND (ground) | GND | Must share a common ground; otherwise, the signal has no reference zero point |
| VCC (power) | 5V | Connect to the controller board’s 5V (V pin in the DIGITAL area); when powered at 5V, you must measure whether the signal HIGH level exceeds 3.3V. See “Power-On Measurement” below |
| CLK (phase A) | D25 (digital pin 25) | Phase signal A; the CLK pin in the program is 25 |
| DT (phase B) | D13 (digital pin 13) | Phase signal B; the DT pin in the program is 13 |
| SW (button) | D5 (digital pin 5) | Connects to ground when the knob is pressed; it is not used in this lesson’s program and can be left disconnected. D5 is shown in the diagram only for completeness |

![Lesson 12 wiring diagram](../media/p12_wiring.png)

Measure the signal voltage after powering on (whether this lesson’s extension enables the internal pull-ups is unknown, so verify by measurement): wire GND, VCC, CLK→D25, and DT→D13 according to the wiring table (SW can be left disconnected), then upload and run this lesson’s program to let “Initialize Encoder” execute. If the measured HIGH level is clearly above 3.3V, disconnect power immediately and do not continue running the program.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p12_program.png)

## Program Explanation

![Program block sections](../media/p12_part01.png)

- Startup initialization: Initialize the encoder (DT=GPIO13, CLK=GPIO25), open the serial port at 115200, and print `Rotary encoder ready! Turn the knob.`; declare the variables `Count = 0` and `lastCount = 0`.

![Program block sections](../media/p12_part02.png)

- Main loop begins: Read the cumulative value of encoder 1, divide it by 4 to convert it to the actual number of clicks, and store the result in `Count`.

![Program block sections](../media/p12_part03.png)

- Only when `Count` differs from `lastCount`, print `Count = ` and the current `Count` to the serial monitor, then update `lastCount` to `Count`; wait 0.01 seconds each cycle—the count increases when turning forward and decreases when turning backward.

## Observed Results

After a successful upload and setting the serial monitor baud rate to 115200, you should see a screen like this:

1. **When powered on**, the serial monitor first displays `Rotary encoder ready! Turn the knob.`, indicating that the controller board is ready.
2. **When nothing is turned**, the serial monitor remains quiet and does not refresh the numbers.
3. **Turn one notch slowly clockwise** (you will hear a “click”), and one line of `Count = 1` appears on the screen; turn one more notch and `Count = 2` appears. Turning five notches in succession displays 3, 4, and 5 in order.
4. **Turn it back counterclockwise**, and the numbers count backward: `Count = 4`, `Count = 3`... They can keep decreasing into negative numbers (such as `Count = -1`), which is normal.
5. After you stop, the number remains unchanged. When you turn it again, it continues to increase or decrease from the previous number.

Turning one notch adds (or subtracts) **1**: the number increases clockwise and decreases counterclockwise.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p12_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips

**Problem: There is no output in the serial monitor at all**
Cause: This is usually due to serial settings or a data cable issue (this lesson has no other visible output besides the serial monitor, so first confirm that the program was uploaded successfully).
Solution: Confirm the baud rate is 115200 and that the correct serial port and USB data cable are selected; upload the program again; then check that the controller board is receiving power properly.

**Problem: `Rotary encoder ready! Turn the knob.` appears in the serial monitor, but the number does not change when turned or remains at 0**
Cause: CLK/DT are not connected to D25/D13, there is no common ground, the signal pins do not have effective pull-ups, or the signal HIGH level exceeds the GPIO range, causing abnormal readings.
Solution: Disconnect the power and check CLK→D25, DT→D13, GND→GND, and VCC→5V; follow the “Measure the signal levels while powered on” steps to measure the stationary HIGH levels and switching transitions of CLK and DT, confirming they are ≤3.3V and switch normally; if they are >3.3V, disconnect the power, use a voltage divider, or connect VCC to 3V3 instead, then measure again. Leaving SW unconnected does not affect counting.

**Problem: Upload fails with a flash communication error**
Cause: CLK is connected to GPIO12 (a boot configuration pin), causing the Flash voltage to be pulled high.
Solution: Move CLK from D12 to D25; check DT→D13 and SW→D5, then upload again.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal wires to the positive power supply terminal.
