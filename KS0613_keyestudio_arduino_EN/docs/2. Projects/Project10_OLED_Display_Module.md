# Project 10: OLED Display Module

## Overview

A seven-segment display can only display numbers, while an OLED can display text. In this project, the screen displays “Hello Keyes!” and a count that increments by 1 every 0.5 seconds and resets to zero after reaching 999.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![OLED display module](../media/MD0807.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×4 | USB Type-B cable ×1 | OLED display module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the OLED display module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

> Note: The controller board, jumper wires, and USB Type-B cable have already been used many times in the previous projects, so they will not be introduced again in this project. Let’s get started.

## Getting to know the component

There is only one new friend in this project—the OLED display module (SSD1306). Let’s take a closer look at it.

**The image above shows the actual OLED module used in this project.** On the front is a small black glass screen, and beneath the screen are 4 metal male pins. These are where we connect the wires.

![Pinout diagram](../media/MD0807_pinout.png)

- GND: Ground, the circuit’s “return path.” It must be connected to the controller board’s ground so that current can form a loop.- VCC: The positive power supply, which powers the module. This module supports 3.3V to 5V, so we can connect it directly to the controller board’s 5V.- SCL: Clock line (Serial Clock), which “keeps the beat” and tells the other device when to read data.- SDA: Data line (Serial Data), the wire that actually carries information. A special reminder: GND corresponds to the G printed on the actual module, and VCC corresponds to the V printed on it. SCL and SDA are the two communication lines, not power lines.

| Parameter | Value |
| --- | --- |
| Module model | OLED display module |
| Operating voltage | DC 3.3–5 V |
| Control signal | I2C (SDA / SCL) |
| Resolution | 128 × 64 pixels |
| Display color | Monochrome (blue) |
| Screen size | 0.96 inches |
| Driver IC | SSD1306 |

The I2C address is usually 0x3C (occasionally 0x3D); connect the power supply to 3.3 V or 5 V. Do not exceed the voltage limit.

## How it works

Each pixel of an OLED (organic light-emitting diode) is made up of a cathode, a light-emitting layer, a conductive layer, and an anode.

When forward voltage is applied, holes injected by the anode recombine with electrons injected by the cathode in the light-emitting layer, producing light directly without requiring a backlight.

The process shown in the image, in which holes and electrons combine to emit light, illustrates that each pixel lights up independently. Therefore, black pixels can be completely off, providing high contrast, a wide viewing angle, and low power consumption.

The module uses the I2C bus and communicates using only the two lines SDA and SCL. The controller board sends the characters and data to be displayed to the driver chip, which lights the corresponding pixels.

![Schematic](../media/MD0807.gif)

A seven-segment display can only display numbers, while an OLED can display text. In this project, the screen displays “Hello Keyes!” and a count that increments by 1 every 0.5 seconds and resets to zero after reaching 999.

If the screen is completely black but the back of the module feels slightly warm, or if clearly less than half of the content is displayed, first unplug the USB cable to cut the power, then check the wiring again, especially GND and the SCL/SDA lines.

I2C uses SCL to provide the clock and SDA to transmit data. The controller board addresses the screen, usually at 0x3C. The SSD1306 display memory is organized into pages, with 8 rows per page; each bit corresponds to whether a pixel is on or off. The program first writes the character bitmap into the display memory, then sends a refresh command to light the pixels. Clearing the screen means setting the display memory to zero. Refreshing too slowly causes flickering, while refreshing too quickly increases the bus load; refreshing once per frame is sufficient.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| OLED module GND | Controller board GND | Ground; must be connected or the screen will not light up |
| OLED module VCC | Controller board 5V | Power supply; the module supports 3.3~5V |
| OLED module SCL | Controller board SCL (top header) | Clock line; keeps the beat |
| OLED module SDA | Controller board SDA (top header) | Data line; carries the content |

![Wiring diagram](../media/p10_wiring.png)

Wiring tip: The SCL/SDA pins at the top of the board and A5/A4 are on the same I2C bus. Use either set; do not connect both sets at the same time.

## Example sketch

What this sketch does: It writes “Hello Keyes!” in regular-size text at the top of the screen, writes “Count:” in the middle, and displays a number in a large font below. The number increases by 1 every 0.5 seconds, and returns to 0 and starts over after reaching 999; the current count is also printed to the Serial Monitor.

Before getting started, install **Adafruit SSD1306** and **Adafruit GFX Library** (along with the underlying dependency **Adafruit BusIO**). In the Arduino IDE, click the menu “Tools → Manage Libraries,” enter “Adafruit SSD1306” in the search box, find it, and click “Install.” When prompted to install the dependent libraries as well, select “Install all”; `Wire` is included with the Arduino AVR core and does not need to be installed separately. See “3.2 Required Libraries” for the verified versions, authors, and unified installation entry point.

```cpp
/*
 * File name: OLED Display
 * Function: OLED display shows a counter
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_ADDR 0x3C

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

int counter = 0; // The number to display on the screen

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 Wire.begin(); // Start I2C communication

 // Initialize the screen; if it fails, stop here
 if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
 Serial.println("OLED init failed");
 while (true) {
 delay(1000);
 }
 }

 display.clearDisplay();
 display.setTextColor(SSD1306_WHITE);
 display.setTextSize(1);
 display.setCursor(0, 0);
 display.println("Hello Keyes!");
 display.display();
 Serial.println("OLED Ready");
 delay(1000);
}

void loop() {
 display.clearDisplay(); // Clear the previous frame first

 display.setTextSize(1);
 display.setTextColor(SSD1306_WHITE);
 display.setCursor(0, 0);
 display.println("Hello Keyes!");

 display.setTextSize(2);
 display.setCursor(0, 20);
 display.println("Count:");

 display.setTextSize(3);
 display.setCursor(0, 42);
 display.println(counter);

 display.display(); // Push the drawn content to the screen

 Serial.print("Count: ");
 Serial.println(counter);

 counter = (counter + 1) % 1000;
 delay(500);
}
```

## Code explanation

This sketch implements the core functions of the OLED display module. Let’s look at it in sections:

**Part one: Header files and object definitions**

**1. Code analysis**

```cpp
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
```

*   These three lines are “saying hello.” `Wire.h` is the I2C communication library included with Arduino, responsible for transmitting and receiving data over SDA and SCL; `Adafruit_GFX` provides basic drawing functions such as plotting pixels and writing text; `Adafruit_SSD1306` is a specialized library for this screen’s driver chip, translating drawing commands into electrical signals the screen can understand.

**2. Code explanation**

```cpp
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
```

*   This line creates an object called `display`, which you can think of as “giving this screen a name.” The four parameters, in order, are: screen width of 128 pixels, height of 64 pixels, communication using this I2C interface, `Wire`, and no reset pin (writing -1 means it is not connected).

**Part two: Initialization in setup()**

**3. Code explanation**

```cpp
Serial.begin(115200);
Wire.begin();
```

*   Opens the I2C channel. Without this line, none of the communication that follows will work.
*   `Serial.begin(115200);` opens the serial port and sets the baud rate to 115200. After that, it prints `OLED Ready` if initialization succeeds and `OLED init failed` if it fails; it also prints the current count in the loop.

**4. Code explanation**

```cpp
if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
```

*   `display.begin()` actively knocks at address 0x3C and asks, “Are you there?” If the other device responds, it returns true; if there is no response (the wiring is wrong, the power is not connected, or the address is incorrect), it returns false, and the exclamation mark makes it enter the if statement.

**5. Code explanation**

```cpp
while (true) { delay(1000); }
```

*   This line means “get stuck here and never continue.” Why deliberately get stuck? Because there is no point in continuing to run loop when the screen is not communicating. It is better to stop directly; an unlit screen is the clearest indication and makes it easier for you to troubleshoot the wiring.

**Part three: How to draw a frame in loop()**

**6. Code explanation**

```cpp
display.clearDisplay();
```

*   Erases the in-memory canvas to all black. This step is important—if it is not erased, the previously drawn number will overlap with the new one, leaving a jumble of ghost images on the screen.

**7. Code explanation**

```cpp
display.setTextSize(3);
display.setCursor(0, 42);
display.println(counter);
```

*   `setTextSize(3)` enlarges the font to 3 times its normal size (the default character is 6×8 pixels, so at 3 times it is 18×24 pixels). `setCursor(0, 42)` moves the “pen tip” to horizontal pixel 0 and vertical pixel 42 in the upper-left area. Why 42? Because the first two lines of text occupy approximately pixels 0 to 42, so starting the third line at 42 avoids overlap. If you change it to 30, it will crowd “Count:”; you can try it yourself and see the effect.

*   `display.println(counter)` in `counter` is an integer variable and will be automatically converted to text. Change it to `display.println(counter * 2)` to display twice the value.
*   After `display.display()` there is also `Serial.print("Count: "); Serial.println(counter);`, which prints the count displayed on the screen to the serial port at the same time. Set the baud rate to 115200 as well.

**8. Code explanation**

```cpp
counter = (counter + 1) % 1000;
```

*   `%` calculates the remainder. The remainder when any number is divided by 1000 ranges from 0 to 999, so this line makes counter count from 0 to 999, then automatically return to 0, preventing it from growing indefinitely and exceeding the screen width. To make it count to 99, use `% 100`.

**9. Code explanation**

```cpp
delay(500);
```

*   Pause for 0.5 seconds before the next cycle. Change it to `delay(100)` and the numbers will change very quickly; change it to `delay(2000)` and the number will change only once every two seconds.

## Expected results

![Experimental result](../media/p10_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the sketch has been uploaded, you should see the following sequence:

1. **The instant power is turned on**, the screen will briefly light up completely (a self-test performed inside the library), then immediately go black.
2. **About 1 second later**, a line of small text, **“Hello Keyes!”**, appears at the top of the screen.
3. **Right afterward**, medium-sized **“Count:”** appears below, followed by a large **0**.
4. After that, the number changes to 1, 2, 3, 4… every 0.5 seconds, counting upward. After reaching 999, it returns to 0 and continues cycling.

If the screen is completely black but the back of the module feels slightly warm, or if clearly less than half of the content is displayed, first unplug the USB cable to cut the power, then check the wiring again, especially GND and the SCL/SDA lines.

Open the Serial Monitor (baud rate 115200). After initialization succeeds, it will first print `OLED Ready`, then print one line every 0.5 seconds: `Count: 0`, `Count: 1`… These values stay in sync with the large number on the screen. If the screen is completely black and the serial output shows `OLED init failed`, first disconnect the power and check each wire one by one (especially GND and SCL/SDA).

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p10_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The screen does not light up at all after uploading the sketch; it is completely black and nothing is visible**
Cause: GND is not connected or is not securely connected.
Solution: Disconnect the power and check each of the four wires one by one.

**Problem: The screen lights up, but no text appears, or there are only garbled striped lines**
Cause: The I2C address is incorrect.
Solution: Change OLED_ADDR to 0x3D.

**Problem: Compilation reports an error saying Adafruit_SSD1306.h or Adafruit_GFX.h cannot be found**
Cause: The library is not installed.
Solution: Install Adafruit SSD1306 (select Install all to install GFX).

Safety tip: Disconnect the power before wiring to prevent short circuits; do not reverse-connect VCC/GND.
