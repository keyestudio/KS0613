# Project 32: Photo Interrupter Sensor

## Overview

When you need to count objects or determine whether a door is in position, contact switches can wear out. A photo interrupter sensor has an infrared emitter and receiver mounted on opposite sides of a U-shaped slot. When something blocks the light in the middle, the output changes state. This project reads the signal pin, printing `Clear - HIGH` when the path is clear and `Blocked - LOW` and lighting an LED when it is blocked.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Photo interrupter sensor](../media/KS6014.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Photo interrupter sensor ×1 |

**Component description**: The controller board is the controller board (Arduino Uno); this project mainly uses the photo interrupter sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

![Pinout diagram](../media/KS6014_pinout.png)

Hold it in your hand and take a look, and you will notice its distinctive shape: a black “U”-shaped plastic housing stands on a small circuit board, like a small clip, with a slot a few millimeters wide in the middle. Two small components are mounted facing each other on the inner sides of the U-shaped “legs”—one is an infrared emitter (responsible for emitting light), and the other is an infrared receiver (responsible for detecting whether light is present).- S = Signal (signal): the wire that tells the controller board “whether there is anything in the slot right now.”- V = VCC (power): supplies power to the module; connect it to the controller board's 5V.- G = GND (ground): the return path for current; connect it to the controller board's GND.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Photo interrupter sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 30 mA |
| Maximum power | 0.2 W |
| Control signal | Digital |
| Detection method | Infrared beam interruption; output changes state when blocked |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The slot is narrow, so the object being detected must completely block the light path. When using it for counting, software debouncing is recommended.

## How it works

The photo interrupter sensor consists of an infrared emitter at one end and a receiver opposite it at the other end, forming an invisible beam between them.

In the diagram, when there is "no blocking (No blocking)", the light from the emitter is received by the receiver, and one state is output.

When an object is inserted into the U-shaped slot and blocks the beam, the receiver no longer receives light, and the output changes state.

The controller board can count or determine whether an object is in position by reading this logic level change.

The module itself responds quickly and operates without contact, but this example polls it every 200 milliseconds, so it is suitable only for demonstrating slow-changing states (such as manually inserting and removing an object or checking whether it has reached a limit). For counting items or measuring speed, shorten the sampling interval or use an external interrupt, and debounce the edges; otherwise, detections may be missed. Strong ambient light may interfere with the receiver, so avoid direct illumination during use.

![Schematic](../media/KS6014.gif)

When you need to count objects or determine whether a door is in position, contact switches can wear out. A photo interrupter sensor has an infrared emitter and receiver mounted on opposite sides of a U-shaped slot. When something blocks the light in the middle, the output changes state. This project reads the signal pin, printing `Clear - HIGH` when the path is clear and `Blocked - LOW` and lighting an LED when it is blocked.

**Verify output polarity and triggering/recovery (no software threshold; the S pin outputs the onboard comparator's digital logic level)**:
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | D2 (digital pin 2) | The controller board reads the logic level here to determine whether there is anything in the slot |
| V (power) | 5V | Supplies power to the infrared emitter and comparator circuit inside the module |
| G (ground) | GND | Current return path; it must be connected, or the circuit will not work |

![Wiring diagram](../media/p32_wiring.png)

Wiring note: Connect V to 5V, not to 3.3V or a signal pin. Do not leave a metal object continuously stuck in the slot, or it will keep outputting `Blocked - LOW`.

## Example sketch

This sketch does something simple: it continuously reads the logic level on pin 2; when the slot is clear, it prints `Clear - HIGH` in the Serial Monitor and the onboard LED turns off; when something blocks the slot, it prints `Blocked - LOW` and the onboard LED turns on.

```cpp
/*
 * File name: Photo Interrupter
 * Function: Photo interrupter detects objects
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = 2; // Photo interrupter S pin connected to D2
const int ledPin = 13; // Onboard indicator LED

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(sensorPin, INPUT); // The S pin as input to read the level
 pinMode(ledPin, OUTPUT); // Pin 13 as output to drive the LED
}

void loop() {
 int state = digitalRead(sensorPin); // Read back the current level: HIGH or LOW

 if (state == HIGH) {
 Serial.println("Clear - HIGH");
 digitalWrite(ledPin, LOW); // Slot clear: LED off
 } else {
 Serial.println("Blocked - LOW");
 digitalWrite(ledPin, HIGH); // Object blocking: LED on
 }

 delay(200); // Read every 200 ms for easy observation
}
```

Copy the code into the editor, select the controller board model and port, and click Upload. After the upload succeeds, open the Serial Monitor and set the baud rate to **115200** to see the output.

## Code explanation

**1. Define two pins**

```cpp
const int sensorPin = 2;
const int ledPin = 13;
```

*   Store the pin numbers in named variables instead of writing the numbers 2 and 13 directly throughout the code. The advantage of doing this is: if you later want to move the sensor to pin 3, you only need to change this line, without searching the entire code for “2”. `const` indicates that this value will not be modified while the program is running, which is a good practice.

**2. Preparations in setup()**

```cpp
Serial.begin(115200);
pinMode(sensorPin, INPUT);
pinMode(ledPin, OUTPUT);
```

*   The code in `setup()` runs only once when the board powers on, like “preparations before startup.” `Serial.begin(115200)` opens a communication channel with the computer; the 115200 in parentheses is the speed, and you must select the same number in the Serial Monitor. `pinMode(sensorPin, INPUT)` sets pin 2 as an input—the controller board does not output voltage on this wire, but passively “listens” to the module to tell it whether the logic level is HIGH or LOW. `pinMode(ledPin, OUTPUT)` does the opposite: it sets pin 13 as an output so it can actively drive the small light.

**3. Repeated checks in loop()**

```cpp
int state = digitalRead(sensorPin);
```

*   `digitalRead()` reads the logic level on the pin and returns `HIGH` (HIGH logic level) or `LOW` (LOW logic level). Store it in the `state` variable and use it for both subsequent checks, so you don't need to read the pin again.

```cpp
if (state == HIGH) { ... } else { ... }
```

*   This is an “if...else...” conditional structure. Note that the equality operator must be written with two `==`; one `=` is assignment, while two `==` means “check whether equal.” This is one of the easiest pitfalls for beginners to fall into.

```cpp
delay(200);
```

*   This is the **refresh interval (sampling interval)**: the program waits 200 milliseconds before the next reading, sampling about 5 times per second. If there is no delay at all, the program will take tens of thousands of readings per second, and the Serial Monitor will scroll wildly, making it impossible to read. Change 200 to 50 for more frequent sampling that can capture shorter obstructions, but the display will scroll faster; change it to 1000 to take one reading per second, which is suitable for a slow demonstration. This only controls the reading frequency; it is **not filtering or debouncing**. An obstruction lasting less than the sampling interval may be missed, so this example does not guarantee that “no detections will ever be missed.”

## Expected results

After the upload succeeds, open the Serial Monitor (select a baud rate of 115200 in the lower-right corner), and you will see:

- When your hand does not touch the module, the screen continuously prints `Clear - HIGH` at a rate of about 5 lines per second, and the onboard indicator light remains off;
- Take a business card, a piece of paper, or a folded piece of stiff paper, **insert it into the middle of the U-shaped slot and leave it there**. At the next sampling, the screen switches to printing `Blocked - LOW`, and the onboard indicator light turns on at the same time;
- Pull the paper out. At the next sampling, it returns to `Clear - HIGH`, and the light turns off;
- **Slowly** insert and remove a card through the slot. You will see the two messages alternate, with the light flashing along with them. The screenshot records the process of `Clear - HIGH` and `Blocked - LOW` switching back and forth as the sensor is blocked and unblocked. Note: sampling occurs only once every 200 milliseconds, so a fast sweep may happen between two sampling points and the change may not be visible. This is a limitation of the program's sampling interval and does not mean that the module itself responds slowly.

**Verify output direction and triggering/recovery (no software threshold; the S pin outputs the onboard comparator’s digital logic level)**:

1. **Record the baseline**: With nothing blocking the slot and away from strong direct light, observe the Serial Monitor continuously and confirm a stable output of `Clear - HIGH` with the indicator LED off; record this as the unobstructed baseline.
2. **Record the blocked state**: Insert a card and leave it in place; confirm a stable output of `Blocked - LOW` with the indicator LED on. If the direction is reversed for this batch (LOW when unobstructed, HIGH when blocked), change the condition to `if (state == LOW)` as described under Troubleshooting below; do not change the wiring or program structure.
3. **Verify triggering and recovery**: Slowly insert and remove the card 3～5 times. Confirm that each insertion switches to the blocked state and each removal returns to `Clear - HIGH`, and that the output does not switch back and forth by itself while stationary. If the slot is blocked for a long time by a metal object or dust, it will keep reporting `Blocked - LOW`.

This lesson uses digital comparison results and does not involve continuous analog thresholds or hysteresis; if the level fluctuates because the obstruction edge is at a critical position, block strong ambient light or slightly adjust the card insertion position, then verify again.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p32_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps printing the same sentence, and inserting a piece of paper makes no difference**
Cause: Either the S pin is connected to the wrong row (for example, to 5V or GND).
Solution: Turn off the power and check that S→D2, V→5V, and G→GND.

**Problem: Displays `Clear - HIGH` when blocked and `Blocked - LOW` when unblocked, exactly the opposite of what was expected**
Cause: This is not a fault.
Solution: Change the condition to if (state == LOW).

**Problem: The Serial Monitor displays only garbled text or strange symbols**
Cause: The baud rate does not match.
Solution: Set the monitor to 115200.

Safety tips: Disconnect the power before wiring to prevent short circuits; connect V only to 5V, and do not connect it to an external power supply.
