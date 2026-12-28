# Project 28: 130 Motor Module

## Overview

Digital output can only make the motor run or stop; PWM is needed to control its speed. The 130 DC motor module amplifies the controller board’s weak signal into a high current. This project cycles through low speed for 2 seconds, medium speed for 2 seconds, full speed for 2 seconds, and stopped for 2 seconds. The difference in speed is easy to hear. The `analogWrite()` value written is a **control value** from 0–255, which approximately corresponds to a duty cycle of 0–100% (for example, 100/255 ≈ 39%, 180/255 ≈ 71%). It is not itself a percentage or a duty-cycle value.

<span style="color:#e53935">⚠️ **Reminder: A DC power supply must be connected to drive the 130 motor. The DC power supply range is 7–12V.**</span>

![Arduino Uno DC power input (7~12V)](../media/UNO_DC_power.png)

> Power supply note: The **7–12V shown above is the input range for the Arduino Uno barrel-jack DC input**. After regulation by the onboard regulator, it supplies power to the controller board; it is not a voltage that can be connected to the 130 motor module’s V terminal. The 130 motor module has a rated operating voltage of **DC 5 V** (see the specifications table below). In this example, it is powered from the Uno’s 5V pin according to the wiring table. Never connect 7–12V to the module’s V terminal. Module G must be connected to Uno GND to establish a common ground. When using only a USB Type-B cable for debugging, the Uno’s 5V comes from the computer’s USB port and is subject to its current limit (about 500 mA for standard USB 2.0, less the current consumed by the onboard circuitry and sensors). When 7–12V is supplied through the barrel jack, 5V is provided by the onboard regulator, which also has a current limit. The motor draws a large current when starting and when stalled. USB or the onboard 5V supply is suitable only for short, lightly loaded demonstrations. If the speed drops noticeably, the controller board resets, or the power supply is unstable, power the motor module separately using its rated DC 5V supply and connect its ground to the Uno’s ground. Do not connect the external power supply’s positive terminal to the Uno’s 5V/USB power rail, and do not connect 7–12V directly to the module’s V terminal.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![130 motor module](../media/KS6038.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×4 | USB Type-B cable ×1 | 130 motor module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the 130 motor module. (Male-to-female jumper wires)

## Getting to know the component

The new component in this project is the **130 motor module (130 DC Motor)**.

![Pinout diagram](../media/KS6038_pinout.png)

There are four pin headers on the module, with the labels **IN+、IN-、V、G** printed beside them. When wiring, match the connections to these four labels; do not rely only on the order of the pin headers. IN+ and IN- are the two control inputs for the H-bridge driver: in this project, IN+ connects to PWM pin 10 to control speed, and IN- connects to digital pin 9 to determine direction. V is the power terminal and connects to 5V on the controller board. G is the ground terminal and connects to GND on the controller board.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Digital / PWM (IN+ controls speed, IN- sets direction; forward and reverse rotation) |
| Driver chip | HR1124S single-channel H-bridge |
| Driver characteristics | Low on-resistance, low standby and quiescent current |

The H-bridge is built in. The two inputs, IN+ and IN-, determine the direction and speed. The motor is a 5 V device; at 3.3 V, its speed and airflow decrease significantly. Its stall current is far greater than 200 mA; do not stall it for a long time.
## How it works

The 130 motor is a small DC motor. It spins when powered, reverses when the power supply’s two poles are reversed, and spins faster as the voltage increases.

The module amplifies the controller board’s low-power signal through its driver circuit to provide the high current needed to drive the motor.

The controller board uses the digital logic level on IN- to determine the direction and the PWM duty cycle on the IN+ pin to adjust the speed.
The logic-level combination on IN+ and IN- determines the direction: when IN- is LOW and IN+ outputs PWM, the motor rotates forward; when IN+ is LOW and IN- outputs PWM, the motor rotates in reverse; when both are LOW, the motor stops.

The motor draws a large current when starting and when stalled. It must not be driven directly by the main board pins; use a driver circuit or an external power supply, and connect the grounds to establish a common ground.

![Schematic](../media/KS6038.gif)

Digital output can only make the motor run or stop; PWM is needed to control its speed.

<span style="color:#e53935">⚠️ **Reminder: A DC power supply must be connected to drive the 130 motor. The DC power supply range is 7–12V.**</span>

The code in `setup()` runs only once after power-up or reset. First, `Serial.begin(115200)` opens the serial port at a baud rate of 115200.

The driver module is essentially an H-bridge: when the two sets of diagonal switching transistors conduct, the current flows in opposite directions, enabling forward and reverse rotation; PWM on IN+ changes the average voltage through rapid switching to control speed. The motor is an inductive load, and the reverse electromotive force at the instant of switch-off is discharged through the flyback diodes on the board, protecting the switching transistors. The starting and stall currents are high, so use a separate DC power supply and connect its ground to the controller board ground.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| 130 motor module IN+ | Digital pin 10 (marked “~10” on the board) | H-bridge input; connect to a PWM pin to control speed |
| 130 motor module IN- | Digital pin 9 | H-bridge input; determines the direction of rotation; keep LOW logic level for forward rotation in this project |
| 130 motor module V | 5V | Module power positive; in this project, powered by the controller board's 5V |
| 130 motor module G | GND | Common ground; must share ground with the controller board |

![Wiring diagram](../media/p28_wiring.png)

IN- is connected to pin 9 to set the direction; in this example, keep it LOW for forward rotation.

## Example sketch

This sketch runs the 130 motor module in a repeating sequence of “low speed for 2 seconds → medium speed for 2 seconds → full speed for 2 seconds → stop for 2 seconds,” making it easy for us to observe the changes in motor speed. IN- remains LOW throughout, so the motor rotates forward; different PWM duty cycles are output on IN+ to control the speed. Each time the speed setting changes, the current setting is printed to the serial port.

```cpp
/*
 * File name: 130 Motor
 * Function: 130 motor speed control by PWM
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int inPlusPin = 10;
const int inMinusPin = 9;

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(inPlusPin, OUTPUT);
 pinMode(inMinusPin, OUTPUT);
 digitalWrite(inMinusPin, LOW); // Forward direction
}

void loop() {
 analogWrite(inPlusPin, 100); // Low speed
 Serial.println("Low speed: 100");
 delay(2000);

 analogWrite(inPlusPin, 180); // Medium speed
 Serial.println("Medium speed: 180");
 delay(2000);

 analogWrite(inPlusPin, 255); // Full speed
 Serial.println("Full speed: 255");
 delay(2000);

 analogWrite(inPlusPin, 0); // Stop
 Serial.println("Stop");
 delay(2000);
}
```

## Code explanation

This sketch implements the core functions of the 130 motor module. Let's look at it in sections:

**1. Pin Constants**

```cpp
const int inPlusPin = 10;
const int inMinusPin = 9;
```

*   These two lines define the H-bridge's two control pins as pins 10 and 9: `inPlusPin` connects to the module's IN+ and outputs PWM to control speed; `inMinusPin` connects to the module's IN- and determines the direction of rotation. To change the pin connections later, you only need to change these two lines; you don't have to search throughout the code below for the pin numbers. `const` means that this value does not change while the program is running, making it suitable for storing a pin number.

**2. Pin modes in setup()**

```cpp
void setup() {
 Serial.begin(115200);
 pinMode(inPlusPin, OUTPUT);
 pinMode(inMinusPin, OUTPUT);
 digitalWrite(inMinusPin, LOW); // Forward direction
}
```

*   The code in `setup()` runs only once after power-up or reset. `Serial.begin(115200)` first opens the serial port at a baud rate of 115200. Both pins must first be set to “output” mode so the controller board can send signals to the module. `digitalWrite(inMinusPin, LOW)` keeps IN- LOW; together with the PWM output on IN+, this makes the motor rotate forward. To reverse the motor, set IN- HIGH, keep IN+ LOW, and output PWM on IN- instead; the wiring does not need to be changed.

**3. Low and medium speed**

```cpp
analogWrite(inPlusPin, 100);
Serial.println("Low speed: 100");
delay(2000);
```

*   `analogWrite()` outputs a PWM signal. Its second parameter is a control value from 0 to 255, corresponding approximately to a 0–100% duty cycle. 100 corresponds to approximately a 39% duty cycle, so the motor receives less average energy and turns slowly. `Serial.println("Low speed: 100")` prints the current speed setting to the serial port; the subsequent medium speed (180 ≈ 71%), full speed (255 ≈ 100%), and stop (0 = 0%) settings print `Medium speed: 180`, `Full speed: 255`, and `Stop`, respectively. `delay(2000)` keeps this state for 2000 milliseconds, or 2 seconds. You can change 100 to 150 to make the low-speed segment noticeably faster; you can also change 2000 to 1000 to make each segment last only 1 second.

**4. Full speed**

```cpp
analogWrite(inPlusPin, 255);
```

*   255 is the maximum control value, corresponding to approximately a 100% duty cycle, which is equivalent to keeping the motor powered continuously, so it runs at full speed. Note: `analogWrite()` can only be used with pins that support PWM. The common PWM pins on the Arduino Uno R3 are 3, 5, 6, 9, 10, and 11, marked with “~” on the board. If you reconnect the IN+ wire to pin 7 but still use `analogWrite()`, the motor may only run at full speed or not run at all; it will not adjust speed properly.

**5. Stop**

```cpp
analogWrite(inPlusPin, 0);
Serial.println("Stop");
```

*   0 corresponds to a 0% duty cycle, meaning it is always off. When IN+ has no output, the H-bridge no longer drives the motor, so the motor stops, and the Serial Monitor simultaneously prints `Stop`. After stopping for 2 seconds, `loop()` runs again from the beginning, and the motor starts the next cycle of low speed, medium speed, full speed, and stop.

## Expected results

![Experimental result](../media/p28_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the sketch uploads successfully, you will see the motor change in a fixed repeating sequence:

1. For the first 2 seconds, the motor rotates at low speed, making a relatively quiet sound and turning slowly.
2. For the next 2 seconds, the motor speeds up noticeably, and the buzzing gets louder.
3. For the following 2 seconds, the motor runs at full speed, making the loudest sound and turning fastest.
4. For the final 2 seconds, the motor stops and the sound disappears.
5. Then the process above repeats automatically.

If you also open the Serial Monitor (baud rate 115200), it will print one line every 2 seconds in the sequence `Low speed: 100` → `Medium speed: 180` → `Full speed: 255` → `Stop`, repeating in sync with the motor.

You can gently bring your finger close to the edge of the module to feel the vibration, but **do not hold the shaft**, and do not put foreign objects into the rotating parts. The motor should rotate, show clear changes in speed, and stop in a 2-second rhythm. If the motor only “twitches” without rotating continuously, first change the low-speed value 100 in the sketch to 150 and try again; some motors need more force to start.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p28_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The motor does not turn at all, and no sound can be heard.**
Cause: IN+, IN-, V, or G is connected incorrectly, or IN- is connected to a HIGH logic level.
Solution: Disconnect the power and check IN+→10, IN-→9, V→5V, and G→GND, and confirm that IN- is set to a LOW logic level in the sketch.

**Problem: The motor runs at full speed continuously and cannot be speed-controlled.**
Cause: IN+ is connected to an ordinary digital pin.
Solution: Connect IN+ to 10 (marked ~).

**Problem: The motor starts and stops repeatedly, or the controller board keeps restarting.**
Cause: Poor power connection, the motor is jammed, or the load is too heavy.
Solution: Disconnect the power and check the USB cable and jumper wires.

Safety tip: Disconnect power before wiring to prevent short circuits; do not reverse V/G, and do not connect IN+ or IN- to 5V.
