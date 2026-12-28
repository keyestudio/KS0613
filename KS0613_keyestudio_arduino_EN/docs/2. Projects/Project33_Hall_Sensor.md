# Project 33: Hall Sensor

## Overview

The Hall sensor uses the Hall effect: when a magnet passes vertically across the chip, the charge carriers inside are deflected, creating a voltage difference between the two sides. After amplification, this switches the output logic level. A digital Hall sensor switches only when the magnetic field reaches a certain strength. This project continuously detects the field; when a magnet comes within one or two centimeters, the light turns on and a message is printed. Remove the magnet and the output immediately returns to its original state. Because it is non-contact and has no wear, it is better suited than a mechanical switch for magnetic sensing of doors and windows and for speed detection.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Hall sensor module](../media/KS6016.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Hall sensor module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses a Hall sensor module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

You will also need to provide a small magnet (a magnet from a refrigerator magnet or one taken from a magnetic accessory will work). If you do not have a magnet, the project will not produce the expected results, so be sure to prepare one in advance.

## Getting to know the component

![Pinout diagram](../media/KS6016_pinout.png)

- V: Power pin. To supply power to the module, connect it to 5V on the controller board. - G: Ground pin. The “return path” of the circuit; connect it to GND on the controller board. - S: Signal pin. One point to emphasize: the three pins on the module are labeled V, G, and S on the actual component. Do not interpret them as “positive and negative.” V is the power input, G is ground, and S is the output. The module will not work properly if the pins are connected in the wrong positions.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Hall sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital |
| Trigger condition | A magnet approaches (the magnetic flux density reaches the threshold), causing the output to toggle |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

It only detects the presence or absence of a magnetic field and does not distinguish polarity; to measure rotational speed, place one magnet per revolution and calculate the pulse interval.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The Hall sensor uses the Hall effect: when a magnet (Magnet) approaches the chip, the magnetic field passing vertically through the chip deflects the charge carriers inside, producing a voltage difference on the two sides. The chip amplifies this and then toggles the output logic level.

When the magnet moves away, the magnetic field disappears and the output returns to its previous state.

A digital Hall sensor toggles only when a magnet approaches within a certain distance, outputting a HIGH or LOW logic level. Mounting a magnet on a rotating shaft so that it passes nearby once per revolution allows you to count revolutions or measure rotational speed.

It is non-contact and has no wear, making it suitable as a proximity switch and for counting. Note that the magnet’s N/S pole orientation affects triggering; when wiring, do not reverse S, V, and G.

![Schematic](../media/KS6016-1.gif)

![Schematic](../media/KS6016-2.gif)

The Hall sensor uses the Hall effect: when a magnet passes vertically across the chip, the charge carriers inside are deflected, creating a voltage difference between the two sides. After amplification, this switches the output logic level. A digital Hall sensor switches only when the magnetic field reaches a certain strength. This project continuously detects the field; when a magnet comes within one or two centimeters, the light turns on and a message is printed. Remove the magnet and the output immediately returns to its original state. Because it is non-contact and has no wear, it is better suited than a mechanical switch for magnetic sensing of doors and windows and for speed detection.

Now pick up the magnet and slowly bring it close to the small black component on the front of the module.

If it does not respond the first time, flip the magnet over and bring it close again; some magnets have weaker magnetic force and need to be brought closer.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| V (power) | 5V | Supplies power to the module; must be connected to 5V, not to any other voltage |
| G (ground) | GND | Shares a common ground with the controller board so the circuit can form a return path |
| S (signal) | Digital pin 3 | The sketch reads “whether there is a magnet” from this pin |

![Wiring diagram](../media/p33_wiring.png)

Before wiring, unplug the USB cable to power off the controller board.

## Example sketch

This sketch is intended to work as follows: the controller board continuously checks the state of the Hall sensor module. When it detects a nearby magnet, it lights the onboard LED and prints “Magnet detected” in the Serial Monitor; when the magnet is removed, the LED turns off and it prints “No magnet.”

```cpp
/*
 * File name: Hall Sensor
 * Function: Hall sensor detects a magnetic field
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int hallPin = 3; // Hall module S pin connected to this digital pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(hallPin, INPUT); // The S pin reads the state
 pinMode(ledPin, OUTPUT); // The onboard LED is used as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Hall sensor ready");
}

void loop() {
 int hallState = digitalRead(hallPin); // Read the current level

 if (hallState == LOW) { // Most modules output LOW when a magnetic field is present
 digitalWrite(ledPin, HIGH); // Turn the onboard LED on
 Serial.println("Magnet detected");
 } else {
 digitalWrite(ledPin, LOW); // No magnetic field: LED off
 Serial.println("No magnet");
 }

 delay(200); // Check every 200 ms to avoid flooding the monitor
}
```

Upload method: Connect the controller board to the computer with a USB Type-B cable, select the correct board and port in the programming software, and click Upload. When uploading is complete, open the Serial Monitor and set the baud rate in the lower-right corner to **115200** to see the printed messages.

## Code explanation

This program implements the core functionality of the Hall sensor. Let’s look at it in sections:

**1. Variable declaration**

```cpp
const int hallPin = 3;
const int ledPin = 13;
```

*   We store the pin numbers in clearly named variables instead of writing “3” and “13” throughout the code. The benefit is that if you want to move the module to pin 5 one day, you only need to change this line, and all the code below will work accordingly—you won’t have to search through the entire code for the numbers. `const` indicates that this value will not change later, which is a good practice.

**2. Prepare in setup()**

```cpp
pinMode(hallPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```

*   The code in `setup()` runs only once when power is applied, serving as preparation before startup. `pinMode(hallPin, INPUT)` sets pin 3 to “input,” meaning it listens for activity from the outside world; if you forget this line, the pin defaults to input anyway, but stating it explicitly helps prevent mistakes. `pinMode(ledPin, OUTPUT)` sets pin 13 to “output” to drive the small light. `Serial.begin(115200)` opens the serial communication channel. The 115200 in parentheses is the communication speed, which must match the setting in the Serial Monitor; otherwise, the screen will display a jumble of unreadable characters.

**3. Repeatedly check in loop()**

```cpp
int hallState = digitalRead(hallPin);
```

*   The function of `digitalRead()` is simply to ask, “Is this pin currently at a HIGH or LOW logic level?” and store the answer in the variable `hallState`.

```cpp
if (hallState == LOW) { ... } else { ... }
```

*   Note that there are two equal signs here, `==`, meaning “check whether they are equal”; a single equal sign, `=`, is assignment. Writing one is the most common typo among beginners; it may not cause a compilation error, but the logic will be completely wrong.

**4. Why is LOW detected?**

*   For most switching Hall modules, the S pin is at a HIGH logic level when there is no magnetic field, and is pulled LOW when a magnet is brought close. Therefore, `hallState == LOW` in the code means “magnet detected.” **If the actual behavior you observe is exactly the opposite** (it prints No magnet when a magnet is attached), don’t suspect that you wired it incorrectly; simply swap `LOW` and `HIGH` in the code and swap the two printed messages as well—this is a normal difference between module batches.

**5. Purpose of delay(200)**

*   `delay(200)` makes the program pause for 200 milliseconds, which means it checks about 5 times per second. If you change it to `delay(20)`, the response will be faster, but the text on the Serial Monitor will scroll by very quickly and be hard to read; change it to `delay(1000)`, and it will check only once per second, so you’ll need to hold the magnet nearby for a moment before it can be detected. Try changing the number yourself to feel how it affects the “response speed.”

## Expected results

After the upload succeeds, first check the Serial Monitor: one line, `Hall sensor ready`, will appear on the screen, followed by one line every 200 milliseconds according to the **current magnetic field state**—when no magnet is nearby, it prints `No magnet` and the onboard LED is off; if a magnet is already near the module when it powers on, the first reading will print `Magnet detected` and the LED will be on, rather than always outputting `No magnet` first.

Now pick up the magnet and slowly bring it toward the small black component on the front of the module. When it gets to about one or two centimeters away, you will see: **the onboard indicator light turns on, and the text on the screen changes from `No magnet` to `Magnet detected`**, and as long as you keep the magnet there, this line will continue printing repeatedly. Move the magnet away, and the light turns off immediately, and the text changes back to `No magnet`.

If it does not respond the first time, flip the magnet over and bring it close again; some magnets are weaker and need to be brought closer. When you see the small light turn on and off as your hand moves, the experiment has succeeded completely.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p33_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps printing No magnet, and the sensor does not respond no matter how close the magnet is**
Cause: The three wires are connected to the wrong pins.
Solution: With the power off, check V→5V, G→GND, and S→3.

**Problem: The result is opposite to the project example: when the magnet is brought close, it prints No magnet and the light does not turn on**
Cause: The Hall sensor modules are from different batches.
Solution: Change if (hallState == LOW) to HIGH.

**Problem: The port cannot be found during upload, or the upload fails**
Cause: The USB cable is not plugged in firmly, or it is connected to a computer port that supplies power only and does not transfer data.
Solution: Firmly connect both the USB Type-B end and the USB end.

Safety tip: Disconnect the power before wiring to prevent short circuits; connect V only to 5V; do not connect S to 5V/GND.
