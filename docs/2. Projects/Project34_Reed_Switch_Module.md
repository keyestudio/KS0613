# Project 34: Reed Switch Module

## Overview

The difference between the two is clear: the Hall sensor requires power and can detect at a distance; the reed switch itself is a passive switch that only provides on/off connectivity. This project uses a reed switch module with V/G power and a signal-output circuit, which must be powered according to the module specifications, after which the S pin outputs a digital logic level. This project checks the module status, turns on the light when a magnet is detected, and prints only when the status changes to prevent the same message from flooding the Serial Monitor.

## Required components

All the components required for this project are listed in the table below. They are all included in the learning kit, so nothing else needs to be prepared.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Reed switch module](../media/KS6015.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Reed switch module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the reed switch module. Power it using the verified USB Type-B cable power supply method. No additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

![Pinout diagram](../media/KS6015_pinout.png)

- S: Signal output pin. The module uses this pin to tell the controller board whether it has detected a magnet.- V: Positive power input; connect to the controller board's 5V pin.- G: Negative power input (ground); connect to the controller board's GND pin. The specific onboard components (pull-up/current-limiting/indicator, etc.) depend on the schematic and BOM for the corresponding batch. ⚠️ A reminder: The reed switch is enclosed in glass and is very fragile. When handling the module, hold the edges of the board. Do not squeeze or bend the glass tube, and do not let it fall off the table.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital |
| Trigger condition | Conducts when a magnet is brought close; opens when it is moved away |

The table above lists **module-level** parameters: the operating voltage, operating current (50 mA), and S-pin digital output correspond to the supporting circuitry on the entire board. The reed switch itself is a passive mechanical contact and does not consume operating current on its own; the HIGH/LOW logic level output by the S pin when a magnet is brought close or moved away depends on measurements for the corresponding batch. Mechanical contacts have slight bounce and a limited service life; they are suitable for low-frequency detection such as opening and closing doors and windows.
## How it works

Inside the reed switch is a pair of ferromagnetic reeds sealed in a glass tube, separated under normal conditions.

When a magnet comes close, the reeds become magnetized, opposite magnetic poles form at their ends and attract, making contact and completing the circuit; when the magnet is moved away, the reeds separate due to their elasticity, breaking the circuit.

The module connects the reed switch as a switch and outputs a digital logic level: when the door or window is closed (magnet nearby), it is in one state; when opened (magnet farther away), the state reverses.

The controller board uses this to determine whether a door or window has been opened.

The reed switch itself has a simple structure, operates without a power source, and has a long service life, making it suitable for door/window magnetic alarms; when installing it, align the magnet with the reed switch and set an appropriate distance.

![Schematic](../media/KS6015.gif)

The difference between the two is clear: the Hall sensor requires power and can detect at a distance; the reed switch itself is a passive switch that only provides on/off connectivity. This project uses a reed switch module with V/G power and a signal-output circuit, which must be powered according to the module specifications, after which the S pin outputs a digital logic level. This project checks the module status, turns on the light when a magnet is detected, and prints only when the status changes to prevent the same message from flooding the Serial Monitor.

Magnet strength and angle affect the switching distance. During installation, secure the module first, then fine-tune the magnet position and add a debounce delay.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Reed switch module V | 5V | Supplies power to the module; connect to the female header marked 5V on the controller board |
| Reed switch module G | GND | Power ground; connect to the female header marked GND on the controller board |
| Reed switch module S | Digital pin 2 | Signal output; the controller board reads the magnetic field state through this pin |

![Wiring diagram](../media/p34_wiring.png)

The overall wiring is very simple: power the module (V to 5V, G to GND), then connect its signal pin S to a digital pin on the controller board. Wiring tip: if you smell anything unusual or see smoke after powering on, disconnect the power immediately and check whether V and G are reversed.

## Example sketch

What this sketch does: it continually “asks” the reed switch module whether it senses a magnet and prints the result over the serial port; at the same time, it uses the small onboard LED on the controller board as an indicator—the LED lights when a magnet is detected and turns off when there is no magnet. To avoid flooding the screen, the sketch prints only when the state **changes**.

```cpp
/*
 * File name: Reed Switch
 * Function: Reed switch detects a magnet
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int reedPin = 2; // Reed switch module S pin connected to pin 2
const int ledPin = 13; // Onboard LED

int lastState = -1; // Previous state; -1 means not read yet

void setup() {
 pinMode(reedPin, INPUT); // Set pin 2 as input to read the module signal
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Reed switch ready. Bring a magnet close!");
}

void loop() {
 int state = digitalRead(reedPin); // Read the current level: HIGH or LOW

 if (state != lastState) { // Only handle state changes
 lastState = state;

 if (state == LOW) {
 digitalWrite(ledPin, HIGH);
 Serial.println("Magnet detected -> LED ON");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("No magnet -> LED OFF");
 }
 }
}
```

Copy the code into the programming environment, select the controller board model and port, and click Upload. After uploading is complete, open the Serial Monitor and set the baud rate to **115200**.

## Code explanation

**1. Pin Constants**

```cpp
const int reedPin = 2;
const int ledPin = 13;
```
Write the pin number in one place; to change the wiring, only change it here. `const` indicates a fixed value that will not be changed; when changing `reedPin`, update the wiring accordingly.

**2. `setup()`**

```cpp
pinMode(reedPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```
Pin 2 must be set as an input to read the signal; if omitted, it will read an unreliable value. Pin 13 must be set as an output to drive the onboard LED. The baud rate of 115200 must match the Serial Monitor; otherwise, the text will be garbled.

**3. Startup prompt**

```cpp
Serial.println("Reed switch ready. Bring a magnet close!");
```
Print the startup prompt `Reed switch ready. Bring a magnet close!` from the complete `.ino` sketch to confirm that the sketch has started running, and prompt the user to bring a magnet close to the reed switch module; this sentence is exactly the same as the startup output in “Expected results.”

**4. Read the logic level once**

```cpp
int state = digitalRead(reedPin);
```
Read the current logic level on pin 2. There are only two possibilities: `HIGH` (close to 5V) and `LOW` (close to 0V); store it in `state`.

**5. Process only when the state changes**

```cpp
if (state != lastState) {
```
`loop()` runs tens of thousands of times per second; printing every time would flood the screen. This conditional layer makes it print only once when the magnet is brought close or moved away. `lastState` has an initial value of -1, ensuring that it prints during the first loop.

**6. Make a decision and light the LED**

```cpp
if (state == LOW) {
 digitalWrite(ledPin, HIGH);
 Serial.println("Magnet detected -> LED ON");
}
```
By default, LOW logic level indicates that a magnet has been detected. Most modules pull the signal LOW when the reed switch closes. If your measurements show the opposite, simply swap `LOW` and `HIGH`. This is a batch variation in the module, not a program error.

## Expected results

After the upload succeeds, open the Serial Monitor first (baud rate 115200). You should see the following sequence:

1. When the program has just started, a line `Reed switch ready. Bring a magnet close!` appears on the screen first.
2. Right afterward, a status message appears. It may be `No magnet -> LED OFF` or `Magnet detected -> LED ON`—this depends on the default output of your module, and either is normal. At this point, the onboard LED's state matches the message.
3. Take a small magnet and slowly bring it close to the glass tube of the reed switch module. At a certain distance (usually within 1–2 cm; the exact distance depends on the strength of the magnet), **a new prompt suddenly appears** on the screen, and the onboard LED on the controller board changes state at the same time.
4. Move the magnet away. Another prompt appears on the screen, and the LED changes state again. The screenshot shows the record of `No magnet -> LED OFF` and `Magnet detected -> LED ON` appearing alternately as the magnet is brought close and moved away repeatedly.
5. If you hold the magnet still there, the screen **will not continue refreshing**; it will simply remain on that message. This is normal and means that the “print only when there is a change” logic is working.

A new prompt appears on the screen once when the magnet is brought close and once when it is moved away; the onboard LED turns on and off accordingly; and the screen stops refreshing when the magnet is held still. Even if the text is not exactly the same as above and differs only in the direction of the LED, it means the signal has been read correctly.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p34_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The magnet is very close, but nothing changes in the Serial Monitor, and the screen stays on the same message**
Cause: A jumper wire is making a poor connection.
Solution: Disconnect the power and reinsert all three wires fully.

**Problem: The Serial Monitor is full of unreadable garbled text**
Cause: The baud rate in the lower-right corner of the Serial Monitor is not set to 115200.
Solution: Set the monitor to 115200, then reopen it.

**Problem: An error occurs while uploading the sketch, or a message says the port cannot be found**
Cause: The USB cable is not plugged in securely, or the port has not been recognized.
Solution: Reinsert the USB Type-B cable fully.

Safety tip: Disconnect the power before changing the wiring; do not reverse V/G connections. If it heats up, disconnect the power immediately.
