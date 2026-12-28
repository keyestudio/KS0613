# Project 08: Capacitive Touch Module

## Overview

No pressing is needed; it responds as soon as you touch it with a finger. The sensing area of the capacitive touch module is a piece of copper foil covered by an insulating layer. In this project, bringing a finger close turns on a small light, while the Serial Monitor prints touch and release messages at the same time.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Capacitive touch module](../media/KS6013.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Capacitive touch module ×1 |

**Component description**: The controller board is the controller board (Arduino Uno); this project mainly uses the capacitive touch module. Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

In the previous few projects, we got to know the Arduino Uno R3 controller board, jumper wires, and USB Type-B cable, and also used a button module. This project introduces just one truly new friend: **the capacitive touch module **.

![Pinout diagram](../media/KS6013_pinout.png)

This module is very small in your hand. On the front is a sensing area that you can touch with your finger, and 3 metal pins extend from the side. - S: Signal, the signal pin. The module tells the controller board whether it has been touched through this pin. - V: The module's power pin; connect it to the controller board's 5V. - G: The ground pin; connect it to the controller board's GND. There is a big difference between this module and a button module: a button requires you to press it with some force for its mechanical contacts to close. (Read the letters, not the positions)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Capacitive touch module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital |
| Sensing method | Capacitive; changes state when a finger or metal approaches |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

It can sense through thin cloth/paper; the thicker the insulating layer, the lower the sensitivity. There is a brief self-calibration process after power-on.

## How it works

The sensing area of capacitive touch is a piece of copper foil (Copper) laid on the PCB, covered on top by an insulating overlay (Overlay), and grounded on the back (Ground).

A small baseline capacitance (C base) naturally exists between the copper foil and the surrounding environment.

The human body can conduct electricity. When a finger approaches or touches the overlay, it is equivalent to a larger capacitor being connected in parallel, increasing the total capacitance.

The detection chip continuously charges and discharges the sensing area and measures the charging time: when the capacitance increases, charging becomes slower. When the chip detects this change, it changes pin S from LOW logic level to HIGH logic level; when the finger moves away, it returns to LOW logic level.

It measures “changes in capacitance,” not pressure, and can sense through plastic or glass without needing an opening.

![Schematic](../media/KS6013.gif)

No pressing is needed; it responds as soon as you touch it with a finger. The sensing area of the capacitive touch module is a piece of copper foil covered by an insulating layer. In this project, bringing a finger close turns on a small light, while the Serial Monitor prints touch and release messages at the same time.

Now gently place the pad of your finger on the module's sensing area (no need to press; just touch it), and you will see:

If you have opened the Serial Monitor and set the baud rate to 115200, touching the sensing area with your finger will print a line `Touched!`, and moving your finger away will print a line `Released`; the program prints only when the state changes, so the screen will not be continuously filled with repeated text.

`digitalRead()` will check the voltage on pin 3: if it is close to 5V, it returns `HIGH`; if it is close to 0V, it returns `LOW`.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Capacitive touch module S | Pin 3 | The touch signal is sent here; the program reads the state here |
| Capacitive touch module V | 5V | Supplies power to the module so it can work |
| Capacitive touch module G | GND | Provides a common ground so both sides share the same 0V reference |

![Wiring diagram](../media/p08_wiring.png)

Wiring tip: Do not connect S to 5V or GND.

## Example sketch

This sketch reads the state of pin 3. When you touch the sensing area with your finger, it lights the onboard LED and prints a prompt to the computer over the USB cable, making it easier to observe.

```cpp
/*
 * File name: Capacitive Touch Sensor
 * Function: Touch sensor controls the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int touchPin = 3; // Touch module S connected to pin 3
const int ledPin = 13; // Onboard LED

int lastState = LOW; // Remember the previous state

void setup() {
 pinMode(touchPin, INPUT); // Pin 3 is used to read the signal
 pinMode(ledPin, OUTPUT); // Pin 13 is used to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 int state = digitalRead(touchPin); // Read the current touch module state

 digitalWrite(ledPin, state == HIGH); // Touched: LED on

 if (state != lastState) { // Print only on state change to avoid flooding
 if (state == HIGH) {
 Serial.println("Touched!");
 } else {
 Serial.println("Released");
 }
 lastState = state;
 }

 delay(20); // A short delay for more stable readings
}
```

## Code explanation

This sketch implements the core functionality of the capacitive touch module. Let’s look at it in sections:

**1. Store the pin number in a variable**

```cpp
const int touchPin = 3;
const int ledPin = 13;
```

*   We did not write “3” and “13” directly throughout the code below; instead, we gave them names. The benefit is that if you want to move the module to pin 5 later, you only need to change this line, and not a single character in the rest of the code needs to change. `const` indicates that this value will not change while the program is running; it is a “constant,” and writing it this way is also safer.

**2. Initialization settings in setup()**

```cpp
pinMode(touchPin, INPUT);
pinMode(ledPin, OUTPUT);
```

*   `pinMode()` tells the controller board what role each pin is going to play. Pin 3 is an **input**, which means it is responsible for “receiving” signals sent from outside; pin 13 is an **output**, which means it is responsible for “sending” voltage to light the LED. If you get these two mixed up, the LED may never light up, or you may read all sorts of nonsense values.

*   The code in `setup()` **runs only once at startup or when reset**, like turning on the lights in a shop and putting up the sign before opening the door.

```cpp
Serial.begin(115200);
```

*   This line opens the “Serial Port,” allowing the controller board to communicate with the computer through the USB cable at a speed of 115200 bits per second. This number is called the baud rate. It must be the same on both ends; otherwise, you will see a string of unreadable garbled characters.

**3. Continuously loop in loop()**

```cpp
int state = digitalRead(touchPin);
```

*   `digitalRead()` will measure the voltage on pin 3: if it is close to 5V, it returns `HIGH`; if it is close to 0V, it returns `LOW`. The result is stored in the variable `state`; its name is straightforward so it is immediately clear when reading the code.

```cpp
digitalWrite(ledPin, state == HIGH);
```

*   `digitalWrite(ledPin, state == HIGH)` means: when `state == HIGH` is true (touched), connect pin 13 to 5V and the onboard LED lights up; when it is false (released), connect it to 0V and the LED turns off. Note that `==` (two equal signs) is used here to “check whether equal,” while a single `=` means “assignment.” If you write it incorrectly, the compiler will report an error; this is one of the most common syntax pitfalls for beginners.

**4. Print only when it changes**

```cpp
if (state != lastState) {
 ...
 lastState = state;
}
```

*   Without this condition, `loop()` will run thousands of times per second, and the Serial Monitor will be filled with the same message, making it impossible to read. With it, a line is printed only at the moment the state changes from “not touched” to “touched” or from “touched” to “released,” which is much easier to read. `!=` means “not equal to.”

**5. That 20-millisecond delay**

```cpp
delay(20);
```

*   At the moment your finger touches it, the logic level may be unstable for a very short time (a bit like a door that still swings after it has just closed). Waiting 20 milliseconds before starting the next cycle makes the readings more reliable. Do not set this interval too long, or the response will become sluggish; any value between 20 and 50 milliseconds is suitable.

**Want to change something and give it a try?**

- Change `ledPin` to a pin other than 13 and connect an external LED module to turn this into “touch to light up an external light.”
- Change `state == HIGH` to `state == LOW`, and the light's behavior will be reversed (however, the touch module normally outputs a LOW logic level, so this change will keep the light on all the time; this can serve as a counterexample for understanding logic levels).
- Replace the text in `Serial.println("Touched!")` with Chinese or your own words, and the serial output will display what you wrote.

## Expected results

![Experimental result](../media/p08_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the sketch, first check the controller board: the onboard LED should be **off** because your hand is not touching the module.

Now gently place the pad of your finger on the module's sensing area (no need to press; just touch it), and you will see:

1. The onboard LED **lights up immediately**, almost the instant your finger touches it.
2. Keep your finger touching the sensor, and the LED **stays lit**; it does not blink or turn off.
3. As soon as you lift your finger, the LED **turns off immediately**.

If you have opened the Serial Monitor and set the baud rate to 115200, touching the sensing area with your finger will print a line `Touched!`, and moving your finger away will print a line `Released`; the program prints only when the state changes, so the screen will not be continuously filled with repeated text.

Try one more small experiment: Touch it through this sheet of paper or a thin layer of plastic, and it can usually still be triggered; but when your finger is hovering more than 1 cm above the sensing area, it generally can no longer be triggered. This shows that it detects changes in capacitance, not pressure.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p08_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No matter how you touch it with your finger, the onboard LED does not light up, and there is no output in the Serial Monitor**
Cause: The three wires are plugged into the wrong positions.
Solution: Disconnect the power and reconnect the three wires.

**Problem: The LED stays on (or flickers randomly) before your hand even touches it**
Cause: The module’s sensing area is too close to a metal object.
Solution: Move nearby metal objects away.

**Problem: An error occurs when uploading the sketch, or the Serial Monitor displays only garbled text**
Cause: The USB Type-B cable is not plugged in securely.
Solution: Plug in the USB Type-B cable securely.

Safety tips: Disconnect the power before wiring to prevent short circuits; do not reverse V/G, and do not connect S to 5V/GND.
