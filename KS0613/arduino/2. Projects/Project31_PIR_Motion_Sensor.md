# Project 31: PIR motion sensor

## Overview

People leave infrared traces as they pass by. The PIR motion sensor uses a pyroelectric element to detect changes in this wavelength and, with the help of a Fresnel lens to focus the radiation, can detect moving people.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![PIR motion sensor](../media/KS6018.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | PIR motion sensor ×1 |

**Component description**: The main board is the controller board (Arduino Uno); this project mainly uses the PIR motion sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

There are only four components, so this is very simple. We have already used the controller board, jumper wires, and USB cable repeatedly in previous projects, so we will not introduce them again here. Instead, let’s get to know our new component—the PIR motion sensor.

## Getting to know the component

![Pinout diagram](../media/KS6018_pinout.png)

The back of the module usually has three pins, with silkscreen labels typically reading S, V, G. A few boards have them arranged G, V, S instead. Be sure to check the silkscreen on the actual module in your hands; do not copy someone else’s pin order. This is the easiest way for beginners to burn out a module. - S: Signal, the signal pin. - V: Voltage, the power pin. - G: Ground, the ground pin. Connect it to the controller board’s GND; it must share a common ground with the controller for the circuit to work. In addition, the module usually has a small jumper cap for selecting retriggerable or non-retriggerable mode.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | PIR motion sensor (PIR) |
| Operating voltage | DC 5 – 15 V |
| Quiescent current | < 50 µA |
| Control signal | Digital |
| Maximum detection distance | 7 m |
| Sensing angle | < 100° |
| Trigger mode | L: non-repeatable trigger / H: repeatable trigger (selectable with jumper) |
| Operating temperature | −10 ℃ ~ +50 ℃ |

**A supply voltage of ≥4.5 V is required for stable operation**. 3.3 V boards (micro:bit / Foxbit) may not trigger; a separate 5 V supply is required. There is an initialization period of about 30–60 s after power-on.

## How it works

The PIR motion sensor detects infrared radiation emitted by the human body.

When the internal pyroelectric element senses changes in infrared radiation, it generates an electrical charge. Combined with the enhancement and focusing of a Fresnel lens, this allows it to detect human movement.

When a person is detected, the OUT pin outputs a HIGH logic level; after the person leaves, it automatically returns to a LOW logic level after a delay.

The two potentiometers on the board adjust the sensitivity and hold time, respectively.

It is sensitive only to moving warm objects; a person who remains still will be ignored. It is suitable for use in motion-sensing lights and intrusion alarms.

![Schematic](../media/KS6018.gif)

People leave infrared traces as they pass by. The PIR motion sensor uses a pyroelectric element to detect changes in this wavelength and, with the help of a Fresnel lens to focus the radiation, can detect moving people.

You will first see a warm-up prompt. During these 30 seconds, the sensor is very “confused” and may give false detections, which is normal. Do not test it during this period. After about 30 seconds, a ready prompt will be printed.

Now wave your hand in front of the sensor at a distance of about 20～30 cm—the small light on the module will turn on first, and the onboard LED will also light up, while the Serial Monitor simultaneously prints a prompt indicating that a person has been detected.

Stop moving your hand. Depending on the setting of the module’s delay knob, the signal will remain active for a few to several dozen seconds before returning to its original state. The Serial Monitor will simultaneously print a prompt indicating that detection has ended.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | Digital pin 3 | Outputs a HIGH/LOW logic level; the program uses `digitalRead(3)` to read it |
| V (power) | 5V | Powers the module; if connected incorrectly to GND, the module will not work |
| G (ground) | GND | Must share a common ground with the controller board; otherwise, the signal will have no ground reference and the readings will jump around |

![Wiring diagram](../media/p31_wiring.png)

## Example sketch

This sketch waits 30 seconds for the sensor to stabilize, then continuously reads the state of pin 3. When it detects someone moving, it prints “Motion detected!” in the Serial Monitor and turns on the onboard LED. When the person leaves, it prints “Motion ended.” and turns off the LED.

```cpp
/*
 * File name: PIR Motion Sensor
 * Function: PIR motion sensor detects people
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int pirPin = 3; // PIR sensor signal pin connected to digital pin 3
const int ledPin = 13; // Onboard indicator LED

int lastState = LOW; // Previous detection result, used to detect the "just detected" moment

void setup() {
 pinMode(pirPin, INPUT);
 pinMode(ledPin, OUTPUT);

 Serial.begin(115200);
 Serial.println("PIR warming up, please wait 30s...");
 delay(30000); // Warm up for 30 seconds to let the sensor stabilize
 Serial.println("Ready! Wave your hand in front of the sensor.");
}

void loop() {
 int state = digitalRead(pirPin);

 if (state == HIGH) {
 digitalWrite(ledPin, HIGH);
 if (lastState == LOW) {
 Serial.println("Motion detected!");
 }
 lastState = HIGH;
 } else {
 digitalWrite(ledPin, LOW);
 if (lastState == HIGH) {
 Serial.println("Motion ended.");
 }
 lastState = LOW;
 }

 delay(100); // Check every 0.1 s, no need to refresh too fast
}
```

## Code explanation

This sketch implements the core function of the PIR motion sensor. Let’s look at it in sections:

**Part one: Define the pins**

**1. Code analysis**

```cpp
const int pirPin = 3;
const int ledPin = 13;
```

*   We give the pin a name instead of writing the number 3 throughout the code. If you later switch to pin 5, you only need to change this line, rather than searching through all the code for “3”. `const` means this value will not change while the program is running, which is good practice.

**Part two: setup() runs only once**

**2. Code explanation**

```cpp
pinMode(pirPin, INPUT);
pinMode(ledPin, OUTPUT);
```

*   `pinMode` tells the controller board whether this pin is “listening for signals” or “sending signals.” The sensor sends signals to the controller board, so pin 3 is set to `INPUT` (input); the onboard LED is controlled by us, so pin 13 is set to `OUTPUT` (output).

**3. Code explanation**

```cpp
Serial.begin(115200);
Serial.println("PIR warming up, please wait 30s...");
delay(30000);
```

*   `Serial.begin(115200)` Opens the “channel” for communicating with the computer. 115200 is the speed, and both sides must match; otherwise, the screen will be full of garbled text. `delay(30000)` Makes the program wait 30 seconds to let the sensor warm up. Change 30000 to 60000 to wait one minute; reduce it to 1000 to wait only 1 second, but the readings may be unstable then, and you may see false triggers.

**Part three: Conditional checks in loop()**

**4. Code explanation**

```cpp
int state = digitalRead(pirPin);
```

*   `digitalRead()` Reads the current logic level on pin 3 and returns `HIGH` (someone is present) or `LOW` (no one is present), then stores it in `state`.

**5. Code explanation**

```cpp
if (lastState == LOW) {
 Serial.println("Motion detected!");
}
lastState = HIGH;
```

*   Here is a little trick: print a line of text only at the moment when “the previous state was no one present, and this time someone is present.” If we print every time, hundreds or thousands of identical lines will flood the screen, making it impossible to read. `lastState` helps us remember “the previous state.”

**Part four: Delay**

**6. Code explanation**

```cpp
delay(100);
```

*   Checking every 0.1 seconds is enough. Checking faster is pointless and only adds unnecessary load. Change it to 500 to check every half second; the response will seem a little sluggish.

**If the observed behavior is reversed** (when someone is present, it prints Motion ended), the logic of your module differs from that in the example. The simplest solution is to swap the two words `HIGH` and `LOW`; there is no need to rewire it.

## Expected results

After uploading the sketch, open the Serial Monitor and set the baud rate in the lower-right corner to **115200**.

You will first see a warm-up prompt. During these 30 seconds, the sensor is very “confused” and may give false detections, which is normal. Do not test it during this period. After about 30 seconds, a ready prompt will be printed.

Now wave your hand in front of the sensor at a distance of about 20～30 cm—the small light on the module will turn on first, and the onboard LED will also light up, while the Serial Monitor simultaneously prints a prompt indicating that a person has been detected.

When you stop moving your hand, the signal will remain active for a few seconds to several dozen seconds, depending on the delay knob setting on the module, and will then return to normal. The Serial Monitor will print a message indicating that detection has ended at the same time.

If you wave your hand repeatedly, this group of text will appear repeatedly on the screen. The Serial Monitor output, the onboard LED turning on and off, and the small LED on the module responding will all be synchronized.

If the Serial Monitor starts continuously alternating between `Motion detected!` and `Motion ended.` as soon as power is applied, this is not normal. Go directly to the troubleshooting methods in the next section, “Troubleshooting and safety tips.”

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps alternating between `Motion detected!` and `Motion ended.`, and it will not stop even when no one is moving.**

Cause: The logic level read on pin 3 is rapidly switching; this is not caused by an error in the code logic (the program prints one line only when the logic level changes). The most common causes are that the **S signal wire is not connected to D3, is plugged into the wrong socket, or has a loose connection**. When D3 is floating, it picks up noise and switches like this. Other possible causes are insufficient sensor warm-up, unstable power, or the sensitivity/delay potentiometer being turned to an extreme position.

Solution: With the power off, check **S→D3, V→5V, G→GND**, and push the connections in firmly or replace the jumper wire. Leave the power off for 1 minute, then power it on again and wait a full 60 seconds before testing. First set both potentiometers to their middle positions and keep the jumper cap at its default setting. If the problem persists, replace the module. You can also temporarily connect a 10kΩ pull-down resistor between D3 and GND. After connecting it, the Serial Monitor should remain stable at `Motion ended.`, indicating that the pin was previously floating.

Below is a record of this abnormal output as it occurred:

![Abnormal Serial Monitor output](../media/p31_serial_error.png)

*Figure: Abnormal example—the Serial Monitor continuously alternates between Motion detected! / Motion ended.*

**Problem: The sketch has been uploaded, but the sensor seems to keep reporting “someone is present,” and the small light stays on.**
Cause: The warm-up time is insufficient.
Solution: Disconnect the power, wait 1 minute, and then power it on again.

**Problem: The small light on the module does not light up at all, and no changes can be read in the Serial Monitor.**
Cause: The three wires are connected incorrectly or are not fully inserted.
Solution: Disconnect the power and check S→3, V→5V, and G→GND.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not reverse V/G; follow the silkscreen labels when wiring, and do not connect 5V to S.
