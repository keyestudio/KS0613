# Project 02: RGB Module

## Overview

A digital pin can only provide two states, “on” or “off,” while an RGB module can emit any color. The difference lies in how high the voltage sent to each channel is. This project uses PWM instead, sending a brightness value from 0 to 255 to each of the red, green, and blue channels to directly produce intermediate colors such as orange, purple, cyan, and white. The module has a common-cathode structure: the negative terminals of the three LEDs are connected together to ground, and their positive terminals are controlled separately by the R, G, and B pins.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![RGB module](../media/KS6074.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | RGB module ×1 | Jumper wires ×4 | USB Type-B cable ×1 |

Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed.

## Getting to know the component

The RGB module has three small LEDs, corresponding to red, green, and blue. The module has 4 pins: **B, G, and R are the three color signals, and GND is the common ground**; it has no separate V power pin and no built-in control chip. The controller board calculates the colors itself and sends them separately over the three wires.

![Pinout diagram](../media/KS6074_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Common-cathode RGB module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signals | 3-channel PWM (R / G / B) |
| Color mixing method | Additive mixing with three primary-color PWM channels, each 0–255 |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The three signal wires must be connected to pins that support PWM (UNO: D3/D5/D6/D9/D10/D11).

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The three LEDs use a common-cathode connection: their negative terminals are connected together to GND, and their positive terminals are connected separately to the R, G, and B pins.

Sending a HIGH logic level to a pin turns on the corresponding LED; sending a LOW logic level turns it off.

However, a pin is not limited to providing only 0 and 1—with PWM, the pin switches on and off hundreds of times per second. The greater the proportion of time it stays HIGH (the duty cycle), the greater the average current supplied to the LED, so it appears brighter.

The three brightness levels combine proportionally to produce various colors: red 255 plus green 255 makes yellow, red plus blue makes purple, and green plus blue makes cyan. Setting all three channels to full brightness produces a color close to white.

Each channel on the module has a series current-limiting resistor to prevent excessive current from burning out the LEDs.

![Schematic](../media/KS6074.png)

A digital pin can only provide two states, “on” or “off,” while an RGB module can emit any color. The difference lies in how high the voltage sent to each channel is. This project uses PWM instead, sending a brightness value from 0 to 255 to each of the red, green, and blue channels to directly produce intermediate colors such as orange, purple, cyan, and white. The module has a common-cathode structure: the negative terminals of the three LEDs are connected together to ground, and their positive terminals are controlled separately by the R, G, and B pins.

Connect the three pins as R → 11 (~), G → 10 (~), and B → 9 (~). These are all PWM pins marked with `~`; if connected to pins such as 2 or 4, `analogWrite()` will only provide on or off, and cannot adjust to intermediate brightness levels.

`analogWrite(pin, 0~255)`: Outputs PWM according to the value. 255 is constantly on, 127 is about half brightness, and 0 is off. Together, the three lines mean “set one color at a time.”
## Wiring instructions

Disconnect the power before wiring. The module uses a **four-wire connection** with three channels and a common ground: G is the green-channel signal, and GND is the common ground (do not confuse the two); there is no separate V power pin. The three color signal pins, R, G, and B, each use one controller board pin—note that they must be connected to pins marked `~`; only these pins support PWM brightness control.

| Component pin | Arduino Uno R3 pin | Description |
|---------|------------|------|
| R | 11（~） | Red channel, PWM brightness control |
| G | 10（~） | Green-channel signal, PWM brightness control (not ground) |
| B | 9（~） | Blue channel, PWM brightness control |
| GND | GND | Common ground; must share ground with the controller board |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p02_wiring.png)

The image shows the actual wiring: black wire GND→GND, and the blue wires connect to 11, 10, and 9 in order (corresponding to the R/G/B channels); check the module’s silkscreen according to its actual orientation (the pinout diagram order is B / G / R / GND, while after rotation in the wiring diagram it is GND / R / G / B).

## Example sketch

This code represents a “color” as `setColor(red, green, blue)`. Each of the three numbers ranges from 0 to 255. It displays red, green, blue, yellow, purple, cyan, and white in sequence, keeping each color on for 1 second, and prints the current color name to the serial port.

```cpp
/*
 * File name: RGB LED
 * Function: RGB LED mixes colors by PWM
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int redPin = 11;
const int greenPin = 10;
const int bluePin = 9;

// Three brightness values from 0 to 255
void setColor(int r, int g, int b) {
  analogWrite(redPin, r);
  analogWrite(greenPin, g);
  analogWrite(bluePin, b);
}

void setup() {
  Serial.begin(115200); // Open serial at 115200 baud
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
}

void loop() {
  setColor(255, 0, 0);      // Red
  Serial.println("Red");
  delay(1000);
  setColor(0, 255, 0);      // Green
  Serial.println("Green");
  delay(1000);
  setColor(0, 0, 255);      // Blue
  Serial.println("Blue");
  delay(1000);
  setColor(255, 255, 0);    // Yellow: red + green
  Serial.println("Yellow");
  delay(1000);
  setColor(255, 0, 255);    // Purple: red + blue
  Serial.println("Purple");
  delay(1000);
  setColor(0, 255, 255);    // Cyan: green + blue
  Serial.println("Cyan");
  delay(1000);
  setColor(255, 255, 255);  // White: all three colors on
  Serial.println("White");
  delay(1000);
}
```

## Code explanation

This program no longer uses the `digitalWrite` to switch the LED on and off; instead, it writes a brightness value to each of the three channels. Broken down by section:

**1. Pin definition (global definition)**

```cpp
const int redPin = 11;
const int greenPin = 10;
const int bluePin = 9;
```

*   The three pins are connected as R → 11（~）, G → 10（~）, B → 9（~）; all are PWM pins marked `~`. If connected to pins such as 2 or 4, `analogWrite()` will only produce on or off, with no intermediate brightness levels.

**2. Color function**

```cpp
void setColor(int r, int g, int b) {
  analogWrite(redPin, r);
  analogWrite(greenPin, g);
  analogWrite(bluePin, b);
}
```

*   `analogWrite(pin, 0~255)`: outputs PWM according to the value; 255 is continuously on, 127 is approximately half brightness, and 0 is off. Together, the three lines “set one color at a time.”
*   Wrap the three `analogWrite` in `setColor()`; from then on, writing `setColor(255, 0, 255)` gives purple. The code is easy to understand at a glance, and you do not have to repeat the three lines each time.

**3. Initialization (setup function)**

```cpp
void setup() {
  Serial.begin(115200);
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
}
```

*   All three pins must be set as outputs. If one is omitted, that channel will not respond to `analogWrite()` after power-up.
*   `Serial.begin(115200)` opens the serial port and sets the baud rate to 115200. The Serial Monitor must also be set to 115200 to display the output.

**4. Seven-color rotation (loop function)**

```cpp
  setColor(255, 255, 0);    // Yellow: red + green
  Serial.println("Yellow");
  delay(1000);
```

*   Yellow is red 255 plus green 255, with blue 0; purple is red plus blue; cyan is green plus blue; all three channels at 255 produce white. Change any number to get another color; for example, `setColor(255, 80, 0)` is orange.
*   A `Serial.println(...)` follows each color, printing the color name (`Red`, `Green`, `Blue`, `Yellow`, `Purple`, `Cyan`, `White`) to the serial port.
*   `delay(1000)` keeps each color on for 1 second. Gradually reducing a value from 255 to 0 produces a fading effect—the simplest version of a breathing light.

## Expected results

![Experimental result](../media/p02_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the sketch, the module lights up red, green, blue, yellow, purple, cyan, and white in sequence, keeping each color on for 1 second. After all seven colors, it starts the cycle again. The mixed yellow, purple, and cyan should be bright transitional colors, not dim or tinted.

Open the Serial Monitor at the same time (baud rate 115200). Each time the color changes, the corresponding English name is printed: `Red`, `Green`, `Blue`, `Yellow`, `Purple`, `Cyan`, `White`; the seven lines repeat in a cycle.

If all seven colors are correct, the three PWM outputs and the color-mixing logic are working properly. If only red, green, and blue appear, and the next four colors look the same as the first three, most likely `analogWrite()` is being used on a non-PWM pin. If the colors are noticeably off (for example, yellow looks green), first check that the three signal wires are not connected in the wrong order.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p02_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips
**Problem: The colors are only on or off; intermediate colors cannot be adjusted**
Cause: The signal pins are connected to pins without `~`.
Solution: Connect R/G/B to 11, 10, 9 (or other pins with `~`).

**Problem: Yellow looks green, or purple looks blue**
Cause: The three R/G/B wires are connected to the wrong pins.
Solution: Check the R/G/B labels printed on the module.

**Problem: The colors look dim or the three colors have inconsistent brightness**
Cause: The module is not receiving enough power.
Solution: Make sure the USB Type-B cable and jumper wires are firmly connected.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not connect signal pins to the positive power terminal.
