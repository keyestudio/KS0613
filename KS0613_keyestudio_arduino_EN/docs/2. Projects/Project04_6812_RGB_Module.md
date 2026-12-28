# Project 04: 6812 RGB Module

## Overview

The 4 6812 LEDs are connected in series on the same data line. The controller board sends one stream of data; each LED takes its own portion and passes the rest along. Each LED contains three light-emitting chips—red, green, and blue—and a control chip. In the program, each color is represented by three numbers from 0 to 255. This project does three things: displays a different color on each of the four LEDs, changes the color of all four together, and then makes a bright spot move among the four.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![6812 RGB module](../media/KS6009.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | 6812 RGB module ×1 | Jumper wires ×3 | USB Type-B cable ×1 |

Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed.

## Getting to know the component

![Pinout diagram](../media/KS6009_pinout.png)

The module has **4** programmable LEDs (2×2), with only three wires brought out: S (signal), V (5 V power), and G (ground).

The 4 LEDs on the board are connected end to end—the data output of LED 1 connects to the input of LED 2, and so on, through LED 4. Numbering starts with the LED closest to the S pin, in order: 0, 1, 2, 3. “Which LED” in the program refers to this order.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Single-wire serial (800 kHz, WS2812/6812 timing) |
| Number of LEDs | 4 daisy-chained LEDs, NEO_GRB order |

**Protective components are conditionally recommended and are not required materials for this lesson**: The KS6009 module board in this kit does not have an integrated series resistor or large-capacity storage capacitor, and the wiring diagram and Component List also show only the three S/V/G wires. For short distances, a single module, and demonstrations with limited brightness, the three wires can be connected directly (the current is limited in this example `setBrightness(80)`). If the data wire is long, multiple modules are daisy-chained, a separate power supply is used, or full-white high brightness causes flickering/controller board resets, it is recommended to connect a **300–500 Ω** resistor in series with data line S, close to the module, to suppress signal overshoot, and connect a **1000 µF** electrolytic capacitor across module V and G (**positive terminal to V, negative terminal to G; never reverse the connection**). When daisy-chaining multiple modules, their current draws add up; a separate power supply is recommended, with a common ground shared with the controller board.
## How it works

![Schematic](../media/KS6009.png)

Data is sent serially through pin S. LED 1 reads its own 24-bit color (8 bits green, 8 bits red, and 8 bits blue), then passes the remaining data to LED 2, and so on.

Specify the actual number of LEDs: declaring 4 sends 4 sets of data; if you enter 1, only LED 1 lights up.

The order is green-red-blue (GRB): select `NEO_GRB` during initialization; if you select the wrong order, red and blue will be swapped.

Write everything first, then `show()`: `setPixelColor()` only changes the memory, while `show()` sends the data. To switch all four LEDs at the same time, write to all of them first, then send the data once.

The 4 6812 LEDs are connected in series on the same data line. The controller board sends one stream of data; each LED takes its own portion and passes the rest along. Each LED contains three light-emitting chips—red, green, and blue—and a control chip. In the program, each color is represented by three numbers from 0 to 255. This project does three things: displays a different color on each of the four LEDs, changes the color of all four together, and then makes a bright spot move among the four.

All four LEDs light during each phase. If only one lights up, `NUMPIXELS` was set to 1; if red and blue are swapped, the color order was not set to `NEO_GRB`.

The single-wire protocol distinguishes 0 and 1 by the duration of the HIGH logic level. After a frame is sent, the signal must remain LOW for the data to be latched and displayed. The instantaneous current draw of the LEDs can vary considerably; a filter capacitor connected across the power supply can reduce voltage fluctuations. A small resistor in series with the data wire can help suppress reflections when the wire is too long.
## Wiring instructions

Disconnect the power before wiring.

| Module pin | Arduino Uno R3 pin | Description |
| :---: | :---: | --- |
| S | 6 | Signal line; color data for all four LEDs is sent here |
| V | 5V | Positive power supply |
| G | GND | Negative power supply |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p04_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

## Example sketch

The three effects are joined into one loop: each of the four LEDs displays a different color → all four change color together → a single LED runs in sequence. The stage name is printed to the serial port whenever an effect begins.

```cpp
/*
 * File name: WS2812 RGB LED
 * Function: Four WS2812 RGB LEDs show color effects
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Adafruit_NeoPixel.h>

#define PIN       6
#define NUMPIXELS 4              // 4 LEDs on the module

Adafruit_NeoPixel pixels(NUMPIXELS, PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  Serial.begin(115200); // Open serial at 115200 baud
  pixels.begin();
  pixels.setBrightness(80);    // Four LEDs together draw high current, dim them first
  pixels.show();
}

void loop() {
  // 1. Each of the four LEDs shows one color: red, green, blue, white
  Serial.println("4 colors: R G B W");
  pixels.setPixelColor(0, pixels.Color(255, 0, 0));
  pixels.setPixelColor(1, pixels.Color(0, 255, 0));
  pixels.setPixelColor(2, pixels.Color(0, 0, 255));
  pixels.setPixelColor(3, pixels.Color(255, 255, 255));
  pixels.show();
  delay(2000);

  // 2. All four LEDs turn red, green, and blue together
  Serial.println("All RED");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(255, 0, 0));
  }
  pixels.show();
  delay(1000);

  Serial.println("All GREEN");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(0, 255, 0));
  }
  pixels.show();
  delay(1000);

  Serial.println("All BLUE");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(0, 0, 255));
  }
  pixels.show();
  delay(1000);

  // 3. Chasing: only one LED on at a time, two loops
  Serial.println("Chasing");
  for (int k = 0; k < 8; k++) {
    pixels.clear();
    pixels.setPixelColor(k % NUMPIXELS, pixels.Color(0, 180, 255));
    pixels.show();
    delay(150);
  }
}
```

## Code explanation

**1. Three lines of parameters**

```cpp
#define PIN       6
#define NUMPIXELS 4
Adafruit_NeoPixel pixels(NUMPIXELS, PIN, NEO_GRB + NEO_KHZ800);
```

- `PIN 6`: The pin connected to the signal wire; if the wiring changes, change this accordingly.
- `NUMPIXELS 4`: Enter the number of LEDs; if set to 1, only the 1st LED lights up.
- `NEO_GRB`: The internal order of the 6812 is green-red-blue; if specified incorrectly, red and blue are swapped.

**2. Light LEDs by index**

```cpp
pixels.setPixelColor(3, pixels.Color(255, 255, 255));   // LED 3 set to white
```

The first parameter is the index (0–3), and the second is the color. Four lines make each of the four LEDs display a different color; finally, `show()` sends them all at once.

**3. Use a for loop to make all four LEDs the same color**

```cpp
for (int i = 0; i < NUMPIXELS; i++) {
  pixels.setPixelColor(i, pixels.Color(255, 0, 0));
}
pixels.show();
```

`i` counts from 0 to 3, matching the indices of the four LEDs. The loop only changes the data in memory; after all four writes are complete, `show()` makes all four switch at the same time. If you put `show()` inside the loop, you will see the LEDs light up one by one.

**4. `clear()` and `k % NUMPIXELS`**

```cpp
pixels.clear();
pixels.setPixelColor(k % NUMPIXELS, pixels.Color(0, 180, 255));
```

`clear()` turns off all four LEDs (and only changes the data in memory); then, light one LED, leaving just a single illuminated point. `k` counts from 0 to 7, and `k % 4` makes it repeat 0, 1, 2, 3, 0, 1, 2, 3, so the illuminated point circles around twice.

**5. Serial prompts**

`setup()` in `Serial.begin(115200)` opens the serial port; before each effect starts, `loop()` uses `Serial.println(...)` to print the stage name: `4 colors: R G B W`, `All RED`, `All GREEN`, `All BLUE`, `Chasing`, making it easy to identify the current stage in the Serial Monitor.

## Expected results

![Experimental result](../media/p04_result.gif)

*Figure: Actual results while the program is running (animated image)*

1. The four LEDs are red, green, blue, and white, respectively; wait 2 seconds.
2. All four LEDs turn red together, then green, then blue, waiting 1 second for each color.
3. A blue-and-white illuminated point lights the four LEDs in sequence, circles around twice, and then returns to the beginning.

Open the Serial Monitor at the same time (baud rate 115200). You will see `4 colors: R G B W`, `All RED`, `All GREEN`, `All BLUE`, `Chasing` in sequence, corresponding one-to-one with the lighting stages.

All four LEDs light during each phase. If only one lights up, `NUMPIXELS` was set to 1; if red and blue are swapped, the color order was not set to `NEO_GRB`.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p04_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: Only the 1st LED lights up, and the remaining 3 are completely dark**
Cause: `NUMPIXELS` was set to 1.
Solution: Change it to `4` and upload the sketch again.

**Problem: Red and blue are swapped**
Cause: The color order is not set to GRB.
Solution: Change the initialization back to `NEO_GRB + NEO_KHZ800`.

**Problem: The LEDs flicker when all four are lit, or the controller board restarts**
Cause: The 5V supply is insufficient, or the supply voltage drops momentarily; this is most noticeable when all LEDs are white.
Solution: First, reduce the brightness to 50–80; if the board still resets, follow the conditional recommendation in “Specifications” to connect a 1000 µF capacitor between V and G (positive lead to V, negative lead to G), place a 300–500 Ω resistor in series with the S line, or power the LED board separately and connect its ground to the controller board ground.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G.
