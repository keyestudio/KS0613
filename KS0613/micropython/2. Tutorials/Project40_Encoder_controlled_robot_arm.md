# Project 40: Encoder Robotic Arm

## Overview

The encoder robotic arm combines a rotary encoder, a 180° servo, and a 4-digit seven-segment display. In this project, connect encoder phase A to GPIO14 and phase B to GPIO13, the servo signal to GPIO26, and the seven-segment display CLK to GPIO22 and DIO to GPIO21. Turn clockwise by one detent to increase the angle by 30 degrees, or counterclockwise to decrease it by 30 degrees. The angle is limited to 0~180 degrees: subtracting at 0 keeps it at 0, and adding at 180 keeps it at 180. The servo, seven-segment display, and serial monitor all output the current angle.

## Required Components

Before you begin, clear the tabletop and leave out only the items needed for this project. Do not let the jumper wires get tangled together. We have used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in the previous dozens of lessons, so we will not explain how to use them again here. This project uses three components together: the rotary encoder is for “turning,” the servo is for “movement,” and the 4-digit seven-segment display is for “displaying.”

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![Rotary encoder module](../media/KS6049.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Rotary encoder module ×1 |
| ![9G Servo ](../media/67800230.jpg) | ![4-Digit Seven-Segment Display Module ](../media/KS6060.jpg) | ![Jumper Wires ](../media/10220007.jpg) |
| 9G Servo ×1 | 4-Digit Seven-Segment Display Module ×1 | Jumper Wires ×12 |

**Component Description**: The development board is an ESP32 PLUS development board. This project mainly uses a rotary encoder module, a 9G servo, and a 4-digit seven-segment display module. For long-term operation, it is recommended that you add an external power supply and connect it to the development board.

The key parameters of the three components are organized in a table. Spend two minutes reviewing it before wiring; it will come in handy when debugging the program later (use the pin names printed on your modules as the reference. Some batches are labeled GND/VCC/SIG, which have the corresponding meanings):

| Component | Operating Voltage | Measurement/Control Range | Accuracy/Resolution | Interface Type | Pin Definitions |
|---|---|---|---|---|---|
| Rotary encoder | 3.3–5V | Continuous rotation, with no mechanical stops; about 20 detents per revolution | One complete pulse cycle per detent; count 2 counts as 1 detent | Digital (two-phase quadrature pulses A/B + independent button) | G = power negative, V = power positive, CLK = phase A, DT = phase B, SW = button output |
|  9G servo | 4.8–6V, use 5V | Rotation angle: 0–180 degrees | Control signal resolution: approximately 1 degree; actual positioning accuracy is limited by the servo itself | PWM pulse: 20ms period, HIGH level 0.5–2.5ms | Brown wire = GND, red wire = VCC, orange wire = signal |
|  4-digit seven-segment display | 3.3–5V | Displays 0000–9999 | 4-digit decimal | Two-wire serial (TM1650-type chip, CLK + DIO) | G power negative, V power positive, CLK clock, DIO data |

## How It Works

![Rotary encoder module schematic](../media/KS6049.gif)

![9G servo schematic](../media/67800230.gif)

The program reads the two-phase A/B (GPIO14/13) 2-bit state every 2 milliseconds. When it changes, it uses `(a0 ^ b1) - (b0 ^ a1)` to determine +1/-1 (a skipped transition counts as 0), accumulating 4 steps as one increment (±30°). Turning continuously in the same direction will not cause erratic jumps.

The angle increases or decreases by 30 degrees per increment according to the direction, and is clamped to 0°~180°: if it is already 0 and decreases again, it remains 0; if it is already 180 and increases again, it remains 180, so it does not exceed the servo's travel range.

The angle is then converted according to `duty = 25 + angle * 103 // 180` into the duty cycle for 50 Hz PWM (equivalent to `map(angle, 0, 180, 25, 128)`, that is, a 0.5~2.5 millisecond pulse width) and sent to the servo on GPIO26. At the same time, the angle is sent to the 4-digit seven-segment display, and one line showing the angle value is printed to the serial port.

The encoder robotic arm combines a rotary encoder, a 180° servo, and a 4-digit seven-segment display. In this project, connect encoder phase A to GPIO14 and phase B to GPIO13, the servo signal to GPIO26, and the seven-segment display CLK to GPIO22 and DIO to GPIO21. Turn clockwise by one detent to increase the angle by 30 degrees, or counterclockwise to decrease it by 30 degrees. The angle is limited to 0~180 degrees: subtracting at 0 keeps it at 0, and adding at 180 keeps it at 180. The servo, seven-segment display, and serial monitor all output the current angle.

Turn the knob → the servo moves + the digits on the seven-segment display change; all three work in sync. A/B two-phase quadrature decoding is used, so continuously turning in the same direction will not cause erratic jumps. If the overall direction is reversed, simply swap the two CLK/DT wires.

> The encoder angle value is printed in the Shell below Thonny and can be checked against the seven-segment display.

In the program, read the rotary encoder's A phase (GPIO14) and B phase (GPIO13): add or subtract 30 degrees per step, limit the angle to 0~180 degrees, and synchronously output it to the servo (GPIO26), 4-digit seven-segment display (CLK GPIO22, DIO GPIO21), and serial port.

Import Pin, PWM: control pin levels; output PWM signals.

Configure the A/B phases as pull-up inputs; `servo` drives the servo with 50Hz PWM; `display` is the TM1650 seven-segment display object.
## Wiring Instructions

After disconnecting the power, connect the wires according to the table below. Both the encoder and the seven-segment display have a CLK pin, so match them according to the module names.

| Component | Module pin (printed label) | Development board GPIO | Description |
| --- | --- | --- | --- |
| Rotary encoder  | CLK | GPIO14 | A phase; changes on both rising and falling edges |
| Rotary encoder  | DT | GPIO13 | B phase, offset from A phase by one quarter of a cycle |
| Rotary encoder  | SW | GPIO5 | Button; LOW when pressed |
| Rotary encoder | V | V | Powered by V (5V) (the V pin on DIGITAL) |
| Rotary encoder  | G | GND | Common ground |
| 4-digit seven-segment display  | CLK | GPIO22 (onboard I2C SCL) | Clock line of the display; connect to the onboard I2C header SCL, **not** the encoder's CLK |
| 4-digit seven-segment display  | DIO | GPIO21 (onboard I2C SDA) | Data line of the display; connect to the onboard I2C header SDA |
| 4-digit seven-segment display | V | V | Connect to V (5V) on the onboard I2C header (the V pin of BUS I2C) |
| 4-digit seven-segment display  | G | GND | Connect to GND on the onboard I2C header; common ground |
| 9G servo  | S (orange wire) | GPIO26 | Receives a 50Hz pulse-width signal |
| 9G servo | V (red wire) | V | The servo needs 5V; connect it to the 5V header on the development board (the V pin on DIGITAL) |
| 9G servo  | G (brown wire) | GND | Must share a common ground with the development board, otherwise the servo may jitter erratically |

The servo's V must be connected to 5V, not 3V3; the SW button relies on the module's internal pull-up; all components must share a common ground. Insert the connectors fully before powering on.

![Wiring diagram](../media/p40_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p40_flowchart.png)

**Flow summary**: Every 2 ms the main loop reads the 2-bit A/B state; on each valid quadrature edge it updates step by +1 or -1 (glitches give 0), and every 4 steps adds or subtracts 30 deg with angle clamped to 0..180; the servo, display and Serial refresh whenever angle changes.

## Example Program
This program reads the rotary encoder's A phase (GPIO14) and B phase (GPIO13): it adds or subtracts 30 degrees for each detent, limits the angle to 0~180 degrees, and outputs it simultaneously to the servo (GPIO26), the 4-digit seven-segment display (CLK GPIO22, DIO GPIO21), and the serial port.

> Before running, upload `lib/tm1650.py` to the development board’s root directory. If you don’t know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: encoder_arm
# Function: Turn the encoder to move the servo arm; angle is shown on the 4-digit display
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
from tm1650 import TM1650
import time

PIN_ENC_A, PIN_ENC_B = 14, 13
PIN_SERVO = 26
PIN_CLK, PIN_DIO = 22, 21

enc_a = Pin(PIN_ENC_A, Pin.IN, Pin.PULL_UP)
enc_b = Pin(PIN_ENC_B, Pin.IN, Pin.PULL_UP)
servo = PWM(Pin(PIN_SERVO), freq=50)
display = TM1650(PIN_CLK, PIN_DIO)


def set_angle(angle):
    duty = 25 + angle * 103 // 180          # map(angle, 0, 180, 25, 128)
    servo.duty(duty)


last_ab = (enc_a.value() << 1) | enc_b.value()
step = 0
angle = 0
last_angle = -1
print("Encoder arm ready")
while True:
    ab = (enc_a.value() << 1) | enc_b.value()
    if ab != last_ab:
        a0, b0 = last_ab >> 1, last_ab & 1
        a1, b1 = ab >> 1, ab & 1
        delta = (a0 ^ b1) - (b0 ^ a1)       # +1 / -1 per quadrature edge
        step += delta
        if step >= 4:                       # 4 edges = 1 detent = 30 deg
            angle = min(180, angle + 30)
            step -= 4
        elif step <= -4:
            angle = max(0, angle - 30)
            step += 4
        last_ab = ab
    if angle != last_angle:
        set_angle(angle)
        display.show(angle)
        print(angle)
        last_angle = angle
    time.sleep_ms(2)
```

## Code Explanation





This program reads the rotary encoder's A phase (GPIO14) and B phase (GPIO13): it adds or subtracts 30 degrees for each detent, limits the angle to 0~180 degrees, and outputs it simultaneously to the servo (GPIO26), the 4-digit seven-segment display (CLK GPIO22, DIO GPIO21), and the serial port.

**1. Initialize the encoder, servo, and seven-segment display**

```python
from machine import Pin, PWM
from tm1650 import TM1650
import time

PIN_ENC_A, PIN_ENC_B = 14, 13
PIN_SERVO = 26
PIN_CLK, PIN_DIO = 22, 21

enc_a = Pin(PIN_ENC_A, Pin.IN, Pin.PULL_UP)
enc_b = Pin(PIN_ENC_B, Pin.IN, Pin.PULL_UP)
servo = PWM(Pin(PIN_SERVO), freq=50)
display = TM1650(PIN_CLK, PIN_DIO)
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the TM1650 driver to control the 4-digit seven-segment display.
*   Import the time module for delays and timing.
*   `PIN_ENC_A, PIN_ENC_B = 14, 13` connects to the encoder's A/B phases; `PIN_SERVO = 26` connects to the servo; `PIN_CLK, PIN_DIO = 22, 21` connects to the seven-segment display.
*   A/B phases use pull-up inputs; `servo` uses 50Hz PWM for control; `display` is a TM1650 seven-segment display object.

**2. `set_angle()`: Convert the angle to a servo duty cycle**

```python
def set_angle(angle):
    duty = 25 + angle * 103 // 180          # map(angle, 0, 180, 25, 128)
    servo.duty(duty)


last_ab = (enc_a.value() << 1) | enc_b.value()
step = 0
angle = 0
last_angle = -1
print("Encoder arm ready")
```

*   `set_angle(angle)` maps 0~180 degrees to a duty cycle of 25~128, then passes it to `servo.duty(duty)`.
*   `last_ab` stores the previous states of phases A/B; `step` counts the forward and reverse steps; `angle` is the current angle; `last_angle` is used to refresh only when the angle changes.

**3. Main loop: Turn the servo by one encoder step (±30 degrees) and display the angle**

```python
while True:
    ab = (enc_a.value() << 1) | enc_b.value()
    if ab != last_ab:
        a0, b0 = last_ab >> 1, last_ab & 1
        a1, b1 = ab >> 1, ab & 1
        delta = (a0 ^ b1) - (b0 ^ a1)       # +1 / -1 per quadrature edge
        step += delta
        if step >= 4:                       # 4 edges = 1 detent = 30 deg
            angle = min(180, angle + 30)
            step -= 4
        elif step <= -4:
            angle = max(0, angle - 30)
            step += 4
        last_ab = ab
    if angle != last_angle:
        set_angle(angle)
        display.show(angle)
        print(angle)
        last_angle = angle
    time.sleep_ms(2)
```

*   When the A/B states change, calculate `delta = (a0 ^ b1) - (b0 ^ a1)`: clockwise +1, counterclockwise -1, and 0 for jitter transitions, so continuous turning in the same direction is not miscounted.
*   Count 4 steps as one increment: add or subtract 30 degrees, and clamp the angle to 0–180 degrees. If it is 0 and you subtract again, it remains 0; if it is 180 and you add again, it remains 180.
*   When the angle changes, call `set_angle(angle)` to turn the servo, and `display.show(angle)` to display and print the angle; `time.sleep_ms(2)` scans once every 2 milliseconds.

## Experiment Results
![Experiment Results](../media/p40_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. When powered on, the servo turns to 0 degrees, and the seven-segment display shows `0`.
2. Turn the encoder one step in the + direction. The angle increases by 30 degrees, and the number on the seven-segment display increases through 30, 60, 90, 120, 150, and 180.
3. Turn it one step in the - direction. The angle decreases by 30 degrees, and the number decreases through 150, 120, 90, 60, 30, and 0.
4. After turning to 180 degrees, continue turning in the + direction. The number stays at 180 and does not increase further.
5. Now turn back one step, and the number immediately changes back to 150—because the angle is clamped at 180, turning too far does not accumulate a “debt,” and the reverse direction responds immediately.
6. After turning to 0 degrees, continue turning in the - direction. The number stays at 0 and does not decrease further; turning back immediately changes it to 30.
7. The serial monitor also prints the angle value for easy checking.

Turn the knob → the servo moves + the digits on the seven-segment display change; all three work in sync. A/B two-phase quadrature decoding is used, so continuously turning in the same direction will not cause erratic jumps. If the overall direction is reversed, simply swap the two CLK/DT wires.

> The encoder angle value is printed in the Shell below Thonny and can be checked against the seven-segment display.

![Thonny Serial Output](../media/p40_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The seven-segment display does not light up at all, or all four digits show strange garbled characters.**
Cause: The power is connected backwards, or CLK/DIO are plugged into the wrong positions.
Solution: Use a multimeter or check visually to confirm that G is connected to GND and V is connected to V.

**Problem: The servo does not turn, jitters in place, or the development board restarts as soon as it moves.**
Cause: The red wire is connected to V by mistake.
Solution: First disconnect the power, then confirm that the red wire is connected to 5V/VIN, the brown wire to GND, and the orange wire to GPIO26.

**Problem: The knob does not respond no matter how you turn it, or turning right decreases the value while turning left increases it.**
Cause: The CLK and DT signal wires are swapped.
Solution: First check that CLK→GPIO14 and DT→GPIO13 match the code.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
