# Project 27: Vibration Motor Module

## Overview

Rotating motors are everywhere, but few of them vibrate. In this project, it vibrates for 0.5 seconds and stops for 1 second in a repeating cycle, while printing the status to the Serial Monitor at the same time. The controller board makes it run with a HIGH logic level and stop with a LOW logic level; besides switching it on and off, you can also adjust the speed—and therefore the vibration strength—by changing the PWM duty cycle.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Vibration motor module](../media/KS6044.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Vibration motor module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the vibration motor module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (male-to-female jumper wires)

## Getting to know the component

In the previous projects, we have already gotten to know the controller board, jumper wires, and USB Type-B cable. The new component in this project is the **vibration motor module**.

![Pinout diagram](../media/KS6044_pinout.png)

Three male pins extend from the bottom of the module, usually with the letters S, V, and G printed beside them. - S: Signal, the signal pin. - V: Voltage, the power pin. - G: Ground, the ground pin. Connect it to the controller board’s GND; the current must return here for the circuit to be complete. The pin order may vary slightly between module batches. When wiring, always follow the silkscreen on the module you have, and do not guess based only on the pin positions. The module already has a driver circuit built in, so the controller board does not need to drive the motor directly; simply provide a control signal to the S pin.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Vibration motor module |
| Operating voltage | DC 5 V |
| Operating current | 100 mA |
| Control signal | Digital / PWM |
| Actuator | Eccentric rotor DC motor |

The motor is a 5 V device; with a 3.3 V supply, it can only vibrate weakly. PWM can adjust the vibration strength; for frequent starting and stopping, adding flyback protection is recommended.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The vibration motor contains a DC motor with an eccentric weight.

After power is applied, the motor rotates at high speed. Because the eccentric weight’s center of gravity is not on the shaft, its rotation generates centrifugal force, causing the entire motor to vibrate.

This lesson is configured for active-HIGH operation: when the controller board outputs a HIGH logic level, the motor spins and vibrates; when it outputs a LOW logic level, the motor stops. The signal polarity may be reversed on modules from different batches. If testing shows that the motor stops at a HIGH logic level and spins at a LOW logic level, first calibrate according to the actual polarity and adjust `HIGH` / `LOW` in the sketch accordingly.

Changing the PWM duty cycle can also adjust the speed, thereby changing the vibration intensity.

When using an external power supply to drive it, connect its ground to the controller board's ground.

![Schematic](../media/KS6044.gif)

Rotating motors are everywhere, but few of them vibrate. In this project, it vibrates for 0.5 seconds and stops for 1 second in a repeating cycle, while printing the status to the Serial Monitor at the same time. The controller board makes it run with a HIGH logic level and stop with a LOW logic level; besides switching it on and off, you can also adjust the speed—and therefore the vibration strength—by changing the PWM duty cycle.

Because the eccentric weight’s center of gravity is not on the shaft, the direction of centrifugal force continually changes as it rotates, converting rotation into vibration; the higher the rotational speed, the greater the centrifugal force, which increases with the square of the speed, and the stronger the vibration. The module’s onboard driver transistor and flyback diode absorb the reverse electromotive force generated at the moment power is disconnected, protecting the control pin; when using an external power supply, it must share a common ground with the controller board.
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board; working with the power off is safest. We only need to connect three wires: connect S on the module to pin 9 on the controller board, V on the module to 5V on the controller board, and G on the module to GND on the controller board. The jumper wires are male-to-female: fit the female ends over the male pins on the module, and insert the male ends into the corresponding female headers on the controller board. When inserting them, hold the plastic housing and push gently; do not pull hard on the wires.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Vibration motor module S | Pin 9 | Signal pin, controls vibration on and off |
| Vibration motor module V | 5V | Power pin, supplies power to the module |
| Vibration motor module G | GND | Ground pin, current returns to the controller board |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p27_wiring.png)

The image shows the physical wiring arrangement. When wiring, follow the silkscreen labels on the module and the wiring table in this document. Check the module silkscreen according to the module’s actual orientation (the module in the image is rotated 180°, so the letters appear upside down as G V S; the actual wiring is black wire G→GND, red wire V→5V, and blue wire S→D9, matching the wiring table and sketch).

**Wiring notes:** This lesson uses active-HIGH configuration: when S is connected directly to 5V, the signal remains active and the motor keeps spinning; when connected directly to GND, the signal remains inactive and the motor does not spin. For either incorrect connection, disconnect power first, then reconnect S to pin 9. If the batch has reversed polarity, first calibrate the active polarity and adjust `HIGH`/`LOW` accordingly.

## Example sketch

The sketch below makes the vibration motor cycle through “vibrate for 0.5 seconds, stop for 1 second,” while also reporting over the serial port whether it is currently vibrating or stopped. You can copy it directly into the Arduino IDE and upload it.

```cpp
/*
 * File name: Vibration Motor
 * Function: Vibration motor runs in pulses
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int vibrationPin = 9; // Vibration motor module S pin connected to pin 9

void setup() {
 pinMode(vibrationPin, OUTPUT); // Set pin 9 as output
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 digitalWrite(vibrationPin, HIGH); // Output HIGH, the motor starts vibrating
 Serial.println("Vibration ON");
 delay(500); // Vibrate for 500 ms

 digitalWrite(vibrationPin, LOW); // Output LOW, the motor stops
 Serial.println("Vibration OFF");
 delay(1000); // Stop for 1000 ms
}
```

## Code explanation

This sketch implements the core functionality of the vibration motor module. Let's look at it in sections:

**1. Code analysis**

```cpp
const int vibrationPin = 9;
```

*   This line stores pin 9 in a variable named `vibrationPin`. All subsequent control statements use `vibrationPin` instead of writing the number 9 directly. The advantage is that if you want to switch to pin 10 later, you only need to change this line, rather than searching throughout the code for “9”.

**2. Code explanation**

```cpp
pinMode(vibrationPin, OUTPUT);
```

*   `pinMode()` is used to set the pin's operating direction. `OUTPUT` means output, that is, the controller board sends signals out through this pin. If this line is omitted, the pin may be in input mode, and the signal received by the module may be unstable.

**3. Code explanation**

```cpp
Serial.begin(115200);
```

*   This line starts serial communication and sets the baud rate to 115200. After uploading the sketch, open the Serial Monitor and set its baud rate to 115200 as well to see the messages printed by the sketch. If the Serial Monitor displays only garbled text, the baud rates usually do not match.

**4. Code explanation**

```cpp
digitalWrite(vibrationPin, HIGH);
Serial.println("Vibration ON");
delay(500);
```

*   `digitalWrite(vibrationPin, HIGH)` Set pin 9 to a HIGH logic level. When the module receives the signal, the motor rotates.`Serial.println("Vibration ON")` Print a line of text in the Serial Monitor so we can tell which step the program has reached.`delay(500)` Make the program wait here for 500 milliseconds, or half a second, so the vibration lasts for half a second.

**5. Code explanation**

```cpp
digitalWrite(vibrationPin, LOW);
Serial.println("Vibration OFF");
delay(1000);
```

*   `LOW` is LOW logic level, and the motor stops when the module receives it. `delay(1000)` waits for 1 second, so there is a 1-second pause between each vibration. Change 1000 to 3000, and the stopping time becomes 3 seconds; change 500 to 100, and the vibration becomes a very short “tap.” Feel free to modify these two numbers and observe how the rhythm changes.

## Expected results

After uploading the sketch and connecting the USB Type-B cable, you will see the following: the vibration motor first vibrates with a “bzz” for about 0.5 seconds, then stays quiet for about 1 second, and then vibrates for another 0.5 seconds, repeating this cycle. Gently touch the module casing with your hand and you can clearly feel brief pulses of vibration; when placed flat on a table, it will make a faint buzzing sound, and the module may move slightly on the tabletop. This is normal.

Open the Serial Monitor and select a baud rate of 115200. A status message will be printed each time the motor vibrates or stops:

Each time `Vibration ON` appears, the motor vibrates once; each time `Vibration OFF` appears, the motor stops. If you can see this rhythm and feel the vibration, the experiment is successful.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p27_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*


## Troubleshooting and safety tips

**Problem: The motor does not vibrate at all after uploading the sketch**
Cause: The module’s V is not connected to 5V, or G is not connected to GND.
Solution: Disconnect the power and check S→9, V→5V, and G→GND.

**Problem: The motor vibrates continuously and does not stop**
Cause: According to the active-HIGH setting in this lesson, the S terminal may have been mistakenly connected to 5V, keeping the signal continuously active.
Solution: First disconnect the power and confirm that S is connected to 9, not 5V; if S is connected directly to GND, this is another wiring error and the motor will keep stopped. Likewise, disconnect the power and change the connection to S→9. If the polarity is reversed for your batch, calibrate it before wiring.

**Problem: The vibration is weak or intermittent**
Cause: A jumper wire is not inserted firmly, or the USB power supply is unstable.
Solution: Insert the wires firmly or try another USB port.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not connect a bare motor directly to a pin.
