# Project 09: 4-digit display module

## Overview

The 4-digit seven-segment display module comes with a TM1650 driver chip and needs only two signal wires. In this project, it starts at 0000 and increments by 1 every second, resetting to zero after reaching 9999. The TM1650 uses dynamic scanning: it rapidly lights up the four digits in turn, relying on persistence of vision to make them appear to be lit simultaneously. The chip also stores a segment-code table, so the program only sends numbers, and the chip looks up the segment codes. This project uses the TM1650 library to control the display, allowing numbers to be displayed with just a few lines of code.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![4-digit seven-segment display module](../media/KS6060.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×4 | USB Type-B cable ×1 | 4-digit seven-segment display module ×1 |

**Component description**: The main controller board is the controller board (Arduino Uno); this project primarily uses the 4-digit seven-segment display module. Supply power using the verified USB Type-B cable power supply setup; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

In this project, we encounter the **4-digit seven-segment display module (TM1650)** for the first time. First, hold it in your hand and look it over.

![Pinout diagram](../media/KS6060_pinout.png)

- **Front**: There are 4 side-by-side digit positions in a rectangular figure-eight shape. Each digit position consists of 7 slender light segments and a decimal point. These digits are actually a row of small LEDs hidden beneath a dark plastic housing.
- **Back**: There is a small black chip, model **TM1650**. It splits the digits into segments and lights up the 4 digit positions in turn. You do not need to handle these tasks yourself; you only need to tell it “which number to display”.
- **Pins**: A row of 4 pins extends from the edge of the module, with silkscreen labels in the order **CLK, DIO, V, G**. Note that the silkscreen only says **V** and **G** (not VCC and GND). V is the positive power supply pin, and G is ground; CLK and DIO are the two signal lines.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | 4-digit display module (TM1650) |
| Operating voltage | DC 5 V |
| Control signal | 2-wire serial (module silkscreen CLK / DIO, corresponding to Uno A5/SCL, A4/SDA) |
| Number of digits | 4-digit 7-segment, multiplexed scanning |
| Driver chip | TM1650 |
| Operating temperature | 0 ℃ ~ +50 ℃ |
| Module dimensions | Approximately 45 × 21 × 10 mm |

The driver chip is TM1650 and communicates over 2 wires; it is **not a 74HC595**. You must use a dedicated TM1650 library. Use the module silkscreen labels **CLK / DIO** as the primary names when wiring: **CLK → Uno A5 (SCL)**, **DIO → Uno A4 (SDA)**; SCL/SDA are hardware I2C function aliases on the Uno side, not the module’s silkscreen labels.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The module uses a dedicated driver chip and multiplexed scanning: it rapidly lights the 1st, 2nd, 3rd, and 4th digits in sequence, cycling hundreds of times per second.

TM1650 uses hardware I2C: two wires from the controller board, A5 (SCL) and A4 (SDA) (corresponding to the module’s CLK and DIO). The chip has display registers internally; the program simply writes the content to be displayed to them.

The TM1650 library packages these low-level operations into simple functions such as `init()` and `displayString()`; the program does not need to calculate the segment codes itself.

The diagram below shows the three things described above together: how the seven segments form characters, how the 4 digits light in turn, and how the two signal wires transmit data.

The diagram shows only the general principle; use the main text of this project for the chip model and pin assignments.

![4-digit display working principle](../media/p09_schematic.png)

The 4-digit seven-segment display module comes with a TM1650 driver chip and needs only two signal wires. In this project, it starts at 0000 and increments by 1 every second, resetting to zero after reaching 9999. The TM1650 uses dynamic scanning: it rapidly lights up the four digits in turn, relying on persistence of vision to make them appear to be lit simultaneously. The chip also stores a segment-code table, so the program only sends numbers, and the chip looks up the segment codes. This project uses the TM1650 library to control the display, allowing numbers to be displayed with just a few lines of code.

The numbers **automatically and evenly increase**. If one segment does not light (for example, the “8” is missing a horizontal segment), the module itself is the problem; if the display is completely dark, first check the power supply and wiring as described in the next section.
## Wiring instructions

Disconnect USB and all other power sources before wiring or changing the wiring. Before powering on, check against the module silkscreen and the course wiring instructions. Working with the power disconnected reduces the risk of hot-plugging, but powering up again with incorrect wiring may still damage components.

TM1650 uses hardware I2C, so the **signal lines must be connected to A4 and A5**; do not connect them to ordinary digital pins or swap them.

| Component pin (in physical order) | Connect to controller board | Description |
| --- | --- | --- |
| CLK | A5 (SCL) | Clock line; connect to Uno A5 (the hardware I2C SCL function pin) |
| DIO | A4 (SDA) | Data line; connect to Uno A4 (the hardware I2C SDA function pin) |
| V | 5V | Positive power terminal; the silkscreen only says V; connect to the hole marked 5V on the controller board |
| G | GND | Ground; the silkscreen only says G; connect to the hole marked GND. If not connected, the entire module will remain dark |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p09_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring key points:** CLK→A5 and DIO→A4 are fixed hardware I2C pins and cannot be connected to other digital pins; connect V to 5V, not 3.3V.

## Example sketch

This program makes the 4-digit display count from 0000 to 9999, increasing by 1 every second, and prints the current number to the serial port at the same time.

```cpp
/*
 * File name: TM1650 4-Digit Display
 * Function: 4-digit display counts from 0000 to 9999
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Wiring: module CLK to A5, DIO to A4; V to 5V, G to GND
// Note: this library uses hardware I2C; CLK is A5, DIO is A4; do not use ordinary digital pins

#include <Wire.h>
#include <TM1650.h>

TM1650 display;  // 4-digit display

void setup() {
  Serial.begin(115200);         // Open serial at 115200 baud
  Wire.begin();                 // Start hardware I2C: A5=CLK, A4=DIO
  display.init();               // Clear the screen and turn the display on
  display.setBrightness(7);     // Brightness 0-7, 7 is the brightest
}

void loop() {
  for (int n = 0; n <= 9999; n++) {
    char buf[5];
    sprintf(buf, "%04d", n);    // Pad to 4 digits: 0000 to 9999
    display.displayString(buf);
    Serial.println(buf);        // Print the same count on serial
    delay(1000);
  }
}
```

## Code explanation

**1. Include the library**

```cpp
#include <Wire.h>
#include <TM1650.h>
```

`Wire.h` is the hardware I2C library included with the Arduino AVR core, and `TM1650.h` is the TM1650 driver library (author: Anatoli Arkhipenko, verified version 1.1.0). Both are required; compilation will fail if either is missing. For the TM1650 Library Manager search name, installation entry, and version verification, see “3.2 Required Libraries”.

**2. Create the display object**

```cpp
TM1650 display;
```

Create a 4-digit seven-segment display object named `display`. All display operations below are performed through it.

**3. setup(): Start the display**

```cpp
Serial.begin(115200);         // Open serial at 115200 baud
Wire.begin();                 // Start hardware I2C: A5=CLK, A4=DIO
display.init();               // Clear the screen and turn the display on
display.setBrightness(7);     // Brightness 0-7, 7 is the brightest
```

- `Serial.begin(115200)` opens the Serial port and sets the baud rate to 115200.
- `Wire.begin()` starts hardware I2C, using pins A4 and A5.
- `display.init()` clears the display and turns it on.
- `display.setBrightness(7)` sets the brightness, from 0 to 7; the higher the number, the brighter the display.

**4. loop(): Display 0000 to 9999**

```cpp
for (int n = 0; n <= 9999; n++) {
  char buf[5];
  sprintf(buf, "%04d", n);
  display.displayString(buf);
  Serial.println(buf);
  delay(1000);
}
```

`sprintf(buf, "%04d", n)` converts the number `n` to a string and pads it with zeros to 4 digits: 0 becomes `0000`, 42 becomes `0042`, and 1234 becomes `1234`. `displayString(buf)` sends these 4 characters to the display, and `Serial.println(buf)` prints the same number to the Serial port. Set the Serial Monitor to 115200 to see the same numbers as on the screen. `delay(1000)` determines how quickly the number changes: set it to 200 for stopwatch-like speed, or 2000 for one increment every two seconds.

## Expected results

![Experimental result](../media/p09_result.gif)

*Figure: Actual results while the program is running (animated image)*

1. The screen may flash briefly at power-on, then will stably display **0000**.
2. It increments every second: 0001, 0002, 0003… All four digits stay lit, with uniform brightness.
3. After reaching **9999**, it returns to **0000** and starts over.

Open the Serial Monitor (baud rate 115200). Each time the number on the screen changes, the Serial port prints the same number on a line (`0000`, `0001`…), cycling along with the display.

The numbers **automatically and steadily increase**. If one segment does not light (for example, one bar is missing from “8”), the module itself is the problem; if the display is completely dark, first check the power supply and wiring as described in the next section.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p09_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The seven-segment display is completely dark; none of the digits light up**
Cause: The most common cause is a power supply problem—the V and G wires may be reversed or plugged into the wrong header sockets.
Solution: With the power off, check **CLK → A5, DIO → A4, V → 5V, G → GND**.

**Problem: Compilation error says TM1650.h cannot be found**
Cause: The driver library is not installed.
Solution: Search for `TM1650` in the Library Manager and confirm the author is Anatoli Arkhipenko (verified version 1.1.0). See “3.2 Required Libraries” for details.

**Problem: The screen displays garbled characters or changing digits, or only a few segments light up erratically**
Cause: A signal wire is making poor contact, or the power supply is unstable.
Solution: With the power off, unplug and reconnect all four wires.

Safety tip: Turn off the power before plugging or unplugging; do not reverse V and G; do not connect an external power supply or apply more than 5V.
