# Project 15: Photoresistor Module

## Overview

Human eyes cannot accurately judge whether it is dark. The resistance of a photoresistor changes with the light intensity: the darker it is, the higher the resistance. In this project, it forms a voltage divider with a fixed resistor; the analog value is read and printed to the serial port, and a small light is turned on when the value is below the threshold. The voltage divider translates changes in resistance into changes in voltage, and the analog pin reads a continuous measure of the ambient light level.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Photoresistor module](../media/KS6026.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Photoresistor module ×1 |

**Component description**: The main controller board is the controller board (Arduino Uno); this project primarily uses the photoresistor module. Supply power using the verified USB Type-B cable power supply arrangement; no additional external power supply is required. (Male-to-female jumper wire)

A quick reminder: Count the jumper wires. This project uses 3 in total. It’s best to use different colors so you can tell which one is for the signal, which one is for power, and which one is for ground.

## Getting to know the component

![Pinout diagram](../media/KS6026_pinout.png)

**What does the photoresistor module look like?** It is a small blue or black board with a winding brown pattern on the front that looks like a “snake-shaped maze.” That pattern is a tiny photoresistor. There is usually a small chip and several surface-mount components beside it; they convert changes in light into electrical signals that the controller board can understand.

**What are the three pins?**

| Pin label | Full name | Function | Plain-language explanation |
| --- | --- | --- | --- |
| S | Signal | Signal output | Tells the controller board “how bright it is right now”; connects to A0 in this project |
| V | VCC | Positive power supply terminal | Supplies power to the module; connects to 5V on the controller board |
| G | GND | Power supply ground | The return path for current; connects to GND on the controller board |

The S, V, and G markings on the module are the actual labels printed on the board. Follow the labels on the board when wiring; do not reinterpret them as “positive” and “negative,” or you may connect them incorrectly. We use “long leg positive, short leg negative” only for components with clearly defined positive and negative terminals, such as a standalone LED or a battery.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Analog |
| Photosensitive component | Photoresistor (GL5528 type) |
| Output characteristics | The stronger the light, the lower the output voltage (voltage divider) |
## How it works

The resistance of a photoresistor (LDR) changes with the light intensity: the stronger the light, the more charge carriers are generated in the internal semiconductor and the lower the resistance; the weaker the light, the higher the resistance.

The module connects it and a fixed resistor into a voltage divider circuit, converting changes in resistance into changes in voltage.

The controller board reads this voltage through an analog pin to determine whether the environment is bright or dark.

When wiring, connect V to power, G to ground, and S to an analog input.

Because the output is a continuously varying analog value, you can set any threshold, making it more flexible than a light-sensitive switch that only uses HIGH and LOW logic levels.

![Schematic](../media/p15_schematic.gif)

The image above shows the pin positions of the photoresistor module. Identify the three letter labels on the board to avoid confusion when wiring it later.

The readings are strongly affected by ambient light and the installation angle. Before making threshold comparisons, first measure and record reference values for both bright and dark conditions.

The voltage divider converts resistance changes into voltage: if the LDR is connected to Vcc and the fixed resistor to ground, the LDR’s resistance decreases as illumination increases, raising the signal-pin voltage; swapping their positions reverses the direction of change, so the program threshold must also be adjusted accordingly. The LDR responds relatively slowly and is affected by temperature, making it suitable for detecting ambient brightness but not for measuring light intensity precisely; when installing it, avoid covering the photosensitive surface with the housing or your fingers. Before wiring, first confirm that V is power, G is ground, and S is the signal, to avoid reverse connection.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) on the photoresistor module | A0 | Sends a voltage representing “how bright it is” to analog input A0. Read it in the sketch with analogRead(A0). |
| V (positive power) on the photoresistor module | 5V | Powers the module so it can operate. |
| G (ground) on the photoresistor module | GND | The return path for current. If it is not connected, readings may jump around or there may be no response at all. |

![Wiring diagram](../media/p15_wiring.png)

## Example sketch

This sketch does three things: it continuously reads the photoresistor module and prints the values to the Serial Monitor; when the reading is below the threshold (that is, when the light gets brighter), it turns on the onboard LED; when the reading rises above the threshold, the LED turns off automatically.

```cpp
/*
 * File name: Photoresistor
 * Function: Photoresistor turns the LED on when reading is below 600
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int lightPin = A0; // Photoresistor module S pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 600; // Light threshold: LED on below 600, off above 600, adjustable

int lightValue = 0; // Store each reading

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.println("Light sensor ready!");
}

void loop() {
 lightValue = analogRead(lightPin); // Read a value from 0 to 1023

 Serial.print("Light value: ");
 Serial.println(lightValue);

 digitalWrite(ledPin, lightValue < threshold);

 delay(200); // Read every 0.2 s for a more stable display
}
```

Upload instructions: Connect the controller board using a USB Type-B cable, select the correct board type and port in the software, then click the upload button and wait for the “Upload successful” message.

## Code explanation

**1. Variables**

```cpp
const int lightPin = A0;
const int ledPin = 13;
const int threshold = 600;
```
Fixed values are grouped at the top. If you move the sensor to A1, change only the `lightPin` line; `const` prevents it from being accidentally overwritten later. `threshold = 600` is the light/dark boundary: with the Uno’s default AVcc reference and a nominal 5V, it corresponds to about 2.9V (600 × 5.0 / 1024, about 4.88mV per step). This is only a nominal estimate; errors in the actual AVcc reference voltage affect the conversion, so calibrate the final threshold in the actual environment: if the reading is already close to 600 in bright light, lower it; if it only reaches 500 when you cover the sensor with your hand, raise it.

**2. `setup()`**

```cpp
Serial.begin(115200);
pinMode(ledPin, OUTPUT);
```
Executed only once at startup or reset. The serial speed of 115200 must match the Serial Monitor, otherwise the output will be garbled; pin 13 must be set as an output, otherwise `digitalWrite` may not work as expected.

**3. Reading and printing**

```cpp
lightValue = analogRead(lightPin);
Serial.print("Light value: ");
Serial.println(lightValue);
```
`analogRead()` measures the voltage at A0 and returns an integer from 0 to 1023. The global variable `lightValue` was already declared above, so assign to it directly here without writing `int`. If you write `int lightValue = analogRead(lightPin);` again inside `loop()`, you are not assigning a value to the global variable; instead, you are creating a new local variable that is valid only within this `loop()`, and it **shadows** the global variable with the same name. The local sampled value is therefore used for printing and checking later in this cycle, so the display will not “always show 0”; however, the global variable remains at its original value of 0, and the local variable ceases to exist when this `loop()` ends, so other places that depend on the global variable will still read its old value. To update global state, assign to the variable directly rather than declaring it again. `print()` does not start a new line, while `println()` does; together they produce one line of output.

**4. Checking and lighting the LED**

```cpp
digitalWrite(ledPin, lightValue < threshold);
```
If the reading is below the threshold (the light gets brighter), the onboard LED turns on; when the reading rises above the threshold, it turns off. If you find that “the LED turns on when I block the sensor with my hand,” the module’s reading direction is reversed; just change `<` to `>`.

**5. `delay(200)`**

```cpp
delay(200);
```
Wait 200 milliseconds. This is the **refresh interval (refresh rate)**, so the sensor is read about 5 times per second. Without a delay, the Serial Monitor will fill up rapidly, making the output difficult to observe. Change it to 50 for faster refresh and a quicker response, or to 500 for slower refresh and more readable serial output. Note: `delay()` only reduces the reading frequency; it is not filtering or debouncing, and it cannot eliminate flicker in the ambient light itself. For stable switching between light and dark, average several consecutive readings, or add a hysteresis range and confirm the result across consecutive samples.

## Expected results

![Experimental result](../media/p15_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the sketch uploads successfully, open the Serial Monitor and set the baud rate to **115200**.

You should see a screen like this:

1. **When powered on**, the Serial Monitor first displays `Light sensor ready!`, indicating that the controller board has started up and is ready.
2. **Then, every 0.2 seconds**, it prints a line of `Light value: xxx`; the number changes with the light level (the exact value depends on the brightness of your room, so there is no need to compare it with anyone else's). In the screenshot, the reading with light present is between 418 and 485, as shown in `Light value: 432` and `Light value: 418`.
3. **Completely cover the light-sensitive window on the module with your palm**. The number will increase noticeably, jumping above 800 (measured values in the screenshot: 864, 873, 831); because it exceeds the threshold of 600, the onboard LED will **turn off**.
4. **Move your palm away**. The number will fall below 600, and the LED will immediately **turn on**.
5. Turn off the room lights and shine only a desk lamp on the module. You will find that the number changes continuously with the distance from the light source—the farther your hand is from the module, the larger the number. This clearly demonstrates that “the weaker the light, the higher the reading.”

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p15_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor always shows 0, and covering the light-sensitive window makes no difference**
Cause: The S pin is not actually connected to A0.
Solution: Disconnect power and reconnect the S wire (A0).

**Problem: The LED is either always on or always off, and does not respond to being covered**
Cause: This is usually because the threshold is not set appropriately.
Solution: Record the readings in bright and dark conditions.

**Problem: The numbers in the Serial Monitor fluctuate wildly, and the LED flickers on and off**
Cause: Artificial light sources such as fluorescent lights and screens flicker rapidly, causing the readings to cross back and forth over the threshold.
Solution: Increasing `delay(200)` (for example, to 500) only slows the refresh interval and makes the Serial Monitor easier to read; it cannot filter out flickering. To keep the LED state stable, average multiple readings or add a hysteresis range to the threshold (for example, turn on only below 450 and turn off only above 550).

Safety tip: Disconnect power before wiring; never connect 5V directly to GND; follow the silkscreen labels and do not reverse the connections.
