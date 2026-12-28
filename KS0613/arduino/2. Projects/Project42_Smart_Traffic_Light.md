# Project 42: Smart Traffic Light

## Overview

This project adds a countdown: the red light stays on for 5 seconds, the green light for 5 seconds, and the yellow light for 2 seconds, repeating in a cycle. The digital display counts down by 1 each second, and the button can switch to the next light at any time. A single “state” variable coordinates all three components: each of the three lights on the traffic light module has its own control wire, and only one light is on at a time; the button is connected through a pull-up resistor and is triggered by a LOW logic level, which the program uses to detect a manual switch; the digital display is driven by the TM1650, and is updated with the remaining seconds for the current state.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×12 | USB Type-B cable ×1 |
| ![Traffic light module](../media/KS6008.jpg) | ![Button module](../media/KS6012.jpg) | ![4-digit seven-segment display module](../media/KS6060.jpg) |
| Traffic light module ×1 | Button module ×1 | 4-digit seven-segment display module ×1 |

**Component description**: The main controller board is the controller board (Arduino Uno); this project mainly uses a traffic light module, a button module, and a 4-digit seven-segment display module. Supply power using the verified USB Type-B cable power supply setup; no additional external power supply is required. (Male-to-female jumper wires)

> Reminder: The yellow line on the traffic light module is marked Y (Yellow), and the green light is marked G. Don’t confuse it with ground G—the module has two G markings: one for the green light signal and one for ground. Check the labels carefully.

## How it works

Traffic light module: It combines three LEDs—red, yellow, and green—with a separate control line for each (R, Y, G). They light up when a HIGH logic level is applied.

Note that the green light is marked G, and ground is also marked G. Make sure you distinguish between them when wiring.

![Traffic light module principle](../media/KS6008.gif)

The module has a pull-up resistor, so the S pin is at a HIGH logic level when released and is pulled LOW when pressed.

When the program detects a LOW logic level, it knows that someone has pressed the “switch” button.

![Button module principle](../media/KS6012.gif)

This project adds a countdown: the red light stays on for 5 seconds, the green light for 5 seconds, and the yellow light for 2 seconds, repeating in a cycle. The digital display counts down by 1 each second, and the button can switch to the next light at any time. A single “state” variable coordinates all three components: each of the three lights on the traffic light module has its own control wire, and only one light is on at a time; the button is connected through a pull-up resistor and is triggered by a LOW logic level, which the program uses to detect a manual switch; the digital display is driven by the TM1650, and is updated with the remaining seconds for the current state.

The three lights cycle in sequence, the seven-segment display counts down in sync, and the button allows manual switching.

The example below shows the operation in the Serial Monitor (baud rate 115200). It is captured midway through the cycle and is not a complete startup log:

The digital tube is driven by TM1650 over two wires. For the countdown, simply keep updating the displayed value according to the current state; switching is more stable after software debouncing the button. Both long and short button presses advance according to the same rule.
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board. **Wire with the power off**.

**Traffic light module wiring** (pin labels R / Y / G / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| R (red light) | Digital pin 11 | Controls the red light |
| Y (yellow light) | Digital pin 12 | Controls the yellow light |
| G (green light signal) | Digital pin 13 | Controls the green light |
| V | 5V | Module power supply |
| G (ground) | GND | Ground |

**Button module wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | Digital pin 4 | Outputs a LOW logic level when pressed (this project uses the internal pull-up) |
| V | 5V | Module power supply |
| G | GND | Ground |

> The button commonly uses pin 2 by default; here, connect the button to **pin 4** and the numeric display to A5/A4, so they do not conflict with each other.

**4-digit display wiring** (pin silkscreen labels VCC / GND / CLK / DIO):

| Component pin | Arduino Uno R3 pin |
| --- | --- |
| VCC | 5V |
| GND | GND |
| CLK | A5 pin (dedicated to hardware I2C) |
| DIO | A4 pin (dedicated to hardware I2C) |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p42_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Key wiring points:** The traffic light module has two pins marked G: one is the green light signal, and the other is GND; do not confuse them. The button uses `INPUT_PULLUP` and reads a LOW logic level when pressed; the seven-segment display uses CLK→A5 and DIO→A4.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p42_flowchart.png)

**Flow summary**: The main loop does two jobs: (1) every full second it decrements the countdown and at 0 calls nextState() to switch to the next light; (2) it checks the button at any time - a press switches to the next state at once and delays 300 ms to debounce. After each switch, lights and countdown are refreshed together by showState().

## Example sketch

This program does the following: the traffic light cycles through "red light for 5 seconds → green light for 5 seconds → yellow light for 2 seconds," and the seven-segment display shows the seconds remaining for the current light, decreasing by 1 every second; pressing the button at any time immediately switches to the next light. Light changes and the countdown each second are also printed to the serial port at the same time.

The program uses the `Wire` included with the core and the third-party `TM1650` library; see 《3.2 Required Libraries》 for installation and version verification of `TM1650`.

```cpp
/*
 * File name: Smart Traffic Light
 * Function: Smart traffic light with a countdown display
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>

#define LED_RED 11
#define LED_YELLOW 12
#define LED_GREEN 13
#define BUTTON 4

TM1650 display;

const int duration[3] = {5, 5, 2}; // Seconds for red, green and yellow
int state = 0; // Current light: 0 red, 1 green, 2 yellow
int remaining = 5; // Remaining seconds
unsigned long lastTick = 0;

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

void showState() {
 // Turn all LEDs off first, then light the current one
 digitalWrite(LED_RED, LOW);
 digitalWrite(LED_YELLOW, LOW);
 digitalWrite(LED_GREEN, LOW);
 if (state == 0) {
 digitalWrite(LED_RED, HIGH);
 Serial.println("RED");
 } else if (state == 1) {
 digitalWrite(LED_GREEN, HIGH);
 Serial.println("GREEN");
 } else {
 digitalWrite(LED_YELLOW, HIGH);
 Serial.println("YELLOW");
 }
 showNum(remaining);
}

void nextState() {
 state = (state + 1) % 3; // Cycle between 0, 1, 2
 remaining = duration[state];
 showState();
}

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(LED_RED, OUTPUT);
 pinMode(LED_YELLOW, OUTPUT);
 pinMode(LED_GREEN, OUTPUT);
 pinMode(BUTTON, INPUT_PULLUP);

 Wire.begin();
 display.init();
 display.setBrightness(7);

 remaining = duration[0];
 showState();
}

void loop() {
 // Count down once per second
 if (millis() - lastTick >= 1000) {
 lastTick += 1000;
 remaining--;
 if (remaining <= 0) {
 nextState();
 } else {
 showNum(remaining);
 Serial.println(remaining);
 }
 }

 // Manual switch by button
 if (digitalRead(BUTTON) == LOW) {
 nextState();
 delay(300); // Simple debounce to avoid one press jumping multiple steps
 }
}
```

## Code explanation

This program implements the core functions of the smart traffic light. Let’s look at it in sections:

**1. States and durations**

```cpp
const int duration[3] = {5, 5, 2};
int state = 0;
int remaining = 5;
```

*   Use one number, `state`, to indicate which light is currently on (0 red, 1 green, 2 yellow), and the `duration` array to store the duration of each light. This approach of “using one variable to record which state is currently active” is called a **state machine** and is well suited to scenarios such as traffic lights and automatic doors that switch in sequence.

**2. Display the current state**

```cpp
void showState() {
 digitalWrite(LED_RED, LOW);
 digitalWrite(LED_YELLOW, LOW);
 digitalWrite(LED_GREEN, LOW);
 ...
}
```

*   Each time the lights switch, turn all three off first, then turn on the one that should be lit. If you do not turn them all off first, two lights may be on at the same time during switching.
*   When turning on a light, use `Serial.println()` to print `RED`, `GREEN`, and `YELLOW` respectively, so the current light color can be seen directly in the Serial Monitor.

**3. Switching and countdown**

```cpp
state = (state + 1) % 3;
```

*   Taking the remainder with `% 3` makes state cycle through 0, 1, and 2: after 2 comes `(2+1)%3 = 0`, returning to the red light. This is a classic way to implement cyclical switching.

```cpp
if (millis() - lastTick >= 1000) {
```

*   Use `millis()` for timing, rather than `delay(1000)`. This is because `delay` makes the program “get stuck,” and button presses have no effect during that time; with `millis()` for timing, the main loop keeps running, so button presses can be detected at any time. This is key to writing a program that “responds quickly.”
*   During the per-second countdown, `Serial.println(remaining);` prints the remaining seconds to the serial port; `Serial.begin(115200)` in `setup()` opens the serial port.

## Expected results

![Experimental result](../media/p42_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. After power-up, the red light turns on, the serial port first prints `RED`, and the numeric display shows `5`, decreasing by 1 every second. The serial port prints the remaining seconds `4`, `3`, `2`, and `1` in sequence.
2. After 5 seconds, it switches to the green light, the serial port prints `GREEN`, and the numeric display starts counting down again from `5`. The serial port prints `4`, `3`… every second.
3. When the green light ends, it switches to the yellow light, the serial port prints `YELLOW`, and the numeric display shows `2` and `1`.
4. When the yellow light ends, it returns to the red light, repeating this cycle.
5. Pressing the button at any time immediately switches to the next light and restarts the countdown. The serial port also immediately prints the new light color. In the screenshot, only 4 appears after `GREEN` before it jumps to `YELLOW`, and then immediately jumps back to `RED`. This is the result of pressing the button during the countdown to switch the light manually.

The three lights cycle in sequence, the seven-segment display counts down in sync, and the button allows manual switching.

The example below shows the operation in the Serial Monitor (baud rate 115200). It is captured midway through the cycle and is not a complete startup log:

![Serial Monitor output](../media/p42_serial.png)

*Figure: Example of the Arduino IDE Serial Monitor during operation (Arduino Uno on a COM port; the input box at the top is an IDE interface element, not program output)*

## Troubleshooting and safety tips

**Problem: All three lights are on at once or light up erratically**
Cause: The two “G” pins on the traffic light module have been confused.
Solution: Distinguish signal G from ground G.

**Problem: The numeric display does not display anything**
Cause: CLK and DIO are reversed or connected to ordinary digital pins.
Solution: Confirm CLK→A5 and DIO→A4, then upload the sketch again.

**Problem: One button press causes several switches**
Cause: Button bounce.
Solution: If delay(300) is not enough for debouncing, increase it to 500.

Safety tip: Disconnect the power before wiring; distinguish the two G pins, as incorrect connections may cause a short circuit.
