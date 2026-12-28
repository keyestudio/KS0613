# Project 43: Reversing Radar

## Overview

Looking back to judge the distance is neither convenient nor accurate. This project builds a desktop reversing radar: the ultrasonic sensor measures the distance every 300 milliseconds and displays it on the seven-segment display. Within 30 centimeters, the vibration motor starts; the closer the object, the stronger the vibration. Trig outputs a brief HIGH pulse, the module emits 40kHz sound waves and drives Echo HIGH, and Echo goes LOW after the echo returns. The time at the HIGH logic level is the round-trip time; the distance equals this time multiplied by 0.034 and then divided by 2.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×11 | USB Type-B cable ×1 |
| ![Ultrasonic sensor](../media/MD0017.jpg) | ![4-digit seven-segment display module](../media/KS6060.jpg) | ![Vibration motor module](../media/KS6044.jpg) |
| Ultrasonic sensor ×1 | 4-digit seven-segment display module ×1 | Vibration motor module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses an ultrasonic sensor, a 4-digit seven-segment display module, and a vibration motor module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

> Tip: The ultrasonic module measures distance by “emitting sound waves and listening for echoes.” Point its two round “eyes” toward the object being measured, and do not cover them with your fingers.

## How it works

The three steps—measuring distance, displaying it, and giving an alert—correspond to the three modules.

The controller board sends a 10-microsecond HIGH pulse to the Trig pin. The module then emits a burst of 40kHz ultrasonic waves and simultaneously sets the Echo pin HIGH. When the sound waves reflect off an obstacle and are detected by the receiver, the Echo pin goes LOW.

The time for which Echo remains HIGH is the time taken for the sound to make a round trip.

![Ultrasonic sensor principle](../media/MD0017-1.gif)

![Ultrasonic echo illustration](../media/MD0017-2.gif)

The sketch uses `map()` to convert distance to a PWM duty cycle: the closer the distance, the larger the duty cycle, and the faster the motor turns and the stronger it vibrates.

Looking back to judge the distance is neither convenient nor accurate. This project builds a desktop reversing radar: the ultrasonic sensor measures the distance every 300 milliseconds and displays it on the seven-segment display. Within 30 centimeters, the vibration motor starts; the closer the object, the stronger the vibration. Trig outputs a brief HIGH pulse, the module emits 40kHz sound waves and drives Echo HIGH, and Echo goes LOW after the echo returns. The time at the HIGH logic level is the round-trip time; the distance equals this time multiplied by 0.034 and then divided by 2.

The distance is displayed accurately, and the vibration gets stronger as the object gets closer. If the numbers keep jumping around, check the wiring and whether the surface being measured is flat.

`map(cm, 30, 0, 60, 255)` reverse-maps the input range 30→0 to the output range 60→255: the smaller the distance, the larger `strength`, matching the reverse sensor logic of “the closer it is, the stronger it vibrates.”
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board. **Wire with the power off**.

**Ultrasonic sensor wiring** (pin labels VCC / Trig / Echo / GND):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| VCC | 5V | Module power supply; must be 5V |
| Trig | Digital pin 10 | Trigger pin; the controller board commands it to emit waves |
| Echo | Digital pin 9 | Echo pin; the module reports the echo time |
| GND | GND | Ground |

**4-digit display wiring** (pin silkscreen labels VCC / GND / CLK / DIO):

| Component pin | Arduino Uno R3 pin |
| --- | --- |
| VCC | 5V |
| GND | GND |
| CLK | A5 pin (dedicated to hardware I2C) |
| DIO | A4 pin (dedicated to hardware I2C) |

**Vibration motor wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | PWM pin 6 | Use analogWrite to adjust vibration intensity |
| V | 5V | Module power supply |
| G | GND | Ground |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p43_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** Do not swap Trig and Echo; connect the vibration motor signal to PWM pin 6 to adjust its speed using `analogWrite()`; connect the display to A5/A4.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p43_flowchart.png)

**Flow summary**: Each round the main loop first calls readDistance() for one ultrasonic measurement and shows it, then checks whether the distance falls in (0, 30) cm: inside the range it maps vibration strength as 'closer = stronger', otherwise it turns the motor off; finally it delays 300 ms.

## Example sketch

This sketch does the following: it measures the distance with ultrasound every 300 milliseconds and displays it on the display; when the measured distance is greater than 0 and less than 30 centimeters, it starts the vibration motor, with stronger vibration as the object gets closer; when the reading is 0 (no echo) or is 30 centimeters or more, it turns off the motor.

The ultrasonic sensor uses Arduino’s built-in `pulseIn()`, so no additional library is needed; the display uses the core-provided `Wire` and the third-party `TM1650` library. Install `TM1650` first (author: Anatoli Arkhipenko; verified version 1.1.0). For the search name, installation steps, and version verification, see “3.2 Required Libraries.”

```cpp
/*
 * File name: Parking Sensor
 * Function: Parking sensor with display and vibration
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>

#define TRIG_PIN 10
#define ECHO_PIN 9
#define MOTOR_PIN 6

TM1650 display;

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

long readDistance() {
 // Trigger one distance measurement
 digitalWrite(TRIG_PIN, LOW);
 delayMicroseconds(2);
 digitalWrite(TRIG_PIN, HIGH);
 delayMicroseconds(10);
 digitalWrite(TRIG_PIN, LOW);

 // Read the echo duration and convert it to centimeters
 long duration = pulseIn(ECHO_PIN, HIGH, 30000);
 long cm = duration * 0.034 / 2;
 return cm;
}

void setup() {
 Serial.begin(115200);
 pinMode(TRIG_PIN, OUTPUT);
 pinMode(ECHO_PIN, INPUT);
 pinMode(MOTOR_PIN, OUTPUT);

 Wire.begin();
 display.init();
 display.setBrightness(7);
}

void loop() {
 long cm = readDistance();
 Serial.println(cm);
 showNum(cm);

 if (cm > 0 && cm < 30) {
 // Closer means stronger vibration: weak at 30 cm, strongest at 0 cm
 int strength = map(cm, 30, 0, 60, 255);
 analogWrite(MOTOR_PIN, strength);
 } else {
 analogWrite(MOTOR_PIN, 0);
 }
 delay(300);
}
```

## Code explanation

This program implements the core functions of the parking sensor. Let’s examine it in sections:

**1. Ultrasonic distance measurement principle**

```cpp
digitalWrite(TRIG_PIN, HIGH);
delayMicroseconds(10);
digitalWrite(TRIG_PIN, LOW);
long duration = pulseIn(ECHO_PIN, HIGH, 30000);
```

*   Send a 10-microsecond HIGH pulse to Trig, and the module emits a burst of ultrasound. When the sound waves hit an object and reflect back, the Echo pin outputs a HIGH logic level; its duration is the “round-trip time of the sound.” `pulseIn()` measures this time. The third parameter, 30000, is the timeout (microseconds); if it is exceeded, the function returns 0 to prevent the program from waiting indefinitely.

**2. Converting time to distance**

```cpp
long cm = duration * 0.034 / 2;
```

*   Sound travels through air at approximately 340 meters/second, equivalent to 0.034 centimeters/microsecond. Multiplying by the time gives the total distance traveled by the sound waves. Because the sound makes a “round trip,” divide by 2 to get the one-way distance.

**3. Graduated vibration**

```cpp
int strength = map(cm, 30, 0, 60, 255);
```

*   `map(cm, 30, 0, 60, 255)` reverse-maps the input range 30→0 to the output range 60→255: the smaller the distance, the greater `strength`, matching the parking sensor logic of “the closer it is, the stronger the vibration.” However, `map()` does not perform clamping, and the preceding `if (cm > 0 && cm < 30)` only allows integer `cm` values strictly greater than 0 and strictly less than 30. Therefore, neither mapping endpoint, 30 nor 0, is passed to `map()`: the actual valid input range is **1–29 cm**. After calculating with this formula and rounding down to an integer, the PWM control value is approximately **66–248** (29 cm → 66, 1 cm → 248), not 60–255. `cm = 0` (`pulseIn()` timeout, no echo) and `cm >= 30` both go through `else`, executing `analogWrite(MOTOR_PIN, 0)` to turn off the motor. The code comment “30 cm is the weakest, 0 cm is the strongest” describes the intended mapping design, not the actual attainable PWM endpoints. To truly cover 60 and 255, first define the valid measurement boundaries and clamp `cm` before mapping; this time, the original program and wiring remain unchanged.

## Expected results

![Experimental result](../media/p43_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. When there is no obstacle in front of the sensor, the numeric display shows a large value or 0, and the motor does not run. The serial port prints a line of distance values approximately every 0.3 seconds. The screenshot shows 30, 33, 31, 30, 31, 6, 19, 21, 6, 4, 20, 19, 5, 29, 28 in sequence.
2. Face your palm toward the probe and slowly move it closer from a distance. The number on the numeric display gradually decreases (such as 33, 30, 21, 19, 6, 5…).
3. When the distance is within 30 centimeters (strictly greater than 0 and strictly less than 30, such as 21, 19, 6, 5 in the screenshot), the motor starts vibrating; the closer you get, the stronger the vibration. The corresponding PWM control value is approximately 66–248 and never reaches 60 or 255; when the reading is 0 (no echo), the motor does not run.
4. Move your hand away. The number increases, and the vibration weakens until it stops.

The distance is displayed accurately, and the vibration gets stronger as the object gets closer. If the numbers keep jumping around, check the wiring and whether the surface being measured is flat.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p43_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The digital tube keeps displaying 0 or a very large random number**
Cause: Trig and Echo are connected in reverse.
Solution: Make sure Trig→10 and Echo→9.

**Problem: The distance reading fluctuates greatly**
Cause: Ultrasound is easily affected by environmental interference.
Solution: Increase delay(300) in loop to 500; the readings will be more stable.

**Problem: The motor’s vibration strength is not noticeable**
Cause: The motor signal pin is not connected to a PWM pin.
Solution: Connect S to 6 (PWM).

Safety tips: Disconnect the power before wiring; do not cover the probe’s “eyes”; do not leave the motor pressed against the desktop for a long time to prevent overheating.
