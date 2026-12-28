# Project 13: Joystick Module

## Overview

Two analog values, X and Y, plus a press switch: this project prints them all to the serial port and lights a small LED when pressed. The two potentiometers are perpendicular to each other, and their respective voltage divisions change as you move the stick: the reading is about 512 when centered and approaches 0 or 1023 at the limits. After you let go, the reading may drift slightly around 512; this is mechanical centering error, not a fault.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Joystick module](../media/KS6050.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×5 | USB Type-B cable ×1 | Joystick module ×1 |

**Component description**: The main board is the controller board (Arduino Uno); this project mainly uses the joystick module. Power it using the verified USB Type-B cable power supply arrangement; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

The only new component in this project is the joystick module. We have already become familiar with the controller board, jumper wires, and USB Type-B cable in previous projects, so they will not be described again here.

Pick up the joystick module and you will see a small circuit board underneath, with a stick topped by a cap standing upright, like the small joystick on a game controller. A row of 5 header pins extends from its edge, labeled in order G, V, B, X, Y:

- **G**: Power negative; connect to GND on the controller board.
- **V**: Power positive; connect to 5V on the controller board to power the module.
- **X**: Voltage signal that changes with the joystick's left-right direction.
- **Y**: Voltage signal that changes with the joystick's forward-backward direction.
- **B**: Button signal. Press the joystick vertically downward to activate the small button inside.

![Pinout diagram](../media/KS6050_pinout.png)

The illustration above shows the pin layout of the joystick module. When wiring, count the pins according to this diagram to avoid mistakes. The module has a silkscreen side with a recognizable orientation. Treat the G end as the starting point and count downward in order to avoid plugging it in incorrectly.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signals | 2 analog (X / Y) + 1 digital (press) |
| Joystick type | PS2 dual-axis potentiometer joystick |
| Mounting holes | φ3 mm |
## How it works

A joystick is essentially two perpendicular potentiometers that detect left-right (X) and forward-backward (Y) directions, respectively.

When the stick is pushed, it moves the internal wiper, changing the resistance of the corresponding axis and, in turn, the voltage at the two analog output pins.

The controller board reads the X and Y voltages through two analog input pins to determine which direction the joystick is pushed and how far.

When centered, the voltage on each axis is about half the supply voltage. Pushing it to either end brings the voltage close to 0V or the supply voltage. This example uses a 5V supply, corresponding to a range close to 0V–5V, ADC readings of 0–1023, and a midpoint of about 512. If using a 3.3V supply instead, as allowed by the module specifications, the output range and midpoint will vary with the supply voltage (and ADC reference voltage), so the midpoint and direction thresholds must be recalibrated. This is a change in range, not an electrical prohibition on using that supply.

The module also has a button function: pressing the joystick vertically triggers a third digital signal, which can be used for a “confirm” operation.

![Mechanical structure diagram](../media/KS6050.gif)

The illustration above shows the mechanical structure of the joystick module and the linkage between the stick and the potentiometers for the two directions; it is not an electrical schematic.

If the names of these 5 pins seem a bit confusing, just remember this: **G and V supply power to the module, while B, X, and Y are the signal pins that report information from the module to us**.

The two analog values for X and Y, plus a press switch, are all printed to the Serial Monitor in this project, and the small light turns on when the joystick is pressed.
## Wiring instructions

With the power off, connect each wire according to the module silkscreen and the table below. Check that everything is correct before powering on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| V (positive power supply) | 5V | Supplies power to the module. The module supports DC 3.3–5V; this example uses 5V to match the 0–1023 range and midpoint of about 512 with the Uno's default AVcc reference. If connected to 3.3V according to the specifications for the particular batch, this is electrically acceptable, but the ADC range, midpoint, and direction thresholds must be recalibrated |
| G (negative power supply) | GND | Shares a common ground with the controller board; without this wire, readings will jump around |
| X | A0 | Analog input; reads the horizontal position |
| Y | A1 | Analog input; reads the vertical position |
| B (button) | Digital pin 2 | LOW logic level when released and HIGH logic level when pressed; the code reads it as a regular input |
| USB Type-B cable | Controller board USB Type-B port | Power supply + sketch upload; connect it to the computer |

This example uses 5V to match the 0–1023 range and midpoint of about 512 with the Uno's default AVcc reference; if connected to 3.3V according to the specifications for the particular batch, the ADC range, midpoint, and direction thresholds must be recalibrated.

![Wiring diagram](../media/p13_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

## Example sketch

This sketch continuously reads the joystick’s X and Y positions and prints them to the Serial Monitor along with the “button pressed or not” status. At the same time, pressing the joystick lights the onboard LED, and releasing it turns the LED off. You can copy the code directly into the Arduino IDE, select the board and port, and upload the sketch.

```cpp
/*
 * File name: Joystick
 * Function: Read joystick X/Y position and button state
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int xPin = A0; // X axis connected to A0
const int yPin = A1; // Y axis connected to A1
const int buttonPin = 2; // Button connected to pin 2
const int ledPin = 13; // Onboard LED

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(buttonPin, INPUT); // Normal input: LOW when released, HIGH when pressed
 pinMode(ledPin, OUTPUT);
 Serial.println("Joystick Ready!");
}

void loop() {
 int xValue = analogRead(xPin); // Read the horizontal position: 0-1023
 int yValue = analogRead(yPin); // Read the vertical position: 0-1023
 int buttonState = digitalRead(buttonPin);

 Serial.print("X: ");
 Serial.print(xValue);
 Serial.print(" Y: ");
 Serial.print(yValue);
 Serial.print("  Button: ");
 if (buttonState == HIGH) {
 Serial.println("PRESSED");
 digitalWrite(ledPin, HIGH);
 } else {
 Serial.println("RELEASED");
 digitalWrite(ledPin, LOW);
 }

 delay(200); // Print every 0.2 s to avoid flooding the monitor
}
```

## Code explanation

**1. Pin Constants**

```cpp
const int xPin = A0;
```
Store a pin name such as A0 in a variable so that if the wiring is changed to A2 later, you only need to change this line instead of searching throughout the code.

**2. `setup()`**

```cpp
Serial.begin(115200);
pinMode(buttonPin, INPUT);
```
`Serial.begin()` opens the serial port; 115200 must match the Serial Monitor setting, otherwise garbled text or a blank display will result; `pinMode(buttonPin, INPUT)` sets the button pin to a standard input—this module's button outputs a LOW logic level when released and a HIGH logic level when pressed. No internal pull-up is used; simply read it directly.

**3. Read the X-axis**

```cpp
int xValue = analogRead(xPin);
```
Each time it is called, it measures the voltage on A0 and converts it to an integer from 0 to 1023. Analog pins are inputs by default, so `pinMode` is not needed; to switch to A3, just change `xPin`.

**4. Read the button**

```cpp
int buttonState = digitalRead(buttonPin);
```
Only returns HIGH or LOW. This module is `LOW` when released and `HIGH` when pressed, so use `buttonState == HIGH` to detect a press; if the module's polarity is reversed, change `HIGH` to `LOW`.

**5. Print**

```cpp
Serial.print("X: ");
Serial.print(xValue);
```
`print()` Continue writing on the same line, and `println()` move to a new line after finishing; mixing them can make one output fit on a single line, making it neat and easy to read.

**6. Delay**

```cpp
delay(200);
```
Pause for 200 milliseconds, equivalent to printing 5 times per second, so changes are visible without flooding the screen; changing it to 50 makes it 4 times faster, while changing it to 1000 makes it once per second.

## Expected results

After the sketch uploads successfully, first take a look at the controller board: the power LED should stay on, indicating that the board is powered. Then open the Serial Monitor and set the baud rate in the lower-right corner to 115200. You should first see a “ready” message.

Then, a line of readings is displayed every 0.2 seconds, in a format such as `X: 922  Y: 514  Button: RELEASED`, showing the X and Y directions and the button state, respectively.

Now push the joystick cap all the way to the right with your hand. The number after X will steadily rise to above 1000 (usually close to 1023); push it all the way to the left, and it will steadily drop to close to 0. When you push it forward or backward, the number after Y changes. Release it, and both numbers will return to fluctuating around 500. This is normal mechanical error, not a fault.

Then press the joystick straight down (like pressing L3 on a game controller). You will see two things happen at the same time: `Button: RELEASED` in the Serial Monitor changes to `Button: PRESSED`, and the onboard LED lights up; release it, and the text changes back to “released” and the LED turns off.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p13_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*


## Troubleshooting and safety tips

**Problem: Nothing appears in the Serial Monitor, or it shows only a bunch of unreadable symbols**
Cause: The serial port may not be open, the baud rate may not be set to 115200, or the sketch may not have uploaded successfully.
Solution: Select the correct board type and port, then upload the sketch again.

**Problem: The X and Y digital values never change, or jump around when the joystick is moved**
Cause: The jumper wires are not fully inserted.
Solution: Disconnect the power, then reinsert and firmly push all five wires in fully.

**Problem: Pressing the joystick produces no response, and the Serial Monitor keeps displaying “Released”**
Cause: The button signal wire is not plugged into pin 2.
Solution: Confirm that the B (button) wire is connected to D2.

Safety tip: Connect V to 5V and G to GND. Do not reverse the connections.
