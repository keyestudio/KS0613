# Project 43: Reverse Parking Radar

## Overview

The reverse parking radar measures distance with ultrasound, displays it on a seven-segment display, and uses a motor to indicate how near or far away an object is. This project uses an ultrasonic module (Trig GPIO5, Echo GPIO13) to measure distance, a 4-digit seven-segment display (CLK GPIO22, DIO GPIO21) to show the distance, and a vibration motor (GPIO33) as an alert: print the distance to the serial port and show it on the seven-segment display each cycle; when the distance is between 0~10 cm, vibrate the motor for 0.1 seconds. After each cycle's distance measurement, display update, and any necessary vibration are complete, sleep for 60 milliseconds. The total cycle time also includes the time taken by these operations. The motor does not run at other distances.

## Required Components

First, tidy up your desk and leave only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have already been used repeatedly in the previous dozens of lessons. In this project, they serve as the “base”; the focus is on combining the three modules into a small system that can sound an alert. The list is as follows:

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Type-C USB cable](../media/12600028.jpg) | ![jumper wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Type-C USB cable ×1 | Jumper wires ×11 |
| ![Ultrasonic Sensor ](../media/MD0017.jpg) | ![4-Digit Seven-Segment Display Module ](../media/KS6060.jpg) | ![Vibration Motor Module ](../media/KS6044.jpg) |
| Ultrasonic Sensor ×1 | 4-Digit Seven-Segment Display Module ×1 | Vibration Motor Module ×1 |

**Component Description**: The development board is an ESP32 PLUS development board. This project mainly uses an ultrasonic sensor, a 4-digit seven-segment display module, and a vibration motor module. For long-term operation, it is recommended that you add an external power supply and connect it to the development board.

To give you a clear overview, we’ve gathered the key specifications of the three components in this project here. This is just for reference; the wiring and code sections later will guide you through how to use them step by step:

| Component | Operating voltage | Range / display capability | Accuracy / resolution | Interface type | Pin definitions (refer to the labels on the actual hardware) |
|---|---|---|---|---|---|
|  Ultrasonic sensor | 5V (connect to V) | Approx. 2–400 cm | Typically about ±3 mm; more accurate at close range | Digital pulse: Trig trigger, Echo response | VCC, GND, Trig, Echo |
|  Four-digit display module | 3.3–5V | 4 digits, 8 brightness levels adjustable | Resolution is 1 digit; it cannot display a decimal point | Two-wire serial bus (TM1650 chip) | VCC, GND, CLK, DIO |
| Vibration motor module | 3.3–5V (connect to 5V in the POWER area) | Digital on/off: vibrates at HIGH level and stops at LOW level | Only two states: vibrating / not vibrating | Single-wire digital input | S, V, G (VCC and GND correspond to V and G) |

This project **does not require installing any third-party libraries**, but it uses the TM1650 driver file provided with the course: first upload `lib/tm1650.py` to the development board (the same file as in Project 09), then `from tm1650 import TM1650` in the program can drive the four-digit seven-segment display.

## How It Works

![Ultrasonic sensor principle](../media/MD0017-1.gif)

![Ultrasonic echo diagram](../media/MD0017-2.gif)

Measure the distance once per cycle: first give Trig (GPIO5) a 10-microsecond HIGH pulse, then use `time_pulse_us(echo, 1, 30000)` to measure how many microseconds the Echo (GPIO13) remains HIGH, and convert the result to centimeters (divide the number of microseconds by 58 and round down). If no echo is received (timeout), the function returns 0, meaning “no measurement.”

Each time a measurement is taken, the program prints the distance to the serial port and displays it on the 4-digit seven-segment display. When the distance is between 0 and 10 centimeters (`0 < dist < 10`), make the vibration motor connected to GPIO33 (digital output) vibrate for 0.1 seconds—write HIGH, wait 100 milliseconds, then write LOW. After measuring the distance, displaying it, and vibrating if needed, the program sleeps for 60 milliseconds at the end of the cycle before starting the next one; the total cycle time also includes the time taken to measure, display, and vibrate, so the sampling interval is not fixed at 60 milliseconds.

The serial output and seven-segment display refresh in sync each cycle. The motor runs only at close range and remains stopped at a greater distance.

The distance display is accurate, and the motor vibrates intermittently when the distance is less than 10 centimeters. If the numbers keep jumping around, check the wiring and whether the surface being measured is flat.

> The distance value is printed in the Shell below Thonny and changes in sync with the seven-segment display.

In the program, the ultrasonic sensor (Trig GPIO5, Echo GPIO13) measures the distance, which is displayed on the 4-digit seven-segment display (CLK GPIO22, DIO GPIO21) and printed to the serial port. When the distance is between 0 and 10 cm, the vibration motor (GPIO33) vibrates for 0.1 seconds. After measuring, displaying, and vibrating in each cycle, the program sleeps for 60 milliseconds.
## Wiring Instructions

With the power off, wire the components according to the table. Connect GND first, then power, and finally the signal wires.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Ultrasonic sensor: V | V | The module needs 5V for stable operation. Connect it to the pin marked 5V / VIN on the development board (the V pin in the DIGITAL section) |
| Ultrasonic sensor: G | GND | Must share a common ground with the development board |
| Ultrasonic sensor: Trig | GPIO5 | The development board sends a trigger pulse to the module |
| Ultrasonic sensor: Echo | GPIO13 | The module sends the echo pulse width back to the development board |
| Seven-segment display: V | V | Powered by V (5V) for a sufficiently bright display (V (5V) in the DIGITAL section or V (5V) in the BUS I2C section) |
| Seven-segment display: G | GND | Common ground |
| Seven-segment display: DIO | GPIO21 | Data line |
| Seven-segment display: CLK | GPIO22 | Clock line |
| Vibration motor: S | GPIO33 | Vibrates when output is HIGH; stops when output is LOW |
| Vibration motor: V | POWER area 5V | Connect to POWER area 5V (5V) as shown in the wiring diagram; this matches the module's 5V power supply |
| Vibration motor: G | GND | Common ground |

Connect the ultrasonic sensor’s V to 5V, not 3V3; do not reverse V and G.

![Wiring diagram](../media/p43_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p43_flowchart.png)

**Flow summary**: Each iteration calls read_distance_cm() for one ultrasonic measurement and shows it; a TM1650 ACK error is caught and reported without stopping the loop; only when the distance is between 0 and 10 cm does it pulse the vibration motor high for 100 ms; otherwise it does not vibrate. After the measurement, display and any vibration finish, the loop sleeps 60 ms before the next round, so the total cycle also includes the time of those operations.

## Example Program
This program measures distance with an ultrasonic sensor (Trig GPIO5, Echo GPIO13), displays the distance on a 4-digit seven-segment display (CLK GPIO22, DIO GPIO21), and prints it to the serial port; when the distance is between 0 and 10 cm, the vibration motor (GPIO33) vibrates for 0.1 seconds; after each round of distance measurement, display, and any necessary vibration is complete, the program then sleeps for 60 milliseconds. The total cycle time also includes the time taken by these operations.

> Before running, upload `lib/tm1650.py` to the development board’s root directory. If you don’t know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: parking_sensor
# Function: Ultrasonic distance on the 4-digit display; motor vibrates when closer than 10 cm
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, time_pulse_us
from tm1650 import TM1650
import time

TRIG_PIN, ECHO_PIN = 5, 13
MOTOR_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
motor = Pin(MOTOR_PIN, Pin.OUT, value=0)
display = TM1650(CLK_PIN, DIO_PIN)


def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)     # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000                 # 0.0343cm/us / 2


print("reverse radar start")
while True:
    dist = read_distance_cm()
    print(dist)
    try:
        display.show(dist)
    except OSError:
        print("TM1650 display error")  # keep measuring and alarming

    if 0 < dist < 10:
        motor.value(1)
        time.sleep_ms(100)
        motor.value(0)
    time.sleep_ms(60)
```

## Code Explanation





This program measures distance with an ultrasonic sensor (Trig GPIO5, Echo GPIO13), displays the distance on a 4-digit seven-segment display (CLK GPIO22, DIO GPIO21), and prints it to the serial port; when the distance is between 0 and 10 cm, the vibration motor (GPIO33) vibrates for 0.1 seconds; after each round of distance measurement, display, and any necessary vibration is complete, the program then sleeps for 60 milliseconds. The total cycle time also includes the time taken by these operations.

**1. Initialize the ultrasonic sensor, motor, and seven-segment display**

```python
from machine import Pin, time_pulse_us
from tm1650 import TM1650
import time

TRIG_PIN, ECHO_PIN = 5, 13
MOTOR_PIN = 33
CLK_PIN, DIO_PIN = 22, 21

trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
motor = Pin(MOTOR_PIN, Pin.OUT, value=0)
display = TM1650(CLK_PIN, DIO_PIN)
```

*   Import Pin and time_pulse_us: control the pin level; measure the pulse width.
*   Import the TM1650 driver to control the 4-digit seven-segment display.
*   Import the time module for delays and timing.
*   `TRIG_PIN, ECHO_PIN = 5, 13` connects to the ultrasonic sensor; `MOTOR_PIN = 33` connects to the vibration motor; `CLK_PIN, DIO_PIN = 22, 21` connects to the seven-segment display.
*   `trig` initial value is 0, `echo` reads the echo, `motor` initial value is 0 (no vibration), and `display` is the TM1650 seven-segment display.

**2. `read_distance_cm()`: Trigger distance measurement and convert to centimeters**

```python
def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)     # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000                 # 0.0343cm/us / 2


print("reverse radar start")
```

*   `read_distance_cm()` sends a 10-microsecond trigger pulse, then uses `time_pulse_us(echo, 1, 30000)` to measure the HIGH-level echo duration. It returns 0 on timeout; otherwise, `duration * 17 // 1000` gives the distance in centimeters.

**3. Main loop: Display the distance and vibrate as an alert when it is less than 10 cm**

```python
while True:
    dist = read_distance_cm()
    print(dist)
    try:
        display.show(dist)
    except OSError:
        print("TM1650 display error")  # keep measuring and alarming

    if 0 < dist < 10:
        motor.value(1)
        time.sleep_ms(100)
        motor.value(0)
    time.sleep_ms(60)
```

*   In each iteration, read the distance `dist`, print it, and display it with `display.show(dist)`. If the seven-segment display does not respond (`OSError`), print `TM1650 display error`, then continue measuring distance and issuing alerts without interrupting the main loop. When `0 < dist < 10`, make the motor `motor.value(1)` vibrate for 0.1 seconds, then stop it.
*   `time.sleep_ms(60)`: After distance measurement, display, and any necessary vibration are finished in this iteration, sleep for 60 milliseconds before starting the next iteration. Therefore, the total cycle also includes the time spent on these operations; the sampling interval is not fixed at 60 milliseconds.

## Experiment Results
![Experimental results](../media/p43_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. When there is no obstacle in front of the sensor, the serial port prints a large distance value (or 0), the seven-segment display shows the same distance, and the motor does not rotate.
2. Hold your palm facing the probe and slowly move it closer from a distance. The number on the seven-segment display and the serial port gradually decreases (for example, 60, 20, 9...).
3. When the distance is less than 10 centimeters (and greater than 0), the motor starts vibrating intermittently (each vibration lasts 0.1 seconds and then stops; after distance measurement, display, and vibration are complete in each iteration, the program sleeps for 60 milliseconds, so the actual interval between two vibrations also includes the time spent on these operations).
4. Move your hand away. The number increases, and the motor stops vibrating once the distance returns to 10 cm or more.

The distance display is accurate, and the motor vibrates intermittently when the distance is less than 10 centimeters. If the numbers keep jumping around, check the wiring and whether the surface being measured is flat.

> The distance value is printed in the Shell below Thonny and changes in sync with the seven-segment display.

![Thonny serial output](../media/p43_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The seven-segment display is completely dark, or shows a jumble of segments that are hard to understand**
Cause: The most common cause is that the CLK and DIO wires are reversed.
Solution: Disconnect the power first.

**Problem: The seven-segment display and serial output always show 0, or jump around within a small range (for example, bouncing between 12, 180, and 7)**
Cause: 0 is the value returned by the program when it “does not receive an echo”; erratic readings are usually caused by a poor connection on the Echo wire.
Solution: With the power off, check whether Trig is connected to GPIO5 and Echo to GPIO13, and whether all four wires are firmly inserted.

**Problem: The vibration motor does not turn at all, or vibrates wildly as soon as power is connected (this is also a safety reminder)**
Cause: Does not turn at all—the motor's S pin is not connected to GPIO33, or V/G is not connected properly; vibrates wildly all the time—GPIO33 is being pulled HIGH externally.
Solution: Turn off the power, then check the motor connections: S→GPIO33, V→V, G→GND. **Always unplug the USB cable before making any wiring changes.**

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
