# Project 11: Rotary Potentiometer Module

## Overview

The rotary potentiometer converts the knob angle into a continuous voltage of 0～5V, which the analog input then quantizes to 0～1023. In this project, the value and percentage are printed while a small light turns on when the value exceeds halfway. A potentiometer is essentially an adjustable resistor: the wiper moves along the resistive element, changing the resistance ratio between the signal pin and the two ends. When connected as a voltage divider, the voltage changes continuously with the angle. The smooth reading, rather than discrete jumps, is precisely the dividing line between analog and digital signals.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Rotary potentiometer module](../media/KS6030.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Rotary potentiometer module ×1 |

**Component notes**: The controller board is the controller board (Arduino Uno); this project mainly uses the rotary potentiometer module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

When you hold it in your hand, you will see a small square board with a notched knob standing upright on it, which you can pinch and turn with your fingers. Three header pins protrude from the edge of the board, with three letters printed beside them:

- **S**: Signal, the signal output terminal. It converts the “position of the knob” into a voltage and tells the controller board.
- **V**: Voltage, the positive power terminal. Connect it to 5V on the controller board.
- **G**: Ground. Connect it to GND on the controller board; this is the path for current to return to the power supply.

![Pinout diagram](../media/KS6030_pinout.png)

**When wiring, always follow the labels printed on the module; do not count the pins by guesswork**, because the pin order may look different on modules from different batches. Reading the labels is the safest approach.

The knob has a limited range of rotation. It can turn nearly a full circle, and you will feel a clear stop when it reaches either end.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog (Arduino Uno R3, 10-bit ADC, readings 0–1023) |
| Potentiometer resistance | 10 kΩ |
## How it works

A rotary potentiometer is an adjustable resistor: as you turn the knob, an internal wiper moves along the resistive element, changing the resistance ratio between the signal pin (Signal) and the two ends, Vcc and GND.

The three pins in the figure correspond to Vcc, Signal, and GND, respectively.

Connect the potentiometer as a voltage divider, and the voltage at the signal pin will vary continuously from 0V to 5V as the knob angle changes.

The controller board's analog input pins (A0–A5, 6 channels in total) read this voltage to determine the knob's position.

It outputs a continuously varying analog signal, making it suitable for applications requiring stepless adjustment, such as brightness, volume, and thresholds.

![Schematic](../media/KS6030.gif)

The output is a divided voltage, and the ADC reading changes linearly with the knob position; readings will be near the limits at the end stops, so it is recommended to leave a dead zone in the program.

Turn the knob, and the number should change accordingly; turn it past halfway, and the small light should turn on.

The Arduino Uno has a 10-bit ADC, which divides 0～5V into 1024 levels, with about 4.9 mV between adjacent levels. When the two ends of the potentiometer are connected to Vcc and GND, the signal pin voltage is approximately linear with the rotation angle; if Vcc and GND are swapped, the reading direction will be reversed. The potentiometer has mechanical end-stop dead zones, so when turned fully to the left or right, readings often stay at 0 or 1023. The program can map the middle range to provide a stable adjustment range. When converting to voltage, use the Uno's 5V reference voltage; first print the minimum and maximum values over the full rotation range, then use these to perform the mapping for greater reliability.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (Signal) | A0 | Analog input pin, specifically used to measure continuous voltages of 0~5V. If connected to a digital pin by mistake, it will not read the correct value. |
| V (Power) | 5V | Supplies power to the module; use the row of female headers labeled 5V on the controller board. |
| G (Ground) | GND | Current return path; it must be connected, or the module will not work. |

![Wiring diagram](../media/p11_wiring.png)

## Example sketch

What this program does: it continuously reads the potentiometer value, prints it through the serial port (converting it to a percentage at the same time), and controls the onboard small light according to whether the value exceeds halfway. The complete code is below. Copy and upload it directly to run.

```cpp
/*
 * File name: Rotary Potentiometer
 * Function: Potentiometer reading controls the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int potPin = A0; // Potentiometer signal connected to A0
const int ledPin = 13; // Onboard LED connected to pin 13

void setup() {
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Potentiometer Ready!");
}

void loop() {
 int value = analogRead(potPin); // Read a value from 0 to 1023
 int percent = map(value, 0, 1023, 0, 100); // Convert to a percentage from 0 to 100

 Serial.print("ADC = ");
 Serial.print(value);
 Serial.print(" Percent = ");
 Serial.print(percent);
 Serial.println("%");

 digitalWrite(ledPin, value > 512);

 delay(200); // Update every 200 ms
}
```

Upload method: Connect the USB Type-B cable, select the correct controller board model and port in the programming software, and click the Upload button. When “Upload successful” appears, open the Serial Monitor (set the baud rate to 115200) to view the results.

## Code explanation

This sketch implements the core functions of the rotary potentiometer module. Let’s look at it section by section:

**Part one: Define two constants**

**1. Code analysis**

```cpp
const int potPin = A0;
const int ledPin = 13;
```

*   Storing the pin numbers in named variables means that if you change the wiring later, you only need to change these two lines. `const` indicates that this value will not change while the program is running. This is good practice—if you accidentally write `potPin = 5;` somewhere else, the compiler will report an error to alert you.

**Part two: setup() runs only once**

**2. Code explanation**

```cpp
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
Serial.println("Potentiometer Ready!");
```

*   `pinMode(ledPin, OUTPUT)` sets pin 13 to “output,” allowing it to actively supply power and light the small LED. If you omit this line, the pin defaults to input mode, and the LED will not light.

*   `Serial.begin(115200)` opens the serial connection. The 115200 in parentheses must match the speed selected in the Serial Monitor on your computer; otherwise, the output will be garbled. The following print statement simply outputs a line of text at startup to let you know the program has started running.

*   Note: A0 used by `analogRead()` does not need `pinMode(A0, INPUT)`; analog input is its default role.

**Part three: Read and convert the value**

**3. Code explanation**

```cpp
int value = analogRead(potPin);
int percent = map(value, 0, 1023, 0, 100);
```

*   Each time `analogRead()` runs, it “measures the voltage once” and returns the result as an integer from 0 to 1023. It is stored using the `int` type because 1023 is within the integer range.

*   `map()` is a proportional conversion tool. It maps “a value in the range 0–1023” proportionally to “the range 0–100.” For example, if value is 512, percent is approximately 50. Note that it uses integer arithmetic and rounds down, so when value is 513–521, percent still displays 50; it displays 51 only when value reaches 522. Therefore, “Percent > 50%” and the “value > 512” condition that lights the LED below are not exactly equivalent. This only performs a mathematical conversion; it does not change the potentiometer’s actual output. If you change 100 to 255, the printed value will be in the range 0–255, which is convenient if you later want to use it with PWM for dimming.

**Part four: Evaluation and lighting the LED**

**4. Code explanation**

```cpp
digitalWrite(ledPin, value > 512);
```

*   `if` means “if ... then ...”. Here, it means: if the ADC value is greater than 512 (approximately halfway through the knob’s rotation), set pin 13 to HIGH logic level, and the small LED lights up; otherwise, set it to LOW logic level, and the LED turns off. Since `percent` is an integer `map()` result, the actual condition is determined by `value > 512`. At this point, Percent is approximately 50% or higher (513–521 still displays 50%); do not treat the two as equivalent.

*   `digitalWrite(pin, HIGH)` and `digitalWrite(pin, LOW)` are the LED-on and LED-off functions used in the previous projects. Change 512 to 200, and the small LED will light after the knob has turned through only a small angle; change it to 900, and the knob will need to turn much farther before it lights. Try changing it yourself and observing what happens. This is the most direct way to understand thresholds.

**Part five: Delay**

**5. Code explanation**

```cpp
delay(200);
```

*   This makes the program pause for 200 milliseconds before starting the next cycle. Without a delay, it would print several thousand lines per second, and the screen would scroll so fast that you could not read anything. A delay of 200 milliseconds means 5 updates per second, which is comfortable to watch and keeps up with the speed of your hand.

## Expected results

After the upload succeeds, open the Serial Monitor and set the baud rate in the lower-right corner to 115200. You should see:

1. The first line is `Potentiometer Ready!`, indicating that the program is running;
2. After that, a line of readings refreshes about every 0.2 seconds, in a format such as `ADC = 382  Percent = 37%`. The first value is the raw ADC value from 0 to 1023, and the second is the converted percentage;

3. Slowly turn the knob with your finger. The ADC value on the screen will continuously increase or decrease, and Percent will change between 0% and 100%. **The value will not jump when the knob is turned partway; instead, it will change smoothly one step at a time.** This is exactly how analog input works.
4. When the ADC value exceeds 512, the onboard LED lights up (at this point, Percent is about 50% or higher; for example, 513–521 still displays 50%). When you turn it back and the value is 512 or below, the LED turns off.

Turn the knob, and the number should change accordingly; turn it past halfway, and the small light should turn on.

Advanced activity: Switch to the “Serial Plotter” next to the Serial Monitor. You will see a curve that follows your hand as you turn the knob. The faster you turn it, the faster the curve rises, making the results very intuitive.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p11_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor displays gibberish, or nothing at all**
Cause: The baud rate does not match.
Solution: Set the monitor to 115200.

**Problem: When you turn the knob, the value stays at 0 or 1023 and does not change**
Cause: The S wire is not connected properly.
Solution: Disconnect the power and check that S→A0, V→5V, and G→GND are connected and fully inserted.

**Problem: The LED stays on or stays off and does not change at all when you turn the knob**
Cause: The condition for pin 13 has not taken effect.
Solution: Check whether the Serial Monitor's ADC value changes as you turn the knob.

Safety tip: Disconnect the power before wiring; do not reverse V/G or short 5V/GND.
