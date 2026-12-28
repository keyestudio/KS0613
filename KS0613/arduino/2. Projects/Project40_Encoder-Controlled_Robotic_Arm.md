# Project 40: Encoder Robotic Arm

## Overview

Turn the number of detents rotated on the encoder into the servo angle with just one conversion in between. Each detent increases or decreases the angle by 30 degrees, the servo moves to the corresponding position, and the digital display shows it simultaneously, with the angle always limited to 0–180 degrees.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×12 | USB Type-B cable ×1 |
| ![Rotary encoder module](../media/KS6049.jpg) | ![9G servo](../media/67800230.jpg) | ![4-digit display module](../media/KS6060.jpg) |
| Rotary encoder module ×1 | 9G servo ×1 | 4-digit display module ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses a rotary encoder module, a 9G servo, and a 4-digit display module. (Male-to-female jumper wires)

> Tip: The rotary encoder is one of the few modules in the kit that can tell you which direction it is turning and how many steps it has turned, making it more suitable than a potentiometer for precise angle control. It has 5 wires, so be sure to connect them all.

## How it works

The program connects both phases, A and B, to interrupt pins and determines the direction of rotation based on the valid transition sequence of quadrature encoding. It counts one click only on the falling edge of phase A and uses 3 milliseconds of debouncing to filter out transient mechanical contact bounce. Therefore, turning to 0 or 180 will not cause the angle to momentarily jump back to 30 or 150 degrees.

![Rotary encoder module principle](../media/KS6049.gif)

The controller board outputs a series of 50Hz PWM pulses. The width of the pulse's HIGH logic level corresponds to the target angle—about 1.0ms corresponds to 0 degrees, and the angle increases as the pulse width increases (commonly up to 2.0ms for 180 degrees).

![9G servo principle](../media/67800230.gif)

How the numeric display shows numbers: The 4-digit numeric display is driven by a TM1650 chip and can be controlled using only two wires, CLK and DIO, saving pins.

Turn the knob → the servo moves + the number on the digital display changes; all three are synchronized.

The encoder’s A and B phases have a 90° phase difference. Quadrature decoding distinguishes clockwise from counterclockwise rotation based on valid transition sequences, counts one step only on the specified edge, and uses a few milliseconds of debouncing to filter contact bounce. The servo uses 50 Hz pulse widths and an internal potentiometer to form a closed-loop position control system, keeping the arm at the target angle. The TM1650 drives the digital display over a two-wire serial connection, with the chip automatically decoding segment codes and performing dynamic scanning. Thus, the knob sets the angle, the servo executes the movement, and the digital display updates synchronously, forming an intuitive human-machine interaction. If the servo jitters or segments are missing from the display, first check whether the power supply is insufficient, then verify that CLK/DIO are not connected in reverse; a common ground for all three modules is essential for normal communication.
## Wiring instructions

Disconnect the power, then wire the components according to the table below.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| G | GND | Ground |
| V | 5V | Module power supply |
| CLK | Digital pin 2 | A-phase signal, detects “that it has turned” |
| DT | Digital pin 3 | B-phase signal, determines “which way it turns” |
| SW | Digital pin 4 | Button signal when the knob is pressed (not used in this project) |

| Servo wire color | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Brown | GND | Must be connected; otherwise, the servo will jitter |
| Red | 5V | Servo power source; must be connected to 5V |
| Orange | Digital pin 9 | Angle control signal |

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| VCC | 5V | Module power supply |
| GND | GND | Ground |
| CLK | A5 pin | Clock line, dedicated to hardware I2C |
| DIO | A4 pin | Data line, dedicated to hardware I2C |

![Wiring diagram](../media/p40_wiring.png)

When operating under load or for extended periods, supply the servo separately with an external DC power supply rated at 4.8–6 V (5 V in this example) and capable of supplying at least 1 A. Connect the negative terminal of the servo power supply to Uno GND to share a common ground; keep the signal wire connected to D9. Do not connect the external power supply’s positive terminal to the Uno’s 5V / USB power rail (and do not back-feed power into USB). Before wiring, unplug the USB Type-B cable from the controller board and disconnect the power.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p40_flowchart.png)

**Flow summary**: Encoder pulses are counted in real time by the encoderISR() interrupt; the main loop only refreshes on demand: every 10 ms it compares encoderPos with lastPos and, only when the value changed, converts it to an angle and updates the servo and the 7-segment display, avoiding repeated refreshes.

## Example sketch

This sketch uses interrupts to monitor the encoder’s two-phase A and B signals, determine from their quadrature sequence which direction the knob turns and how many detents it moves, and then, for each detent, increment or decrement the count by 1 and increase or decrease the angle by 30 degrees. The servo moves to the new angle, and the display shows the current angle. The sketch starts at 90 degrees (the midpoint), leaving room to turn in either direction. The count is always limited to 0–6, with 3 milliseconds of debounce.

The servo library `Servo` is included with the Arduino AVR core and does not need to be installed; the digital display also requires installing the `TM1650` library (which depends on `Wire`, included with the core). The verified versions and installation instructions are in “3.2 Required Libraries.”

```cpp
/*
 * File name: Encoder Robotic Arm
 * Function: Encoder controls a servo robotic arm
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>
#include <Servo.h>

#define ENC_A 2 // Encoder phase A (CLK), D2 = INT0 (hardware interrupt)
#define ENC_B 3 // Encoder phase B (DT), D3 = INT1

TM1650 display;
Servo armServo;

const int stepAngle = 30;           // Degrees per encoder step (30 deg: six steps cover 0-180)
const int MAX_POS = 180 / stepAngle; // Position is clamped here, not at display time

volatile int encoderPos = MAX_POS / 2; // Start in the middle (90 deg), modified in ISR
int lastPos = encoderPos;

const unsigned long STEP_DEBOUNCE_MS = 3; // Ignore contact bounce at the limits
volatile unsigned long lastStepMs = 0;
volatile unsigned long aHighSince = 0;    // Time when A last went HIGH
int lastEncState = -1;                    // Previous (A,B) state, Gray code

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

void encoderISR() {
 int a = digitalRead(ENC_A);
 int b = digitalRead(ENC_B);
 int state = (a << 1) | b;  // 00=0, 01=1, 11=3, 10=2
 if (state == lastEncState) return;

 // Valid quadrature steps only; reject glitches that jump two bits at once
 static const int nextState[4] = {1, 3, 0, 2};
 static const int prevState[4] = {2, 0, 3, 1};
 int old = lastEncState;
 lastEncState = state;
 if (old < 0) return;
 if (nextState[old] != state && prevState[old] != state) return;

 unsigned long now = millis();
 // A must stay HIGH for at least 3 ms; rejects bounce at the 0/180 limits
 if (((old & 2) == 0) && ((state & 2) != 0)) aHighSince = now;
 bool aFell = ((old & 2) != 0) && ((state & 2) == 0);
 if (!aFell) return;
 if (now - aHighSince < STEP_DEBOUNCE_MS) return;
 if (now - lastStepMs < STEP_DEBOUNCE_MS) return; // contact bounce -> ignore
 lastStepMs = now;

 int next = encoderPos + (b == LOW ? 1 : -1);
 next = constrain(next, 0, MAX_POS);  // 0/180: no accumulation, instant reverse
 encoderPos = next;
}

void setup() {
 Serial.begin(115200);
 pinMode(ENC_A, INPUT_PULLUP);
 pinMode(ENC_B, INPUT_PULLUP);
 lastEncState = (digitalRead(ENC_A) << 1) | digitalRead(ENC_B);
 attachInterrupt(digitalPinToInterrupt(ENC_A), encoderISR, CHANGE);
 attachInterrupt(digitalPinToInterrupt(ENC_B), encoderISR, CHANGE);

 Wire.begin();
 display.init();
 display.setBrightness(7);

 armServo.attach(9);
 armServo.write(90);
 showNum(90);
 Serial.println("Encoder Arm Ready");
}

void loop() {
 if (encoderPos != lastPos) {
 lastPos = encoderPos;
 int angle = constrain(encoderPos * stepAngle, 0, 180); // 0-180, safety clamp

 armServo.write(angle);
 showNum(angle);
 Serial.println(angle);
 }
 delay(10);
}
```

## Code explanation

This sketch implements the core functions of the encoder robotic arm. Let’s look at it section by section:

**1. Include libraries and create objects**

```cpp
#include <Wire.h>
#include <TM1650.h>
#include <Servo.h>
TM1650 display;
Servo armServo;
```

*   `TM1650` is a seven-segment display driver library that packages “display a number” into a simple function; `Servo` is a servo library, so controlling a servo takes just one `write(angle)` statement. The two libraries each control one output module and do not interfere with each other.

**2. Read the encoder using interrupts**

```cpp
volatile int encoderPos = MAX_POS / 2; // start at center, 90 degrees
attachInterrupt(digitalPinToInterrupt(ENC_A), encoderISR, CHANGE);
attachInterrupt(digitalPinToInterrupt(ENC_B), encoderISR, CHANGE);
```

*   **Interrupts** are used here: both phases A and B are attached to `CHANGE`, and a change in the logic level of either phase triggers `encoderISR()`. The interrupt first combines A and B into the quadrature states 00/01/11/10, and accepts only adjacent-state changes allowed by the state machine (filtering out glitches where both bits change at once). It then counts steps according to the conditions in the program: it increments or decrements by one step only on a falling edge of phase A, when phase A has previously remained HIGH for at least 3 ms and at least 3 ms have elapsed since the previous step (the direction is determined by the B logic level at that moment). Compared with ordinary loop polling, interrupts can respond more quickly to logic-level changes, but mechanical contact bounce, the 3 ms debounce window, and excessively fast rotation may still cause missed counts or filter out some edges; it cannot guarantee that “not a single step will be missed.”

The `volatile` keyword tells the compiler, "This variable may be modified at any time by an interrupt; do not optimize it." It is essential in interrupt routines.

```cpp
int state = (digitalRead(ENC_A) << 1) | digitalRead(ENC_B); // 00/01/11/10
if (nextState[old] != state && prevState[old] != state) return; // filter out invalid transitions
bool aFell = ((old & 2) != 0) && ((state & 2) == 0); // count only on A falling edge
if (now - aHighSince < STEP_DEBOUNCE_MS) return; // A must stay HIGH for 3 ms
if (now - lastStepMs < STEP_DEBOUNCE_MS) return; // 3 ms debounce
encoderPos = constrain(encoderPos + (b == LOW ? 1 : -1), 0, MAX_POS);
```

*   Direction detection: combine the A and B logic levels into the quadrature state sequence 00→01→11→10→00, and accept only adjacent-state changes in the sequence; discard any glitches where both bits change at once. Read B at the moment A falls: if B is LOW, increment by one step; if HIGH, decrement by one step. This way, even if the contacts bounce slightly at the limit, it will not be misinterpreted as a one-step reversal.

**3. Position count limiting and angle conversion**

```cpp
const int stepAngle = 30;            // 30 degrees per step
const int MAX_POS = 180 / stepAngle; // 6 steps in this version
volatile int encoderPos = MAX_POS / 2; // start at center, 90 degrees
// inside encoderISR():
next = encoderPos + (b == LOW ? 1 : -1);
next = constrain(next, 0, MAX_POS);  // clamp below 0 to 0 and above MAX_POS to MAX_POS
encoderPos = next;
```

*   Each detent counts as 30 degrees, so 0～180 degrees corresponds to 0～6 detents. **Apply the limit to the count `encoderPos`**, rather than only limiting the final angle: if the count keeps increasing and the angle is only clamped to 180 for display, the extra detents turned beyond 180 will accumulate unnoticed. When you turn back, the servo and digital display will not move until these "excess detents" have been unwound, making it look as though there is no response. Now the count itself stops within 0～6; further turning has no effect once the upper limit is reached, and reversing direction produces an immediate response. Add another `constrain(angle, 0, 180)` when displaying for an extra safeguard.
*   The servo's physical range is only 0～180 degrees. Limiting the range also prevents gear damage caused by the servo continuing to push against its end stop.

```cpp
armServo.write(angle);
showNum(angle);
```

*   `write(angle)` to make the servo rotate to the target angle, and `showNum()` to display the angle on the digital tube. One input (the encoder) drives two outputs at the same time—this is the core of an integrated project.

## Expected results

![Experimental result](../media/p40_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. On power-up, the servo moves to **90 degrees (center position)**, the numeric display shows `90`, and the serial port first prints a line of `Encoder Arm Ready`. Starting from the center leaves room to rotate in both the clockwise and counterclockwise directions.
2. Turn the encoder knob clockwise, and the servo rotates toward 180 degrees, the number on the numeric display increases, and the serial port prints the angle at the same time; turn it counterclockwise, and the servo rotates toward 0 degrees and the number decreases. The default sketch moves 30 degrees per detent (0, 30, 60, 90, 120, 150, 180); the screenshot below shows a finer-step version with `stepAngle` changed to 5 degrees, so the values shown are multiples of 5 such as 40, 15, 0, 5, 0, 15, 40, 75, 80, 85, and 95.
3. After reaching 180 degrees, if you continue turning clockwise, the number stays at 180 without increasing further, and the servo also remains at 180 without moving; at this point, turn it back counterclockwise by one detent, and the number immediately decreases and the servo immediately follows back. There is no need to first “undo” the extra turns (the limiting is effective).
4. The Serial Monitor also prints the angle values for easy verification.

Turn the knob → the servo moves + the number on the seven-segment display changes, all three in sync. If the number jumps erratically, it is most likely a problem with the encoder wiring or direction detection.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p40_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps printing 0, and turning the knob does not change the servo/digital display**
Cause: The original program started at 0 degrees. If you turn it in the “decrease” direction, the count is limited to 0, so the angle naturally remains 0; or the encoder is not triggering an interrupt.
Solution: This version now starts at the 90-degree center position, so it can turn in both directions. If it still does not move, make sure CLK→D2 and DT→D3 are firmly connected, and that GND and 5V are connected.

**Problem: The number jumps several steps when turning one detent, or the direction is reversed**
Cause: The encoder’s mechanical contacts can rapidly switch on and off during transitions, or a step may be misread as one in the opposite direction. If the direction is reversed, the A/B phase order differs from what is expected.
Solution: This program filters invalid transitions using the quadrature state sequence and adds 3 milliseconds of debounce on the A falling edge (there is no need to add a filter capacitor). If the direction is reversed, swap DT from D3 to D2 and CLK from D2 to D3, and swap the pin definitions for `ENC_A`/`ENC_B` in the program.

Safety tip: Disconnect the power before wiring; do not forcibly stop the servo from turning; do not reverse the digital display connections CLK→A5 and DIO→A4.
