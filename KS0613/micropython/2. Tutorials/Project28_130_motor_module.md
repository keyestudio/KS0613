# Project 28: 130 Motor Module

## Overview

Toy cars and small fans use DC motors controlled by PWM. In this project, connect IN+ on the 130 motor module to GPIO25 (PWM speed control) and IN- to GPIO26 (direction pin, output LOW): the program outputs low-speed PWM 120 for 2 seconds, high-speed PWM 255 for 2 seconds, and then stop PWM 0 for 1 second, in sequence, printing `Low speed (PWM 120)` / `High speed (PWM 255)` / `Stop (PWM 0)`.

## Required Components

Before you start, clear your desk and lay out the items below in a row. We have already used the ESP32 PLUS development board, jumper wires, and Type-C USB cable many times, so we will not introduce them again here. The focus is on the new component in this project—the 130 motor module. It is a “thing that moves,” not a sensor, and both the wiring and how it is used are a little different from the previous lessons.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![130 motor module](../media/KS6038.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×4 | Type-C USB cable ×1 | 130 motor module ×1 |

**Component description**: See the table above. The controller board is an ESP32 PLUS development board. If you plan to run it for a long time, we recommend adding an external power supply and connecting it to the controller board.

> ⚠️ Note: This project is written in MicroPython, and the motor module uses a pure hardware driver, so no library files need to be installed. MicroPython runs Python code directly on the development board; as long as you have `from machine import Pin, PWM`, you can use it. These two statements are built into the firmware.

## Get to Know the Components

![KS6038 pinout diagram](../media/KS6038_pinout.png)

The image above shows the 130 motor module: one end is a small silver cylindrical motor, and the other is a small circuit board with four pins protruding from its edge, labeled `IN+`, `IN-`, `V`, and `G`. - IN+: This is the “throttle wire.” We send a series of rapidly switching electrical signals through this pin; the duty cycle determines how fast the motor spins. - V (VCC, positive power): This is the “fuel tank.” - G (GND, ground): This is the “return path.” It must be connected; otherwise, the motor will not respond at all. This is why we can safely use a GPIO that can output only a few milliamps to control a motor that draws hundreds of milliamps, without burning out the development board.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | 130 motor module |
| Operating voltage | DC 5 V |
| Operating current | 200 mA |
| Control signal | Digital / PWM (forward and reverse rotation) |
| Driver chip | HR1124S single-channel H-bridge |
| Driver characteristics | Low on-resistance, low standby and quiescent current |

The H-bridge is built in, and the two control pins determine the direction; the motor is a 5 V device. When powered at 3.3 V, its speed and airflow decrease noticeably. The stall current is far greater than 200 mA, so do not leave it stalled for a long time.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

Once power is connected, current flows through the rotor coil, turning the coil into an electromagnet with its own N and S poles.

Halfway through a rotation, the commutator reverses the current direction, turning the original N pole into an S pole. It is then pushed forward again—and round and round it goes.

![KS6038 schematic](../media/KS6038.gif)

The image above is a schematic of the module's drive circuit: the development board provides only a small control signal, while the switching transistor on the module board “amplifies” it, sending current from the power supply to the motor in time with the signal.

In this project, ESP32 PWM uses values from 0 to 1023 to represent the duty cycle: 0 means completely off, and 1023 means fully on at 100%.

`PWM(Pin(25), freq=490, duty=0)` — Turn GPIO25 into a PWM output channel, with a frequency of 490Hz and an initial duty cycle of 0 (don't let it spin yet).

Connect the other direction wire, IN-, to GPIO26: use `Pin(26, Pin.OUT)` to set it as an output and write `motor_dir.value(0)` (LOW), so the motor rotates forward.

`motor.duty(value)` — Write a new duty cycle, with a value from 0 to 1023; `set_speed(pwm_8bit)` in the program converts the 8-bit value from 0 to 255 into a duty value using `pwm_8bit * 1023 // 255`.

Toy cars and small fans use DC motors controlled by PWM. In this project, connect IN+ on the 130 motor module to GPIO25 (PWM speed control) and IN- to GPIO26 (direction pin, output LOW): the program outputs low-speed PWM 120 for 2 seconds, high-speed PWM 255 for 2 seconds, and then stop PWM 0 for 1 second, in sequence, printing `Low speed (PWM 120)` / `High speed (PWM 255)` / `Stop (PWM 0)`.

You can gently bring a finger near the edge of the module to feel the vibration, but **do not hold the shaft**, and do not put foreign objects into the rotating parts. The test is successful if the motor spins, its speed changes noticeably between high and low, and it stops at the specified intervals.
## Wiring Instructions

Disconnect the power, then wire it according to the table below: connect IN+ to GPIO25, IN- to GPIO26, V to 5V, and G to GND.

| Module pin | Development board GPIO / power pin | Description |
| --- | --- | --- |
| IN+ (speed control) | GPIO25 | The development board outputs a PWM signal through this pin to control the speed |
| IN- (direction) | GPIO26 | Keep LOW; the motor rotates forward |
| V (power) | V | Supplies power to the motor; connecting to 5V provides more power (the V pin in the DIGITAL area) |
| G (ground) | GND | Must share a common ground with the development board to complete the current path |

Connect V to 5V in the DIGITAL area; don't make do with 3V3. Do not insert the four pins in the wrong positions. After powering on, do not grab the shaft.

![Wiring diagram](../media/p28_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program runs the 130 motor in a loop: low speed (PWM 120) for 2 seconds → high speed (PWM 255) for 2 seconds → stop (PWM 0) for 1 second. The direction pin, GPIO26, stays LOW, and the corresponding status is printed.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: motor_130
# Function: PWM speed control: low speed -> high speed -> stop
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, PWM
import time

MOTOR_IN_PLUS = 25
MOTOR_IN_MINUS = 26
PWM_FREQ = 490

motor = PWM(Pin(MOTOR_IN_PLUS), freq=PWM_FREQ, duty=0)
motor_dir = Pin(MOTOR_IN_MINUS, Pin.OUT)
motor_dir.value(0)  # IN- low = forward


def set_speed(pwm_8bit):                 # 0~255 -> 0~1023 duty
    motor.duty(pwm_8bit * 1023 // 255)


print("130 motor ready!")
while True:
    set_speed(120)
    print("Low speed (PWM 120)")
    time.sleep(2)
    set_speed(255)
    print("High speed (PWM 255)")
    time.sleep(2)
    set_speed(0)
    print("Stop (PWM 0)")
    time.sleep(1)
```

## Code Explanation





This program runs the 130 motor in a loop: low speed (PWM 120) for 2 seconds → high speed (PWM 255) for 2 seconds → stop (PWM 0) for 1 second. The direction pin, GPIO26, stays LOW.

**1. Initialize the motor speed-control and direction pins**

```python
from machine import Pin, PWM
import time

MOTOR_IN_PLUS = 25
MOTOR_IN_MINUS = 26
PWM_FREQ = 490

motor = PWM(Pin(MOTOR_IN_PLUS), freq=PWM_FREQ, duty=0)
motor_dir = Pin(MOTOR_IN_MINUS, Pin.OUT)
motor_dir.value(0)  # IN- low = forward
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the time module for delays and timing.
*   `MOTOR_IN_PLUS = 25` is the speed-control pin, `MOTOR_IN_MINUS = 26` is the direction pin, and `PWM_FREQ = 490` sets the PWM frequency.
*   `motor` uses 490Hz PWM for speed control, with an initial value of 0 (stopped); `motor_dir.value(0)` sets IN- LOW to keep the motor rotating forward.

**2. `set_speed()`: Convert 0~255 to a PWM duty cycle**

```python
def set_speed(pwm_8bit):                 # 0~255 -> 0~1023 duty
    motor.duty(pwm_8bit * 1023 // 255)


print("130 motor ready!")
```

*   `set_speed(pwm_8bit)`: Multiply the speed value from 0 to 255 by `1023 // 255` to convert it into the ESP32 duty cycle.

**3. Main loop: low speed → high speed → stop**

```python
while True:
    set_speed(120)
    print("Low speed (PWM 120)")
    time.sleep(2)
    set_speed(255)
    print("High speed (PWM 255)")
    time.sleep(2)
    set_speed(0)
    print("Stop (PWM 0)")
    time.sleep(1)
```

*   `set_speed(120)` Run at low speed for 2 seconds → `set_speed(255)` run at full speed for 2 seconds → `set_speed(0)` stop for 1 second. Print the status at each step.

## Experiment Results
![Experiment Results](../media/p28_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the program uploads successfully, you will see the motor cycle through changes at a fixed rhythm:

1. **First 2 seconds**: The motor runs at low speed (PWM 120). The sound is relatively quiet and the speed is slow. The serial port prints `Low speed (PWM 120)`.
2. **Next 2 seconds**: The motor runs at full speed (PWM 255). The buzzing gets louder and the speed is at its fastest. The serial port prints `High speed (PWM 255)`.
3. **Last 1 second**: The motor stops, the sound disappears, and the serial port prints `Stop (PWM 0)`.
4. Then the process above repeats automatically.

You can gently bring your finger near the edge of the module to feel the vibration, but **do not pinch the shaft** or insert any foreign objects into the moving parts. The experiment is successful if the motor turns, shows a clear change between low and high speeds, and stops according to the rhythm. If the motor only “twitches” at low speed instead of turning continuously, change the low-speed value 120 in the program to 160 and try again. Some motors need more force to start.

The actual output in the Shell window at the bottom of Thonny is shown below:

![Thonny Shell Output](../media/p28_serial.png)

*Figure: Output in Thonny's Shell window (MicroPython ESP32, USB serial)*


## Common Problems and Safety Tips

**Problem: The program is running and the serial port is printing, but the motor does not move at all**
Cause: The four wires are connected incorrectly—IN+ is connected to GND.
Solution: Turn off the power and check the silkscreen labels again.

**Problem: The motor runs at one speed the whole time, and you cannot see the three stages of “low speed—high speed—stop”**
Cause: The IN+ pin is not connected to GPIO25, or IN- is not kept at a low level.
Solution: Check the wiring table to see whether IN+ is connected to GPIO25 and IN- to GPIO26.

**Problem: As soon as the motor starts, the serial connection drops and the board seems to restart**
Cause: The current is very high when the motor starts.
Solution: First run the motor with **no load**.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
