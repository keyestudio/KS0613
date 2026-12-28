# Project 12: Rotary Encoder Module

## Overview

A potentiometer can drift after it wears out, and it cannot count how many steps it has turned. A rotary encoder outputs a set of out-of-phase pulses for each step. In this project, turning clockwise increments the count by 1, turning counterclockwise decrements it by 1, and pressing the knob resets it to zero.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Rotary encoder module](../media/KS6049.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×5 | USB Type-B cable ×1 | Rotary encoder module ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses the rotary encoder module. Power it using the validated USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

In previous projects, we used a rotary potentiometer module. It is like a faucet: turning it all the way in one direction gives one value, and turning it back gives another value. Once turned all the way, it can no longer turn.

The rotary encoder module you have received this time is a little different. Take it in your hand and examine it carefully:

- On the front is a small metal knob that can **keep turning in one direction without ever reaching an end stop**. It gives a slight “click” as it turns; each click is one step.
- The knob can also **be pressed down like a button**. When pressed, it makes a “click” and springs back.
- 5 metal pins extend from the bottom of the module. The silkscreen labels beside them are **GND, VCC, CLK, DT, SW**, corresponding in order to ground, positive power, phase A, phase B, and the button:

| Module silk-screen label | Function |
| --- | --- |
| GND | Power negative terminal; connect to GND on the controller board |
| VCC | Power positive terminal; connect to 5V on the controller board |
| CLK | Phase A; outputs signal 1 when rotated |
| DT | Phase B; outputs signal 2 when rotated |
| SW | Button signal when the knob is pressed |

![Pinout diagram](../media/KS6049_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Digital (Phase A / Phase B + button) |
| Encoder type | EC11 incremental, with push switch |
| Output method | Quadrature pulses; direction and count can be determined |
## How it works

The EC11 has an **internal mechanical contact structure**: the knob drives metal spring contacts to periodically connect and disconnect two sets of contacts, A and B, outputting digital pulses with different phases; below the knob there is also a push-button switch SW, independent of A/B, which closes when pressed and is used for resetting or confirmation.

Direction is determined by the order in which the A and B contacts switch: when rotating clockwise, phase A leads phase B; when rotating counterclockwise, phase B leads phase A (if the actual direction is reversed, swap the CLK/DT wires).

Counting the pulses gives the number of steps rotated, and checking the phase sequence gives the direction of rotation. Combining the two tells you how far and in which direction it turned; SW is detected separately to determine “whether it has been pressed.”

![Schematic](../media/KS6049.gif)

In this example, the two A/B phases are polled by `loop()`; any digital pin can be used (the example uses D2 and D3); fast rotation may cause steps to be missed. SW is an independent mechanical push-button input and requires software debouncing.

A potentiometer wears out over time, causing its readings to drift, and it cannot count how many steps it has turned.

The EC11’s A and B phases produce four stable level combinations as it rotates. Clockwise and counterclockwise rotation pass through these four states in different orders, so recording the previous combination makes it possible to determine direction and accumulate the number of steps; this is called quadrature decoding. The metal spring contacts can also bounce when they make contact. After detecting a transition, you can wait a few hundred microseconds before confirming it, or use a state machine to filter invalid transitions and prevent a single step from being counted repeatedly.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Module GND | GND | Power negative terminal; must be connected, or the circuit will not work |
| Module VCC | 5V | Power positive terminal; supplies power to the module |
| Module CLK | D2 (digital pin 2) | Phase A signal; the program uses it to detect that it has “turned” |
| Module DT | D3 (digital pin 3) | Phase B signal; the program uses it to determine “which way it turns” |
| Module SW | D4 (digital pin 4) | Button signal when the knob is pressed |

![Wiring diagram](../media/p12_wiring.png)

The wiring is simple: first power the module (the GND and VCC wires), then connect the three signal wires to D2, D3, and D4 in order.

## Example sketch

This program does three things: add 1 or subtract 1 each time the knob is turned one notch, display the number in real time in the Serial Monitor, and reset the number to zero when the knob is pressed.

```cpp
/*
 * File name: Rotary Encoder
 * Function: Encoder counts up and down, button resets to zero
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 12 - Rotary encoder module
const int pinCLK = 2; // CLK: phase A
const int pinDT = 3; // DT: phase B
const int pinSW = 4; // SW: button

int lastCLK; // Previous CLK state
int lastSW = HIGH; // Previous button state
long count = 0; // Counter

void setup() {
 Serial.begin(115200);
 pinMode(pinCLK, INPUT_PULLUP);
 pinMode(pinDT, INPUT_PULLUP);
 pinMode(pinSW, INPUT_PULLUP);

 lastCLK = digitalRead(pinCLK);
 Serial.println("Rotary Encoder Ready");
 Serial.print("Count = ");
 Serial.println(count);
}

void loop() {
 // Detect the moment CLK goes from HIGH to LOW, meaning one step has passed
 int clk = digitalRead(pinCLK);
 if (clk == LOW && lastCLK == HIGH) {
 if (digitalRead(pinDT) == HIGH) {
 count++; // Clockwise
 } else {
 count--; // Counterclockwise
 }
 Serial.print("Count = ");
 Serial.println(count);
 }
 lastCLK = clk;

 // Button: debounce, then reset to zero
 int sw = digitalRead(pinSW);
 if (sw == LOW && lastSW == HIGH) {
 delay(20);
 if (digitalRead(pinSW) == LOW) {
 count = 0;
 Serial.println("Reset -> Count = 0");
 }
 }
 lastSW = sw;
}
```

After uploading the sketch, **open the Serial Monitor and set the baud rate in the lower-right corner to 115200**; otherwise, you will only see a bunch of garbled characters.

## Code explanation

This sketch implements the core functions of the rotary encoder module. Let’s look at it in sections:

**1. Define pins and variables**

```cpp
const int pinCLK = 2;
const int pinDT = 3;
const int pinSW = 4;
```

*   We store the pin numbers in names instead of writing “2,” “3,” and “4” all over the program. The benefit is that if you later move the wires to pins 5, 6, and 7, you only need to change these three lines. `const` means “this value will not change later”; it serves as a reminder to yourself to avoid changing it by accident.

```cpp
long count = 0;
```

*   `count` is our counter. We use `long` (long integer) rather than `int` because `int` can only go up to 32767; if you keep turning in the positive direction, it will overflow and become negative. `long` can hold values up to more than two billion, so you won’t run into problems with normal turning.

**2. setup() Startup preparations**

```cpp
Serial.begin(115200);
```

*   Start serial communication and tell the controller board to “talk to the computer at 115200 bits per second.” This number must match the setting selected at the bottom right of the Serial Monitor. If the two don’t match, you’ll see garbled text.

```cpp
pinMode(pinCLK, INPUT_PULLUP);
```

*   Set all three signal pins as inputs and enable the internal pull-up resistors. This keeps the pins steadily at a HIGH logic level under normal conditions; they go LOW only when the switches inside the module close. If you change this line to `INPUT` and the module’s internal pull-up happens not to be connected, the readings will jump around and the number will increase wildly on its own.

```cpp
lastCLK = digitalRead(pinCLK);
```

*   At startup, first “take note of the current state” so that the first loop iteration is not mistakenly interpreted as an edge.

**3. loop() Detecting rotation**

```cpp
if (clk == LOW && lastCLK == HIGH) {
```

*   This is “edge detection”: the current reading is LOW, while the previous reading was HIGH, which means that a “HIGH-to-LOW” transition just occurred. The condition is true only at this instant, so **one detent increases the count only once**. If you remove the `lastCLK == HIGH` condition and write `if (clk == LOW)`, the count will increase by 1 on every loop iteration for as long as CLK is held LOW; one detent could then add dozens to the count.

```cpp
if (digitalRead(pinDT) == HIGH) {
 count++;
} else {
 count--;
}
```

*   At the instant the edge is detected, immediately check whether phase B is HIGH or LOW to decide whether to increment or decrement. This is the same “which comes first” logic from the previous section. If you swap `count++` and `count--`, clockwise rotation will decrement by 1—this is also a second way to correct the direction.

```cpp
lastCLK = clk;
```

*   At the end of each loop iteration, save the current state as the “previous” state for the next comparison.

**4. Button reset**

```cpp
if (sw == LOW && lastSW == HIGH) {
 delay(20);
 if (digitalRead(pinSW) == LOW) {
```

*   After first detecting a press, wait 20 milliseconds for mechanical bouncing to settle, then read again to confirm. Only if both readings are LOW do we consider it a “real press.” `delay(20)` pauses the program for 20 milliseconds; if you happen to be turning the knob very quickly during this time, it may miss one detent. This has no effect on this project, but you will need to use another method for high-speed counting projects.

```cpp
if (sw == LOW && lastSW == HIGH) {
```

*   `lastSW == HIGH` here ensures that **holding the button down resets the count only once**, rather than resetting it on every loop iteration.

## Expected results

After the upload succeeds and the Serial Monitor baud rate is set to 115200, you should see the following in this order:

1. **The moment you open the Serial Monitor**, the screen first prints `Rotary Encoder Ready`, followed immediately by `Count = 0`, indicating that the sketch is running.

2. **Turn clockwise one notch** (you will hear a “click”), and a new line `Count = 1` appears on the screen; turn one more notch, and `Count = 2` appears; turn it five notches in succession, and the numbers become 3, 4, and 5 in order.

3. **Turn it counterclockwise to go back**, and the numbers start counting down: `Count = 4`, `Count = 3`… They can keep decreasing into negative numbers, for example `Count = -1`. This is normal and means subtraction is working properly.

4. **Press the knob down once**, and the screen prints one line, `Reset -> Count = 0`; the number returns to 0. Release it and continue turning, and it starts counting up from 0 again.

Each notch increases (or decreases) the number on the screen by **1**; the number increases when turned clockwise and decreases when turned counterclockwise; pressing the knob once resets it to 0.

If turning one notch increases the number by 3 or 4, this is usually because a wire is not firmly connected or the module contacts are bouncing. Check the troubleshooting tips below first; don't rush to rewrite the program.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p12_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The number in the Serial Monitor does not respond at all when the knob is turned**
Cause: Usually, a signal wire is not connected—the CLK or DT wire is not plugged into D2 or D3.
Solution: Disconnect the power and reconnect all five wires.

**Problem: The number jumps several times when the knob is turned one notch**
Cause: One possibility is poor contact in a jumper wire.
Solution: Replace the jumper wire with a new one.

**Problem: The direction is reversed: the number gets smaller when turned clockwise; or pressing the knob has no effect**
Cause: If the direction is reversed, the CLK and DT positions do not correspond to the direction you are turning.
Solution: To reverse the direction, swap CLK and DT.

Safety tips: Disconnect power before wiring to prevent short circuits; do not reverse-connect V/G; turn the knob gently, and grip the plastic head when pulling out wires.
