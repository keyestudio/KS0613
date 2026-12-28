# Project 30: Relay Module

## Overview

A relay uses a set of mechanical contacts for isolation: a small current flows on the coil side, while the contacts can switch high voltage and high current. When the coil is energized, it generates a magnetic field that pulls down the armature, switching the contacts from the normally closed terminal to the normally open terminal. When power is cut, the spring pulls it back. This project only practices controlling the coil: it energizes and releases once every 2 seconds and prints the status. Do not connect any load to the output terminals yet.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Relay module](../media/KS6062.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Relay module ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

Pick up this module and you will see a blue square “box,” with a few small components and a small light beside it. That blue box is the relay itself. Inside is a set of mechanical contacts, and when it operates you can hear a “click.” This is the sound of actual metal pieces striking each other, not a sound simulated by a speaker.

- **S (Signal)**: The pin that listens to the controller board. The controller board sends it a HIGH or LOW logic level, and it then decides whether to energize or release.
- **V (VCC, positive power)**: Connect to the controller board’s 5V to power the module’s coil and circuit.
- **G (GND, ground)**: Connect to the controller board’s GND so that current can form a circuit.

The other end of the module usually has a row of screw terminals (labeled NO, COM, NC, etc.). This is where the relay actually “switches” external devices. **We will not connect any external devices in this project**; we will only observe the relay’s own operation. This is safest and easiest to understand.

![Pinout diagram](../media/KS6062_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V (coil) |
| Control signal | Digital (triggered by HIGH/LOW logic level) |
| Contact configuration | 1 set of changeover contacts (COM / NO / NC) |
| Course-rated contact capacity | 10 A (NO) / 5 A (NC), maximum switching voltage 150 VAC / 24 VDC (conservative rating for the entire board; see explanation below) |
## How it works

Inside the relay are an electromagnet and a set of mechanical contacts.

When the coil is energized, it generates a magnetic field that pulls the armature down, switching the contacts from the normally closed terminal (NC) to the normally open terminal (NO). When the coil is de-energized, the spring pulls the contacts back to NC.

It is like a switch that “uses a small current to control a large current”: the controller board only needs to provide a LOW logic level to the coil to connect or disconnect another high-voltage, high-current external circuit, with the two circuits electrically isolated.

When wiring, distinguish between the coil side and the contact side. For the contact side, component selection must be based on the conservative rated values for the entire board in the specifications, and the load category (resistive / inductive) must be distinguished. Do not select components based only on the markings on the relay itself. Operating household appliances presents a risk of electric shock; connecting to mains electricity is prohibited in this lesson. Always disconnect power when working on the output terminals.

![Schematic](../media/KS6062-1.gif)

![Schematic](../media/KS6062-2.gif)

The coil is a 5 V device. A 3.3 V drive may not pull it in reliably or may fail to pull it in, so it requires a 5 V supply.

The coil and contacts are electrically isolated. The 5V low current on the control side only generates the magnetic field; the load side can be connected to a separate power supply, and the two sides do not need a common ground. When interrupting an inductive load, the contacts are prone to arcing and high-voltage spikes, so suppression protection should be added in practice. Relays have a mechanical service life and operating delay, so they are not suitable for high-frequency switching or PWM speed control.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Relay module S | Digital pin 3 | Signal wire; the controller board sends the pull-in/release commands through it |
| Relay module V | 5V | Positive module power; connect to the header socket labeled 5V on the controller board |
| Relay module G | GND | Module ground; connect to the header socket labeled GND on the controller board |

![Wiring diagram](../media/p30_wiring.png)

Wiring note: The module is designed for 5V. Do not connect V to 3.3V.

## Example sketch

This sketch makes the relay pull in once every 2 seconds, then release, repeating continuously. At the same time, it prints the current status in the Serial Monitor so we can check it.

```cpp
/*
 * File name: Relay
 * Function: Relay toggles every 2 seconds
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int relayPin = 3; // Relay signal pin connected to digital pin 3
const int relayOn = HIGH; // Level that activates the relay (if active-low, change to LOW)
const int relayOff = LOW; // Level that releases the relay (if active-low, change to HIGH)

void setup() {
 pinMode(relayPin, OUTPUT); // Set pin 3 as output
 digitalWrite(relayPin, relayOff); // Keep the relay off at power-on
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Relay ready");
}

void loop() {
 digitalWrite(relayPin, relayOn); // Activate
 Serial.println("Relay ON");
 delay(2000); // Keep for 2 seconds

 digitalWrite(relayPin, relayOff); // Release
 Serial.println("Relay OFF");
 delay(2000); // Keep for 2 seconds
}
```

Copy the code into the editor, select the correct board and port, and click Upload. After the upload succeeds, you will immediately hear the module start working with a “click, click” sound.

## Code explanation

This sketch implements the core function of the relay module. Let’s look at it in sections:

**1. Constant definitions**

```cpp
const int relayPin = 3;
const int relayOn = HIGH;
const int relayOff = LOW;
```

*   We put both the “pin number” and the “trigger level” into variables instead of writing the numbers 3 and HIGH directly throughout the sketch. This is practically useful: if you want to move the signal wire to pin 7 later, you only need to change this line; if you find that your module is triggered by a LOW logic level, you only need to swap the values of `relayOn` and `relayOff`, without changing a single character in `loop()`. `const` means “this value is set and will not change,” which prevents it from being accidentally changed in the sketch.

**2. setup()**

```cpp
pinMode(relayPin, OUTPUT);
digitalWrite(relayPin, relayOff);
```

*   `pinMode(..., OUTPUT)` “configures the pin’s operating mode.” A controller board pin is like a two-way door: it can receive external signals (INPUT), or send signals outward (OUTPUT). We need to send commands outward, so it must be set to OUTPUT.

*   The following `digitalWrite(relayPin, relayOff)` is often overlooked by beginners, but it is important: **explicitly tell the relay to “release” as soon as power is applied**. If you don’t write this, the pin may be in an uncertain state before configuration is complete, and you may hear the relay make an unexpected “click.” This is called “determining the initial state” and is a good habit.

**3. Serial initialization**

```cpp
Serial.begin(115200);
Serial.println("Relay ready");
```

*   `Serial.begin(115200)` opens the communication channel between the controller board and the Serial Monitor. 115200 is the communication speed; both sides must match, or the monitor will show garbled text. The following line simply prints a prompt to show that the sketch is running.

**4. loop()**

```cpp
digitalWrite(relayPin, relayOn);
Serial.println("Relay ON");
delay(2000);
```

*   `digitalWrite()` sets pin 3 to a HIGH logic level. After the module receives the command, the coil is energized, the armature is pulled down, a “click” is heard, and the indicator light turns on. A line reading “Relay ON” is printed immediately, so the text in the serial output matches the sound you hear. `delay(2000)` makes the sketch pause here for 2 seconds—note that the pin’s logic level remains unchanged during the pause, so the relay stays pulled in for the full 2 seconds.

**Try changing the settings to understand the effect of the parameters:**

## Expected results

After the upload succeeds, focus your attention on what you hear and see:

1. **Hear the sound**: The relay makes a crisp “click” every 2 seconds, with a very regular rhythm of “click… (pause for 2 seconds)… click…”. About 2 seconds after the first “click,” it clicks again; that sound is the contacts releasing. The two sounds have slightly different tones, which you can distinguish by listening carefully.
2. **See the indicator light**: The small light on the module cycles through “on for 2 seconds, off for 2 seconds.” The 2 seconds when the light is on are exactly the 2 seconds when the relay is energized.
3. **Feel it (optional)**: Rest your finger gently on the blue relay housing. At the instant it energizes, you can feel an extremely slight “tap,” caused by the internal armature moving.
4. **Serial Monitor**: Open the Serial Monitor (select a baud rate of 115200). You will first see a line of `Relay ready`, followed by `Relay ON`, `Relay OFF`, `Relay ON`, `Relay OFF`… appearing line by line, with approximately 2 seconds between each line.

The sound, lights, and Serial Monitor text should all correspond in sync. If you hear a “click” at the same time the light turns on and the Serial Monitor prints `Relay ON`, this means the entire chain from the sketch to the hardware is working.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p30_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: Relay ON/OFF prints normally in the Serial Monitor, but the relay does not respond at all and the indicator light does not turn on**
Cause: Power is not actually reaching the module.
Solution: Unplug the USB cable, check S→3, V→5V, G→GND, and plug the connections in firmly.

**Problem: The relay operates opposite to the program—as the Serial Monitor prints Relay ON, the relay is actually in the released state**
Cause: This module is triggered by a LOW logic level.
Solution: Change relayOn to LOW and relayOff to HIGH, then upload the sketch again.

**Problem: The relay keeps “clicking” erratically, with no regular 2-second pattern at all**
Cause: The signal wire S has a loose or disconnected connection.
Solution: Disconnect the power and reconnect the S wire.

Safety tip: Leave the output screw terminals empty. Never connect mains electricity or other high-voltage power.
