# Project 29: 9G Servo

## Overview

A 9G servo has position feedback inside: its DC motor, reduction gears, position potentiometer, and control circuit operate together in a closed loop. The example sketch for this project swings back and forth from 0 to 180°; the actual usable range depends on the shipment batch (see the calibration tip under “Getting to know the component” below). On first use, test it without a load and conservatively, using a small angle. The sketch adds 1 degree every 15 milliseconds, making the servo appear to swing at a constant speed.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![9G servo](../media/67800230.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | 9G servo ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses a 9G servo. (Jumper wires: male-to-female)

## Getting to know the component

![9G servo pinout diagram](../media/67800230_pinout.png)

- **Brown wire**: Ground, corresponding to GND
- **Red wire**: Power supply, corresponding to 5V
- **Orange wire**: Signal, responsible for receiving instructions from the controller board about “which angle to turn to”

### Specifications

| Parameter | Value |
| --- | --- |
| Control signal | PWM, 50 Hz; the specifications for this batch state a pulse width of 1000 – 2000 µs |

- **Short no-load demonstration**: When testing the rotation angle without a load, you can use a USB Type-B cable to power the Uno and wire it as shown in this example, with the servo’s red wire connected to the Uno 5V pin. The USB port and onboard regulator both have current limits, so this is suitable only for short, light-load testing.
- **Operation under load or for extended periods**: The servo’s startup/stall current can reach 600–750 mA. Use a separate **4.8–6 V (5 V in this example)** external DC power supply to power the servo. Choose a supply rated for at least 1 A for a single servo; for multiple servos, allow headroom based on the sum of their stall currents. The external supply’s negative terminal must share a common ground with Uno GND, while the signal wire remains connected to D9. Do not connect the external supply’s positive terminal to the Uno 5V or USB power rail (and do not back-feed power into USB), as this may damage the controller board or the computer’s USB port.
- If the display flickers, the controller board resets, or the servo jitters or repeatedly makes a “clack-clack” sound at its travel limit, there is a power supply or travel-range problem. Disconnect the power first and troubleshoot; do not treat this as normal. If it makes noise at the travel limit, stop it immediately and narrow the angle range using the no-load calibration procedure above.
## How it works

The 9G servo consists of a DC motor, a reduction gear train, a position potentiometer, and a control circuit.

The control signal is 50 Hz PWM: the HIGH logic level pulse width determines the target angle. The default mapping of the Arduino `Servo` library `attach()` is approximately 0.5 ms for `write(0)`, 1.5 ms for `write(90)`, and 2.5 ms for `write(180)`; however, the pulse width specified in the documentation for this batch is 1000–2000 µs, corresponding to about 90°, so the two do not match. Therefore, do not assume the commonly cited 180° applies to all SG90 / 9G servos; test without a load as described above to determine a safe range.

The internal potentiometer feeds back the current angle, and the control circuit drives the motor until it reaches the target position and holds it there.

![Schematic](../media/67800230.gif)

When you hold it in your hand, you will see a small, square blue box with a protruding white plastic shaft that can rotate. A small cross-shaped servo arm is usually fitted onto the shaft. A three-core cable comes out of the box, ending in a black 3P female connector (with three small square holes).

The servo converts the pulse width into a target angle, subtracts the actual angle reported by the potentiometer to determine the error, and then drives the motor forward or backward. When the error approaches zero, it stops and holds its position. The reduction gear train lowers the speed and increases the torque, allowing the servo to resist a certain external force. Forcing it to stall can cause a sharp increase in current and damage the gears or motor, so determine the safe angle range by testing without a load first.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Servo brown wire (GND) | GND female header | Must be connected; otherwise the circuit is incomplete and the servo may jitter or not rotate |
| Servo red wire (VCC) | 5V female header | The servo’s power source; connect it to 5V, not to 3.3V or a signal pin |
| Servo orange wire (S signal) | Digital pin 9 | The controller board sends angle commands from here; this corresponds to `servoPin = 9` in the code |

![Wiring diagram](../media/p29_wiring.png)

Wiring notes: Check the servo wire colors against the table above (brown GND, red 5V, orange signal). The signal wire must match the pin specified in the sketch.

## Example sketch

This sketch makes the servo start at 0 degrees, turn 1 degree every 15 milliseconds until it slowly reaches 180 degrees, then slowly turn back from 180 degrees to 0 degrees, and repeat continuously; whenever it reaches a multiple of 30 degrees, it prints the current angle to the Serial Monitor. Note that this example is written for 0–180°: if the SG90 you have is rated for only about 90° of travel according to its documentation, first complete the calibration above with no load, narrow the program's angle limit to the measured safe angle (or calibrated pulse width), and then install the servo arm before running it to avoid damaging the gears by driving against the mechanical limit.

```cpp
/*
 * File name: 9G Servo
 * Function: 9G servo sweeps from 0 to 180 degrees
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Servo.h>

Servo myServo; // Create a servo object named myServo
const int servoPin = 9; // Servo signal line connected to pin 9
int angle = 0; // Record the current angle

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 myServo.attach(servoPin); // Tell the library: the servo is on pin 9
}

void loop() {
 // Sweep slowly from 0 to 180 degrees
 for (angle = 0; angle <= 180; angle += 1) {
 myServo.write(angle);
 if (angle % 30 == 0) {
 Serial.println(angle); // Print every 30 degrees
 }
 delay(15); // Pause 15 ms per degree for a smooth motion
 }

 // Sweep slowly back from 180 to 0 degrees
 for (angle = 180; angle >= 0; angle -= 1) {
 myServo.write(angle);
 if (angle % 30 == 0) {
 Serial.println(angle); // Print every 30 degrees
 }
 delay(15);
 }
}
```

## Code explanation

This sketch makes the servo swing back and forth. Let’s look at it in sections:

**1. Include the library, create the object, and specify the pin (global definitions)**

```cpp
#include <Servo.h>

Servo myServo;
const int servoPin = 9;
int angle = 0;
```

**2. Initialization (setup function)**

```cpp
void setup() {
  Serial.begin(115200);
  myServo.attach(servoPin);
}
```

*   `Serial.begin(115200)` Open the Serial connection and set the baud rate to 115200; the Serial Monitor must also be set to 115200.
*   `myServo.attach(servoPin)`: This is the most important “registration” statement. It tells the Servo library that the servo signal wire is connected to pin 9 and asks it to send pulses to this pin in the background. **It must be written in `setup()` and only once**; putting it in `loop()` to execute repeatedly will make the servo jitter wildly.

**3. Forward and reverse rotation (loop function)**

```cpp
  for (angle = 0; angle <= 180; angle += 1) {
    myServo.write(angle);
    if (angle % 30 == 0) {
      Serial.println(angle);
    }
    delay(15);
  }
  for (angle = 180; angle >= 0; angle -= 1) {
    myServo.write(angle);
    if (angle % 30 == 0) {
      Serial.println(angle);
    }
    delay(15);
  }
```

## Expected results

After the upload succeeds, you should see the following:

1. The servo first makes a slight “clunk” as the output shaft moves to the example's starting position (about 0 degrees; the exact starting position varies slightly with the pulse width used for each production batch).
2. The servo arm then begins to turn **at a steady, smooth speed** toward the other side: if the servo has a 180° range of travel, it takes about 2.7 seconds to complete the movement; if this batch is rated for about 90° of travel, it reaches the mechanical endpoint in about 1.35 seconds. The program will continue sending 180°, causing a “clicking” noise as it drives against the limit; stop it immediately and narrow the angle range as described in the calibration instructions above.
3. Within its safe range of travel, it immediately begins turning back upon reaching the other end, without pausing, and returns to the starting point in about the same amount of time as the outward movement.
4. This process continues in a loop, over and over.

At the same time, open the Serial Monitor (baud rate 115200). A line showing the angle is printed every 30 degrees as the servo arm turns: in the forward direction, `0`, `30`, `60`…`180`; while swinging back, `180`, `150`, `120`…`0`, in sync with the servo arm position.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p29_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The sketch uploaded successfully, but the servo does not move at all and makes no sound**
Cause: Wiring problem—the male-to-male jumper wires may not be fully inserted.
Solution: Disconnect the power and reconnect the wires according to their colors: brown → GND, red → 5V, orange → 9.

**Problem: The servo keeps jittering and buzzing, but the servo arm barely turns**
Cause: Insufficient power or a poor connection.
Solution: Push the three wires firmly into place.

**Problem: The servo turns in one direction, then makes a “clicking” noise as it keeps pushing against the limit**
Cause: The angle commanded by the program exceeds the mechanical range of the servo in this production batch, or the default pulse-width mapping of the `Servo` library does not match the rated pulse width for this batch.
Solution: Disconnect the power immediately and move the servo arm to the center position. With no load, test by increasing or decreasing the angle from the center by 5–10 degrees at a time to find the safe angles at both ends. Narrow the program's angle limit to the measured safe angle (or use `myServo.attach(servoPin, minPulse, maxPulse)` to calibrate the pulse width), and confirm that the servo does not hit the limits before installing the servo arm and running it.

Safety tip: Disconnect the power before wiring; connect the red wire to 5V only. Connecting it to GND will burn out the servo.
