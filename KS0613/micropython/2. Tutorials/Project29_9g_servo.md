# Project 29: 9G Servo

## Overview

The servo can turn to a specified angle and hold there. In this project, connect the signal wire of the 9G servo (180° model) to GPIO13: the program moves it to 0 degrees and holds for 1 second (prints `Servo: 0 deg`), then moves it to 180 degrees and holds for 1 second (prints `Servo: 180 deg`), and repeats this cycle.

## Required Components

First, clear a space on your desk and line up the items below. You have already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in previous lessons, so we will not go over them again here. There is just one new item in this project: the 9G servo. When you get it, do not power it on right away. First, check the colors of its three wires carefully; this determines whether you connect them correctly later.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Type-C USB Cable](../media/12600028.jpg) | ![9G Servo](../media/67800230.jpg) | ![Jumper Wires](../media/10220007.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | 9G servo ×1 | Jumper wires ×3 |

**Component description**: The main control board is the ESP32 PLUS development board; the 9G servo is the main component used in this project. For extended operation, it is recommended that you add an external power supply and connect it to the main control board. (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

The labels in the picture show the functions of the servo’s three wires: brown is ground, red connects to 5V, and orange is the signal wire. Here is an especially easy mistake to make: of the three colors, **brown and red provide “food,” while orange “follows instructions.”** If the red wire is connected to 3.3V on the development board, the servo may move, but it will be weak and shake a lot because the voltage is insufficient. If you forget to connect the brown wire, the servo will have no complete circuit at all, so it will not have any power.

Here is another thing you must know in advance: **do not force the servo’s output shaft by hand**. It has a complete set of plastic gears inside. If you force it to turn by hand, the gears may slip or even break teeth, ruining the servo. The only way to make it turn to a particular angle is to send a command through the program. If you want to check whether the servo you just got is a 180-degree model, you can gently turn the arm to feel the resistance, but do not force it all the way to the end.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 4.8–6 V |
| Control signal | PWM, pulse width 1000–2000 µs |

Standard 50 Hz PWM signal; the servo is rated for 4.8–6 V. When using only 3.3 V, its torque and speed decrease and it is prone to shaking. The servo has a high startup current, so be sure to power it separately from the main board or add a larger capacitor; otherwise, the main board may reset.
## How It Works

A potentiometer (which you can think of as a sliding resistor that turns along with the output shaft): wherever the shaft turns, it converts “what angle am I at now?” into a voltage value and feeds it back;

![67800230 Schematic](../media/67800230.gif)

The diagram above shows the operating principle inside the servo: the motor, gears, potentiometer, and control board form a closed loop. The angle of the output shaft is continuously “checked,” which is the fundamental reason it can position itself precisely.

The development board cannot directly tell the servo, “Turn to 90 degrees.” It can only send HIGH and LOW levels.

So the two sides agree on a kind of “rhythm” language: send a HIGH pulse every 20 milliseconds (that is, at a frequency of 50 Hz). How long the HIGH pulse lasts determines the angle to which it should turn.

HIGH level lasts 0.5 milliseconds → 0 degrees

HIGH level lasts 2.5 milliseconds → 180 degrees

`servo.duty(value)`: Sets the proportion of one cycle for which the signal is HIGH. The larger the value, the wider the pulse and the greater the angle.

This project maps 0°~180° to a duty cycle of 25~128 according to `duty = 25 + angle * 103 // 180` (corresponding to a pulse width of 0.5~2.5 milliseconds); the program first sets 0° and holds it for 1 second, then prints `Servo: 0 deg`, then sets 180° and holds it for 1 second, then prints `Servo: 180 deg`, and repeats continuously.

The servo can turn to a specified angle and hold there. In this project, connect the signal wire of the 9G servo (180° model) to GPIO13: the program moves it to 0 degrees and holds for 1 second (prints `Servo: 0 deg`), then moves it to 180 degrees and holds for 1 second (prints `Servo: 180 deg`), and repeats this cycle.

In the program, make the 180° 9G servo (GPIO13) alternate between 0 degrees and 180 degrees, staying at each position for 1 second, and print Servo: 0 deg / 180 deg.
## Wiring Instructions

With the power off, connect the wires as shown in the table: orange to GPIO13, red to 5V, and brown to GND.

| 9G servo wire | Development board GPIO / power | Description |
| --- | --- | --- |
| Orange wire (signal S) | GPIO13 | The pulse enters the servo here; this is servoPin in the program |
| Red wire (power positive V) | V | The servo requires 4.8V~6V. The development board’s 5V header pin is suitable; if the voltage is too low, it may be weak or jitter (DIGITAL V pin) |
| Brown wire (ground G) | GND | It must share a ground with the development board; otherwise, the signal has no reference and the servo may turn erratically or not move |

⚠️ Never connect the three wires incorrectly. Reversing the red and brown wires will burn out the servo; be sure to connect the signal wire to GPIO13. Do not hot-plug; unplug Type-C before changing the wiring.

![Wiring diagram](../media/p29_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program makes the 180° 9G servo (GPIO13) alternate between 0 degrees and 180 degrees, staying at each position for 1 second, and print Servo: 0 deg / 180 deg.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: servo_9g
# Function: Servo turns to 0 deg and 180 deg alternately (180-degree servo)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

SERVO_PIN = 13
servo = PWM(Pin(SERVO_PIN), freq=50)

def set_angle(angle):
    # 0~180 deg -> duty 25~128 (0.5~2.5 ms at 50 Hz), same as map(angle,0,180,25,128)
    duty = 25 + angle * 103 // 180
    servo.duty(duty)

print("9G Servo ready!")
while True:
    set_angle(0)
    print("Servo: 0 deg")
    time.sleep(1)
    set_angle(180)
    print("Servo: 180 deg")
    time.sleep(1)
```

## Code Explanation





This program makes the 180° 9G servo (GPIO13) alternate between 0 degrees and 180 degrees, staying at each position for 1 second, and print Servo: 0 deg / 180 deg.

**1. Initialize 50Hz servo PWM**

```python
from machine import Pin, PWM
import time

SERVO_PIN = 13
servo = PWM(Pin(SERVO_PIN), freq=50)
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the time module for delays and timing.
*   `SERVO_PIN = 13`: Connect the servo signal pin to GPIO13; the servo requires 50Hz PWM (20ms period).

**2. `set_angle()`: Convert the angle to a duty cycle**

```python
def set_angle(angle):
    # 0~180 deg -> duty 25~128 (0.5~2.5 ms at 50 Hz), same as map(angle,0,180,25,128)
    duty = 25 + angle * 103 // 180
    servo.duty(duty)

print("9G Servo ready!")
```

*   `set_angle(angle)`: Map 0~180 degrees to a duty cycle of 25~128 (corresponding to a pulse width of 0.5~2.5ms).
*   `duty = 25 + angle * 103 // 180` performs the angle-to-duty-cycle conversion, then uses `servo.duty(duty)` for output.

**3. Main loop: alternate between 0 degrees and 180 degrees**

```python
while True:
    set_angle(0)
    print("Servo: 0 deg")
    time.sleep(1)
    set_angle(180)
    print("Servo: 180 deg")
    time.sleep(1)
```

*   `set_angle(0)` moves to 0 degrees and pauses for 1 second; `set_angle(180)` moves to 180 degrees and pauses for 1 second. Repeat alternately.

## Experiment Results
![Experiment result](../media/p29_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following:

1. **As soon as the power is turned on**, the Shell first prints a line of `9G Servo ready!`. The servo moves to the 0-degree end, with the arm pointing to the starting position, while the serial console prints `Servo: 0 deg`.
2. **After about 1 second**, the arm turns to the other end at 180 degrees, and the serial console prints `Servo: 180 deg`.
3. **After about another 1 second**, the arm turns back to 0 degrees, and the cycle repeats: “turn over—pause for 1 second—turn back—pause for 1 second.”
4. You can tape a small piece of paper to the arm to make its range of motion easier to see. When you gently touch the arm, you will feel it pushing back to hold its position. This is normal; the servo is maintaining its position.

To make it stop at a different angle, change the numbers in the program’s “move to 0 degrees” and “move to 180 degrees” instructions to any values from 0 to 180, then upload the program again.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell output](../media/p29_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*

## Common Problems and Safety Tips

**Problem: The servo does not move at all, or only jitters briefly and then stops responding**
Cause: Power supply or wiring problem.
Solution: With the power off, check the three wires again: brown→GND, red→5V, orange→GPIO13.

**Problem: The servo jitters or moves inaccurately, or the development board restarts while running, or the computer reports that the connection has been disconnected**
Cause: The current is very high when the servo starts or stalls (up to 700mA).
Solution: First try running the servo with no load (without attaching the arm or pressing against anything).

**Problem: The program reports an error mentioning `ImportError: no module named 'machine'` or says PWM cannot be found**
Reason: The firmware flashed to the development board is not MicroPython.
Solution: Check whether Thonny shows a connected MicroPython device in the lower-right corner.

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
