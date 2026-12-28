# Project 03: Traffic Light Module

## Overview

The traffic light module combines red, yellow, and green LEDs. In this project, one cycle is arranged as 2 seconds for the red light, 1 second for the yellow light, and 2 seconds for the green light. The sketch sets only one output HIGH at a time, so only one light is on at a time. The delay determines how long each light stays on, while the order is determined by the sequence in which the code is written. The light sequence, duration, and loop together form the most basic form of timing control.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Traffic light module](../media/KS6008.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Traffic light module ×1 | Jumper wires ×5 | USB Type-B cable ×1 |

Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed.

## Getting to know the component
The traffic light module is new to this project. It has red, yellow, and green LEDs integrated onto a small board, making it easy to create a traffic light effect. The module has five pins: **R (red light control), Y (yellow light control), G (green light control), VCC (power), GND (common ground)**. Note that the silkscreen label for the green light signal pin is **G**, not GND; do not mix them up. We only need to connect each signal pin to the controller board to control each color independently.

![Pinout diagram](../media/KS6008_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Traffic light module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA (all three lights on) |
| Maximum power | 0.5 W |
| Control signals | 3 digital signals (independent red / yellow / green control) |
| Operating temperature | −10 ℃ ~ +50 ℃ |

The three lights are independent and can be turned on individually or in combination; when turning them all on at once, be mindful of the controller board’s remaining current capacity.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The traffic light module houses red, yellow, and green LEDs in one enclosure. They share a common negative terminal, while their positive terminals are connected separately to the R, Y, and G pins.

Whichever output the controller board sets HIGH turns on the corresponding light. Only one light is on at a time, simulating the switching of traffic lights at an intersection.

The difference between this module and an RGB module is their colors and uses: RGB is used for mixing colors, while the traffic light module is used to indicate status.

The three lights operate independently and connect to three digital pins. In the sketch, turn them on in sequence with delays to create the effect of red meaning stop and green meaning go.

![Schematic](../media/KS6008.gif)

The traffic light module combines red, yellow, and green LEDs. In this project, one cycle is arranged as 2 seconds for the red light, 1 second for the yellow light, and 2 seconds for the green light. The sketch sets only one output HIGH at a time, so only one light is on at a time. The delay determines how long each light stays on, while the order is determined by the sequence in which the code is written. The light sequence, duration, and loop together form the most basic form of timing control.

Each LED has a series current-limiting resistor to keep the current within a safe range. The three channels share GND, and the controller board and module must have a common ground reference. If any channel is mistakenly connected to ground, that light will stay on continuously and will not be controlled by the program. Before wiring, check the R, Y, and G silkscreen labels against the pin numbers in the code one by one. When switching, it is safer to turn off the previous light before turning on the next one.
## Wiring instructions
First, disconnect power from the controller board to avoid problems while wiring. The general approach is to connect the module’s power and ground wires, then connect the red, yellow, and green signal wires to three separate digital pins on the controller board so the program can control each color independently.

| Component pin | Arduino Uno R3 pin | Description |
|---------|------------|------|
| GND | GND | Ground connection, shared ground |
| VCC | 5V | Connect to the power supply to power the module |
| R | 11 | Controls the red light on/off |
| Y | 12 | Controls the yellow light on/off |
| G | 13 | Controls the green light on/off (G is the green light signal, not GND) |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p03_wiring.png)

The image shows the physical wiring layout. When wiring, follow the module's silkscreen labels and the wiring table in this document (silkscreen labels: R / Y / G / VCC / GND, where G is the green light signal, not GND).

## Example sketch
This code makes the traffic light module light up repeatedly in the sequence of red for 2 seconds, yellow for 1 second, and green for 2 seconds, and prints the light color to the serial port each time a light turns on.

```cpp
/*
 * File name: Traffic Light
 * Function: Red, yellow and green LEDs work as a traffic light
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int redPin = 11;
const int yellowPin = 12;
const int greenPin = 13;

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(redPin, OUTPUT);
 pinMode(yellowPin, OUTPUT);
 pinMode(greenPin, OUTPUT);
}

void loop() {
 digitalWrite(redPin, HIGH);
 Serial.println("Red ON");
 delay(2000);
 digitalWrite(redPin, LOW);

 digitalWrite(yellowPin, HIGH);
 Serial.println("Yellow ON");
 delay(1000);
 digitalWrite(yellowPin, LOW);

 digitalWrite(greenPin, HIGH);
 Serial.println("Green ON");
 delay(2000);
 digitalWrite(greenPin, LOW);
}
```

## Code explanation

This sketch makes the traffic light cycle through red → yellow → green. Let's look at it in sections:

**1. Pin definition (global definition)**

```cpp
const int redPin = 11;
const int yellowPin = 12;
const int greenPin = 13;
```

*   `redPin`, `yellowPin`, `greenPin`: The red, yellow, and green lights are connected to pins 11, 12, and 13, respectively. Each of the three lights uses one pin; if you change the wiring, only modify these three lines.

**2. Initialization (setup function)**

```cpp
void setup() {
  Serial.begin(115200);
  pinMode(redPin, OUTPUT);
  pinMode(yellowPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
}
```

*   `pinMode(..., OUTPUT)`: Set all three pins to **output mode** so the controller board can supply power to the lights and control whether they are on or off.
*   `Serial.begin(115200)`: Open the serial port and set the baud rate to 115200.

**3. Light Up in Sequence (loop Function)**

```cpp
  digitalWrite(redPin, HIGH);
  Serial.println("Red ON");
  delay(2000);
  digitalWrite(redPin, LOW);
```

*   `digitalWrite(redPin, HIGH)` turns on the red light, while `Serial.println("Red ON")` prints a line of `Red ON` to the serial port; `delay(2000)` keeps it on for 2 seconds, and `digitalWrite(redPin, LOW)` turns off the red light.
*   The yellow light staying on for 1 second and the green light staying on for 2 seconds are written in the same way, with `Yellow ON` and `Green ON` printed to the serial port respectively. Only the number in `delay()` differs—this number determines how long each color stays on; reducing it makes the lights switch faster.

## Expected results

![Experimental result](../media/p03_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the sketch, you will see the red light on the module turn on for 2 seconds, then turn off; next, the yellow light turns on for 1 second, then turns off; finally, the green light turns on for 2 seconds, then turns off. This cycle repeats continuously. If you see the three lights turn on one after another in this order, the experiment is successful.

Also open the Serial Monitor (baud rate 115200). The program repeatedly prints in the order `Red ON` → `Yellow ON` → `Green ON`, synchronized with the three lights turning on and off. The screenshot was taken midway through a cycle, so the final `Green ON` from the previous cycle appears at the top, followed by `Red ON` and `Yellow ON`, before proceeding to `Green ON` in the next cycle.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p03_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips
**Problem: None of the three lights turn on**
Cause: The power wire or ground wire is not connected properly.
Solution: Disconnect the power and check that VCC and GND are firmly connected.

**Problem: Only one color stays on**
Cause: The other two signal wires may be connected to the same pin.
Solution: Check against the wiring table that R/Y/G are connected to 11/12/13.

**Problem: The lights are very dim**
Cause: The module is not receiving enough power, or the jumper wire is making poor contact.
Solution: Replace the jumper wire.

Safety tip: Disconnect power before wiring to avoid short circuits.
