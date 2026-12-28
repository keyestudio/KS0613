# Project 26: Line Tracking Sensor

## Overview

For a car to follow a black line, it must first distinguish black from white. The line tracking sensor distinguishes them by the intensity of reflected light: white reflects strongly, while black absorbs more. This project reads A0 and prints the reading every 200 milliseconds, and lights the onboard LED when the software threshold is crossed.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Line tracking sensor](../media/KS6024.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Line tracking sensor ×1 |

**Component description**: The controller board is the controller board (Arduino Uno); this project mainly uses the line tracking sensor. Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

When you get the module, you will see that it is a small, long board, with two little black “eyes” protruding from the bottom, a small blue square (knob) on top, and a row of three male pins on the side, labeled S, V, and G. These two little black eyes are what we commonly call an infrared emitter-receiver pair: one is the **emitter**, which sends out infrared light; the other is the **receiver**, which detects whether any infrared light is reflected back.

![Pinout diagram](../media/KS6024_pinout.png)

The pin functions are easy to remember:

- **S (Signal)**: Digital signal output pin. The HIGH / LOW judgment result from the onboard comparator is sent to the controller board through this pin;
- **V (VCC)**: Positive power terminal, connected to 5V on the controller board;
- **G (GND)**: Power ground, connected to GND on the controller board.

The small blue knob on the module is a potentiometer. It sets the comparator’s reference voltage and determines the point at which the output switches between HIGH / LOW when “on the white surface” versus “over the black line.” Adjust the potentiometer position based on the production batch and measurements at the site. For this project, first use the software threshold value of 500 in the program to distinguish between these two states, then fine-tune the potentiometer if necessary.
### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital (onboard comparator output, only two levels: HIGH / LOW; not a continuous analog voltage) |
| Output logic | Measured for this batch: outputs a HIGH logic level over a black line |
## How it works

The line tracking sensor distinguishes black and white lines by infrared reflection: the infrared emitter shines light downward; white surfaces reflect strongly, while black tape reflects weakly, so the amount of reflected light received by the receiver differs. The comparator onboard the module compares this with the reference voltage set by the potentiometer and outputs only two digital voltage levels, HIGH / LOW, which represent the “comparison result,” not a continuous measurement of reflection intensity.

The module usually has a potentiometer for adjusting sensitivity and outputs a digital signal.

The controller board reads the two states, “on the line” and “off the line,” and adjusts the motor direction left or right accordingly, allowing the car to follow the black line.

It detects differences in reflected light from the ground color, so ambient light needs to be relatively stable; direct strong sunlight may cause incorrect readings.

When adjusting the potentiometer, move it while watching the output indicator light. Aim for the clearest switching between black and white; keep the probe height above the ground stable.

![Schematic](../media/KS6024.gif)

For a car to follow a black line, it must first distinguish black from white. The line tracking sensor distinguishes them by the intensity of reflected light: white reflects strongly, while black absorbs more. This project reads A0 and prints the reading every 200 milliseconds, and lights the onboard LED when the software threshold is crossed.

Next, do this: hold the sensor about 1 cm above a sheet of white paper and move it slowly sideways so it passes over a drawn black line. You should observe:
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Line tracking sensor S | A0 | Digital comparison result (HIGH / LOW), read via A0 |
| Line tracking sensor V | 5V | Positive power terminal, powered by the controller board |
| Line tracking sensor G | GND | Ground; must be connected, otherwise the circuit is incomplete |

![Wiring diagram](../media/p26_wiring.png)

Performing wiring operations with the power off can reduce the risk of hot-plugging, but incorrect wiring may still damage components when power is restored.

## Example sketch

This sketch reads A0 using `analogRead()` every 200 milliseconds and prints the result to the Serial Monitor. It uses `threshold = 500` as a software threshold to distinguish the two levels, HIGH / LOW, and turns on the onboard LED when the reading is above the threshold. The module itself outputs a digital comparison result; the 0–1023 readings here are only how these two voltage levels appear to the ADC and do not represent continuous reflection intensity.

```cpp
/*
 * File name: Line Tracking Sensor
 * Function: Line tracking sensor
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // Line tracking sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 500; // Detection threshold, adjustable

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT);
 pinMode(sensorPin, INPUT);
}

void loop() {
 int sensorValue = analogRead(sensorPin); // Read a value from 0 to 1023

 Serial.print("sensor = ");
 Serial.println(sensorValue);

 digitalWrite(ledPin, sensorValue > threshold);

 delay(200); // Read every 200 ms
}
```

When uploading, select the correct board and port in the Tools menu, click “Upload,” and wait for the “Upload successful” message before opening the Serial Monitor (select a baud rate of 115200 in the lower-right corner).

## Code explanation

This sketch implements the core function of the line tracking sensor. Let’s look at it in sections:

**1. Code analysis**

```cpp
const int sensorPin = A0;
const int ledPin = 13;
```

*   We store the pin numbers in variables instead of writing A0 and 13 throughout the code. The advantage is that if you change pins later, you only need to edit these two lines; the rest of the program does not need to change. `const` indicates that this value does not change during operation, reminding us that “this is fixed wiring.”

**2. Code explanation**

```cpp
Serial.begin(115200);
```

*   This step opens the “communication channel” between the controller board and the computer. 115200 is the speaking speed (baud rate). Note: If the code specifies 115200, you must also select 115200 in the Serial Monitor. If the speeds do not match, you will see a screen full of garbled text—this is one of the most common pitfalls for beginners.

**3. Code explanation**

```cpp
int sensorValue = analogRead(sensorPin);
```

*   This line is the core. `analogRead` measures the voltage on A0 as an integer from 0 to 1023 and stores it in sensorValue. Since the module's S pin outputs the onboard comparator's two states, HIGH / LOW, the reading usually remains stable near either 0 or 1023 (which end corresponds to the black line depends on the actual hardware and potentiometer setting), rather than varying continuously with reflection intensity. If you change `sensorPin` to A1 or A2, you must connect the wire to the corresponding analog pin; the two must match.

**4. Comparison and lighting**

```cpp
digitalWrite(ledPin, sensorValue > threshold);
```

*   This line uses the comparison expression `sensorValue > threshold` to directly determine the level on pin 13: when the result is true (`true`, equivalent to `HIGH`), the onboard LED turns on; when false (`false`, equivalent to `LOW`), it turns off. `threshold = 500` is only a software boundary separating the two readings output by the module’s S pin (near 0 and near 1023, corresponding to LOW / HIGH from the onboard comparator, respectively); it is not a physical threshold for continuous reflectance intensity. If the two levels are reversed on your actual sensor (for example, the black line reads low and the white background reads high), simply change `>` to `<` to reverse the logic—that is also why we print the values first and then set the boundary, rather than memorizing a fixed number. If S is connected to a digital pin, you can also compare directly with `digitalRead()` and `HIGH / LOW`, without needing this 500.

**5. Code explanation**

```cpp
delay(200);
```

*   Delay for 200 milliseconds, that is, read 5 times per second. If this value is too small (for example, 10), the Serial Monitor will scroll so quickly that it is hard to read; if it is too large (for example, 2000), the response will feel sluggish. To make the response more sensitive, change it to 100; to make it easier to see, change it to 500.

## Expected results

After the upload is successful, open the Serial Monitor. You will see the sensor readings continuously scrolling downward; the exact values depend on the actual component, but they should show two levels close to 0 and close to 1023.

Continue with this action: Hold the sensor about 1 cm above the white paper and move it slowly sideways so that it passes over the drawn black line. You should observe:

1. **The reading switches between two levels**: It stays at one level on the white paper and at another level on the black line; when it leaves the black line, it switches back. The switching corresponds to the onboard comparator’s HIGH / LOW result, not a continuous change in reflected light intensity;
2. **The onboard indicator follows the changes**: The moment the reading crosses the software threshold of 500, the indicator on the controller board lights up; it turns off after leaving the black line;
3. If the direction of your two levels is opposite to that in other projects, don’t worry. This means your module has different output logic. Change `>` in the code to `<` to get the same effect.

When the sensor is over the white surface and the black line, the values printed in the Serial Monitor fall on opposite sides of 500, with a clear difference between the two levels, and the indicator light switches state accordingly.

## Troubleshooting and safety tips

**Problem: The value in the Serial Monitor is always 0 or always 1023 and does not change no matter how it is moved**
Cause: Wiring problem.
Solution: Disconnect the power and reconnect the wires.

**Problem: The values keep jumping around, and the indicator light keeps turning on and off**
Cause: The sensor is too far from the paper (at distances greater than about 2 cm, it can barely receive any reflected light).
Solution: Lower the sensor to 1 cm above the paper.

**Problem: The Serial Monitor is full of unreadable garbled characters**
Cause: The baud rate does not match.
Solution: Close the monitor and reopen it.

Safety tips: Disconnect the power before plugging or unplugging to prevent short circuits; do not reverse-connect V/G; connect the wires according to the silkscreen labels.
