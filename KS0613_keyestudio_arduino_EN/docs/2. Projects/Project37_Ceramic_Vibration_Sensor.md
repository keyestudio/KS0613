# Project 37: Ceramic Vibration Sensor

## Overview

Both use piezoelectric ceramics, but their focus is different: the knock sensor detects individual impacts, while the ceramic vibration sensor is more sensitive to continuous vibration. This project monitors the signal pin, turns on an LED for about 0.2 seconds and increments a count whenever a vibration is detected. When the ceramic plate bends under force, the centers of positive and negative charges separate, producing a voltage across its two ends; the greater the vibration, the higher the output. After amplification by the module, it outputs an analog value, and a threshold can be set to distinguish slight shaking from a violent impact.

## Required components

The components needed for this project are all listed in the table below. They are all included in the learning kit, so no additional components need to be prepared.

| ![Controller board](../media/UNO_R3.jpg) | ![Ceramic vibration sensor](../media/KS0272.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Ceramic vibration sensor ×1 | Jumper wires ×3 | USB Type-B cable ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the ceramic vibration sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

We have already used the controller board, jumper wires and USB cable in several previous projects, so we will not introduce them again here. Instead, let’s meet today’s new component—the **ceramic vibration sensor **.

Hold it in your hand and you will see a small circuit board. The most noticeable part on the board is a round, silvery-white thin disc called a **piezoelectric ceramic plate**. Next to it is a small cross-shaped knob, the **sensitivity adjustment potentiometer**. Gently turn it with a small screwdriver to change “how much vibration counts as one vibration.”

- **S**: Signal, the signal output. When the module detects vibration, this pin outputs a logic level, which the controller board reads to determine whether there is vibration.
- **V**: Voltage, the positive power terminal; connect it to 5V on the controller board.
- **G**: Ground; connect it to GND on the controller board. All three pins must be connected for the circuit to form a complete loop.

![Pinout](../media/KS0272_pinout.png)

The image above shows the pin arrangement of the ceramic vibration sensor. Check the order of the labels S, V and G against the actual sensor in your hand; do not connect the wires by guesswork.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Sensing element | Piezoelectric ceramic plate |
| Output characteristics | Output voltage varies with vibration strength |
## How it works

The ceramic vibration sensor uses the piezoelectric effect of piezoelectric ceramics: when the ceramic plate bends under force or vibrates, the centers of positive and negative charges inside it separate, producing a voltage across its two ends; the greater the vibration, the higher the output voltage.

The module amplifies the weak signal and outputs an analog voltage from the signal pin.

The controller board can read the analog value to determine vibration intensity. After setting a threshold, it can distinguish slight shaking from a severe impact.

It is highly sensitive and responds quickly, making it suitable for earthquake early warning and drop alarms. Install it firmly against the object being monitored, and avoid keeping it in a strong-vibration environment for long periods.

![Principle](../media/KS0272.gif)

> Quick reminder: The pin order may vary slightly between different batches of modules. **Always follow the labels printed on the module you have**, and check them carefully before wiring.

The output is a dynamic AC signal and is close to 0 when stationary. To measure vibration intensity, it is recommended to take the peak value over a period of time.

Both use piezoelectric ceramics, but their focus is different: the knock sensor detects individual impacts, while the ceramic vibration sensor is more sensitive to sustained vibration.

The piezoelectric element outputs alternating positive and negative AC pulses. The signal chain requires high input impedance and limit protection. To evaluate sustained vibration, take the peak value over a period of time; single-point sampling can easily miss momentary impacts. Install it firmly against the surface being monitored to prevent it from coming loose.
## Wiring instructions

The overall idea is simple: the module uses only three wires. S is for “reporting,” V is for “power,” and G is for “returning home.” Disconnect the USB cable and any other power supplies before wiring or changing the wiring. Before powering on, check against the module markings and the wiring instructions for the lesson. Working with the power off reduces the risk of hot-plugging, but incorrect wiring can still damage components when power is restored.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Ceramic vibration sensor S | Digital pin 2 | Signal wire; the program uses digitalRead(2) to read the vibration state |
| Ceramic vibration sensor V | 5V | Positive power terminal; supplies power to the module |
| Ceramic vibration sensor G | GND | Ground wire; it must share a common ground with the controller board, or the signal will have no reference point |
| Onboard indicator light | Pin 13 (onboard) | No wiring is needed; it is already soldered to the controller board and can be controlled by the program |
| USB Type-B cable | Controller board USB Type-B port | Supplies power and uploads the program; connect it as the final step |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p37_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring tip:** Do not bend the ceramic element by hand. The piezoelectric element is brittle and will stop outputting if it cracks.

## Example sketch

This program is designed to “listen” continuously for vibration signals on pin 2. As soon as it detects a vibration, it turns on the onboard indicator light for about 0.2 seconds and prints “Vibration detected” and the cumulative count in the Serial Monitor.

```cpp
/*
 * File name: Ceramic Vibration Sensor
 * Function: Ceramic vibration sensor counts vibrations
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int vibrationPin = 2; // Vibration module signal pin
const int ledPin = 13; // Onboard LED

int lastState = HIGH; // Previous level
int count = 0; // Total number of vibrations
unsigned long lastTrigger = 0; // Time of the last trigger

void setup() {
 pinMode(vibrationPin, INPUT);
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200);
 Serial.println("Vibration sensor ready!");
}

void loop() {
 int state = digitalRead(vibrationPin);

 // Level goes from HIGH to LOW, meaning one vibration is detected
 if (state == LOW && lastState == HIGH) {
 if (millis() - lastTrigger > 150) { // Debounce: no re-count within 150 ms
 count++;
 digitalWrite(ledPin, HIGH);
 lastTrigger = millis();
 Serial.print("Vibration detected! count = ");
 Serial.println(count);
 }
 }

 // Turn the LED off automatically 200 ms after trigger
 if (millis() - lastTrigger > 200) {
 digitalWrite(ledPin, LOW);
 }

 lastState = state;
 delay(5);
}
```

## Code explanation

**1. Pins and variables**

```cpp
const int vibrationPin = 2;
const int ledPin = 13;
```
Write each pin number in only one place; to change pins, edit only this line.

```cpp
int lastState = HIGH;
int count = 0;
unsigned long lastTrigger = 0;
```
`lastState` Remember the previous logic level, to detect “the moment it changes”; `count` counts; `lastTrigger` stores the time of the last trigger, using `unsigned long` because the value of `millis()` keeps increasing and `int` will overflow.

**2. `setup()`**

```cpp
pinMode(vibrationPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```
Set pin 2 as an input to “listen” and pin 13 as an output to drive the light; if the two directions are reversed, the light will neither turn on nor will readings be obtained. The baud rate must match the Serial Monitor, or the output will be garbled. Close the Serial Monitor before uploading the sketch.

**3. Detecting vibration**

```cpp
int state = digitalRead(vibrationPin);
if (state == LOW && lastState == HIGH) {
```
It detects the moment the signal “just changes to LOW,” not when it stays LOW; otherwise, a single tap would be counted many times within a few dozen milliseconds. Some batches of modules have the opposite trigger polarity. If it does not respond, swap `LOW` and `HIGH`.

**4. Debouncing and counting**

```cpp
if (millis() - lastTrigger > 150) {
```
Only count again when more than 150 milliseconds have passed since the previous trigger. Change this to 500 to count only once every half-second; change it to 30 for greater sensitivity, but a single tap may then be counted multiple times.

**5. Turning the light on and off**

```cpp
digitalWrite(ledPin, HIGH);
lastTrigger = millis();
...
if (millis() - lastTrigger > 200) digitalWrite(ledPin, LOW);
```
Turn on the light when triggered and record the time; on each subsequent pass, check whether more than 200 milliseconds have passed, then turn the light off. The light-on time is fixed, like a blink; change it to 1000 to keep the light on for a full second.

**6. Saving the state**

```cpp
lastState = state;
delay(5);
```
Set “now” as “the previous time” for the next pass. If this line is omitted, the count will increase unpredictably; `delay(5)` makes the loop run once every 5 milliseconds and also suppresses some of the bouncing.

## Expected results

After the sketch uploads successfully, open the Serial Monitor and set the baud rate to **115200**. You will first see a ready message `Vibration sensor ready!`.

Then gently tap the desktop where the module is placed with your finger (or lightly flick the edge of the module's circuit board with your fingernail). You will see:

1. The small onboard light turns on with a “thunk” and automatically turns off after about 0.2 seconds;
2. A line `Vibration detected!  count = 1` appears in the Serial Monitor, and the count increases by 1. Tap again, and another line `Vibration detected!  count = 2` appears; the small light flashes again. In the screenshot, during continuous tapping, count increases from 2 to 13. If you tap five times rapidly and the intervals are shorter than 150 milliseconds, only one or two taps may be counted. This means debouncing is working normally, not that the program is broken.

Each tap produces a new line with the updated count, and the small light flashes at the same time. This correspondence is consistent.

If you leave the module still on the table, the Serial Monitor should remain quiet for a long time. If numbers keep appearing on their own, the sensitivity is set too high; we will address this in the next section.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p37_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The module is not being touched, but the Serial Monitor keeps printing “Vibration detected” and the count keeps increasing**
Cause: The sensitivity potentiometer is set too high, so the threshold is too low.
Solution: With the power off, use a small screwdriver to adjust the potentiometer slightly (turn counterclockwise to reduce sensitivity).

**Problem: It does not trigger no matter how you tap it, and the Serial Monitor only ever shows the ready line**
Cause: One of three possibilities—① The S wire is not connected to pin 2 or is not fully inserted.
Solution: Make sure the S wire is fully inserted into the pin 2 socket.

**Problem: The Serial Monitor displays only garbled text, or will not open at all**
Cause: The baud rate is set incorrectly.
Solution: Set the monitor to 115200.

Safety tip: Disconnect the power before wiring; do not swap V/G; do not bend or press the ceramic plate, as it is fragile.
