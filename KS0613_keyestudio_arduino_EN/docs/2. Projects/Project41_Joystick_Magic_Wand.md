# Project 41: Joystick Magic Wand

## Overview

Previously, the joystick only output two numbers. In this project, they are turned into four lighting effects and four pitches. The X and Y values are read to determine the direction of movement, the 6812 light strip flows in the corresponding direction, and the passive buzzer plays the corresponding tone. Beneath the joystick are two vertical potentiometers. The center reading is about 512, and the program has a dead zone of 150—if the deviation is too small, it is treated as no movement, specifically to prevent false triggers caused by hand tremors.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×10 | USB Type-B cable ×1 |
| ![Joystick module](../media/KS6050.jpg) | ![6812 RGB module](../media/KS6009.jpg) | ![Passive buzzer](../media/KS6011.jpg) |
| Joystick module ×1 | 6812 RGB module ×1 | Passive buzzer ×1 |

**Component description**: The controller board is the controller board (Arduino Uno); this project mainly uses the joystick module, 6812 RGB module, and passive buzzer. Supply power using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

> Tip: The joystick has two analog axes (X and Y), and can also be pressed in the middle to act as a button. This project only uses the X and Y axes to determine direction.

## How it works

The joystick turns your gestures into two sets of voltages. After the program determines the direction, the lights and sound respond together.

Pushing the joystick moves the potentiometer wipers, changing the voltage divider, so the voltages on the X and Y analog pins change accordingly.

The program has a dead zone of 150. Deviations smaller than this are treated as no movement, preventing erratic triggering when your hands tremble.

![Joystick module principle](../media/KS6050.gif)

In the program, `flowLights()` makes the lit LED move from one end to the other in sequence. When pushed forward, it flows forward; when pushed backward, it flows in reverse, looking like a beam of light running along.

![6812 RGB module principle](../media/KS6009.png)

Previously, the joystick only output two numbers. In this project, they are turned into four lighting effects and four pitches. The X and Y values are read to determine the direction of movement, the 6812 light strip flows in the corresponding direction, and the passive buzzer plays the corresponding tone. Beneath the joystick are two vertical potentiometers. The center reading is about 512, and the program has a dead zone of 150—if the deviation is too small, it is treated as no movement, specifically to prevent false triggers caused by hand tremors.

Each of the four directions has a different light color, flow direction, and tone; returning to the center stops the effect.

The two potentiometers inside the joystick are perpendicular to each other, and the actual output is also affected by mechanical centering error. Therefore, setting a dead zone is more reliable than simply comparing values for ensuring that the system stops when the joystick is released. The LED colors are formed by combining values from the red, green, and blue channels.
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board. **Wire with the power off**.

**Joystick wiring** (pin labels V / G / X / Y / SW):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| V | 5V | Module power supply; must be 5V |
| G | GND | Ground; readings will jump around if not connected |
| X (VRx) | Digital pin A0 | Analog input, horizontal direction |
| Y (VRy) | Digital pin A1 | Analog input, vertical direction |
| SW (button) | Digital pin 2 | Not used in this project; can be left unconnected |

**6812 RGB module wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin |
| --- | --- |
| S | Digital pin 6 |
| V | 5V |
| G | GND |

**Passive buzzer wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin |
| --- | --- |
| S | Digital pin 8 |
| V | 5V |
| G | GND |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p41_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** Connect joystick X/Y to A0/A1; the center value is approximately 512. 6812 S→6, buzzer S→8, and joystick SW→2; these connections do not conflict.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p41_flowchart.png)

**Flow summary**: Every 50 ms the main loop reads joystick X/Y: it first maps an out-of-range direction to 1..4 and prints it to Serial when the direction changes, then uses a four-level if / else if chain to pick the LED flow direction, color and tone; centered means LEDs off, standby. The LED and tone branches run on every loop iteration (only the Serial print is gated by `dir != lastDir`), and both branches of the direction-changed decision merge into the same LED/tone chain.

## Example sketch

What this sketch does: read the joystick's X and Y values and determine which direction it is pushed; make the light strip flow in the corresponding direction and have the buzzer emit the corresponding frequency. When the joystick returns to the center, turn off the light strip and stop the sound. When the direction changes, the current direction is also printed to the Serial Monitor.

Before writing the sketch, install the library first: search for `Adafruit NeoPixel` in the Library Manager and install it.

```cpp
/*
 * File name: Joystick Magic Wand
 * Function: Joystick controls a WS2812 LED strip
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Adafruit_NeoPixel.h>

#define JOY_X A0
#define JOY_Y A1
#define LED_PIN 6
#define BUZZER_PIN 8
#define NUMPIXELS 8

Adafruit_NeoPixel pixels(NUMPIXELS, LED_PIN, NEO_GRB + NEO_KHZ800);

const int center = 512; // Joystick center value
const int deadZone = 150; // Dead zone: deviation smaller than this is treated as no movement
int lastDir = 0; // Last printed direction: 0 center, 1 right, 2 left, 3 down, 4 up

void flowLights(int direction, uint32_t color) {
 for (int k = 0; k < NUMPIXELS; k++) {
 pixels.clear();
 if (direction > 0) {
 pixels.setPixelColor(k, color); // Forward flow
 } else {
 pixels.setPixelColor(NUMPIXELS - 1 - k, color); // Reverse flow
 }
 pixels.show();
 delay(80);
 }
}

void setup() {
 Serial.begin(115200);
 pixels.begin();
 pixels.clear();
 pixels.show();
}

void loop() {
 int x = analogRead(JOY_X);
 int y = analogRead(JOY_Y);

 int dir = 0; // 0 center, 1 right, 2 left, 3 down, 4 up
 if (x > center + deadZone) dir = 1;
 else if (x < center - deadZone) dir = 2;
 else if (y > center + deadZone) dir = 3;
 else if (y < center - deadZone) dir = 4;

 if (dir != lastDir) { // Print only when the direction changes
 lastDir = dir;
 if (dir == 1) Serial.println("Right");
 else if (dir == 2) Serial.println("Left");
 else if (dir == 3) Serial.println("Down");
 else if (dir == 4) Serial.println("Up");
 else Serial.println("Center");
 }

 if (x > center + deadZone) {
 // Right
 flowLights(1, pixels.Color(255, 0, 0));
 tone(BUZZER_PIN, 523, 200);
 } else if (x < center - deadZone) {
 // Left
 flowLights(-1, pixels.Color(0, 255, 0));
 tone(BUZZER_PIN, 659, 200);
 } else if (y > center + deadZone) {
 // Down
 flowLights(1, pixels.Color(0, 0, 255));
 tone(BUZZER_PIN, 784, 200);
 } else if (y < center - deadZone) {
 // Up
 flowLights(-1, pixels.Color(255, 255, 0));
 tone(BUZZER_PIN, 1047, 200);
 } else {
 // Center: standby
 pixels.clear();
 pixels.show();
 noTone(BUZZER_PIN);
 }
 delay(50);
}
```

## Code explanation

This sketch implements the core functions of the joystick magic wand. Let's look at it in sections:

**1. Joystick center and dead zone**

```cpp
const int center = 512;
const int deadZone = 150;
```

*   When the joystick is not pushed, the X and Y readings are approximately 512 (the midpoint). However, they may fluctuate slightly even when you are not touching the joystick. If you judge directly against 512, the lights will move on their own. So a "dead zone" is set: deviations of less than 150 from the midpoint are treated as no movement. This is a common technique for handling analog inputs.

**2. Direction detection**

```cpp
if (x > center + deadZone) {
 // Right
} else if (x < center - deadZone) {
 // Left
} else if (y > center + deadZone) {
 // Down
} else if (y < center - deadZone) {
 // Up
}
```

*   Use a series of `if / else if` to check the four directions in sequence. Note the order: check X (left and right) first, then Y (up and down). If the joystick is pushed diagonally, the X direction will be detected first; this is an acceptable simplification.
*   The `dir` obtained here is used only to record direction changes (0 center, 1 right, 2 left, 3 down, 4 up) and determine whether to print to the Serial Monitor; it does not control the lights or sound. The following light-effect and sound branches are another independent `if / else if` chain, and run on every loop, so the light strip and buzzer continue to operate according to the current joystick position even when the direction has not changed and nothing is printed to the Serial Monitor.

**3. Flowing light effect**

```cpp
pixels.setPixelColor(NUMPIXELS - 1 - k, color);
```

*   The `flowLights()` function makes one illuminated LED move through 8 LEDs in sequence. When the parameter `direction` is 1, it moves from LED 0 to LED 7; when it is -1, it uses `NUMPIXELS - 1 - k` to move in the opposite direction. Four directions paired with four colors, plus four buzzer tones, create "magic in different directions."

Complete correspondence between direction detection, light effects, and sound feedback (calculated using `center = 512` and `deadZone = 150`; only values greater than 662 or less than 362 count as outside the dead zone):

| Joystick direction | Detection condition | `dir` (Serial output) | Light effect `flowLights(direction, color)` | Sound `tone(frequency, 200)` |
| --- | --- | --- | --- | --- |
| Right | `x > 662` | 1 → `Right` | `+1`, red (LEDs 0→7) | 523 Hz |
| Left | `x < 362` | 2 → `Left` | `-1`, green (LEDs 7→0) | 659 Hz |
| Down | `y > 662` | 3 → `Down` | `+1`, blue (LEDs 0→7) | 784 Hz |
| Up | `y < 362` | 4 → `Up` | `-1`, yellow (LEDs 7→0) | 1047 Hz |
| Center | X and Y are both within the dead zone | 0 → `Center` | `pixels.clear()` turns off the LED strip | `noTone()` stops the sound |

Each loop iteration refreshes the light effect and tone according to the conditions above. At the end, `delay(50)` controls refreshing approximately every 50 milliseconds; a line is printed to the Serial only when `dir` changes.

**4. Serial output direction**

```cpp
if (dir != lastDir) {
  lastDir = dir;
  if (dir == 1) Serial.println("Right");
  else if (dir == 2) Serial.println("Left");
  else if (dir == 3) Serial.println("Down");
  else if (dir == 4) Serial.println("Up");
  else Serial.println("Center");
}
```

*   Open the serial port in `setup()` using `Serial.begin(115200)`; in the loop, first use `dir` to record the current direction (0 center, 1 right, 2 left, 3 down, 4 up). Print `Right`, `Left`, `Down`, `Up`, or `Center` only when it differs from `lastDir`; an unchanged direction will not be repeatedly printed.

## Expected results

![Experimental result](../media/p41_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. When the joystick is not moved (center position), the LED strip is completely off and the buzzer is silent.
2. Push right: the red light flows from left to right, and the buzzer plays a low "Do."
3. Push left: the green light flows from right to left, and it plays "Mi."
4. Push down: the blue light flows forward, and it plays "Sol."
5. Push up: the yellow light flows in reverse, and it plays a high "Do."
6. Release the joystick and let it return to center; the lights turn off and the sound stops.

Each of the four directions has a different light color, flow direction, and tone; returning to the center stops the effect.

Also open the Serial Monitor (baud rate 115200). Pushing in a direction prints `Right`, `Left`, `Down`, or `Up`; releasing the joystick and returning it to center prints `Center`. The same direction is not printed repeatedly.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p41_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The joystick is not moving, but the lights flow erratically on their own**
Cause: The dead zone is too small.
Solution: Print the X/Y center readings to the Serial.

**Problem: Pushing in a certain direction has no effect**
Cause: The reading change in that direction does not exceed the dead zone.
Solution: Observe the direction in which the reading changes when pushing.

**Problem: The buzzer keeps sounding continuously**
Cause: The program is stuck in a direction branch.
Solution: Check noTone(BUZZER_PIN) in the center branch.

Safety tip: Disconnect the power before wiring; connect V on the 6812 to 5V.
