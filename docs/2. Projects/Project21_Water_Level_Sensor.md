# Project 21: Water Level Sensor

## Overview

There is a row of exposed comb-shaped electrodes. At different water levels, different numbers of electrodes are shorted by the water. The water level sensor converts the immersion depth into resistance and then into voltage. In this project, it takes and prints a reading every 0.5 seconds, and turns on an LED and indicates low water when the reading is below the threshold. Insert the comb vertically into clean water, and the reading will rise step by step. Pull it out, and the reading will fall step by step. The changes are in steps because each additional layer of submerged electrodes connects one more path.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Water level sensor](../media/KS0048.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Water level sensor ×1 |

Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed.

Only three wires are needed for the connections. The module side has male pins (individual protruding pins), while the controller board side has female headers (rows of small holes), so use male-to-female jumper wires: fit the female ends over the module pins and insert the male pins into the holes in the controller board’s female headers.

Also prepare a small cup of clean water and an empty cup for the experiment of raising and lowering the water level. The side of the sensor that is not waterproof (the side with components and traces) must not touch the water.

## Getting to know the component

 The water level sensor is a small circuit board. At one end, a long extension has a row of parallel, unconnected thin metal lines, like a small comb. The end near the pins is its “brain”: several surface-mount components and a three-pin connector.

The three pins are:

- **S (Signal)**: The module sends a voltage from this pin corresponding to the water level;
- **V (VCC, power)**: Supplies power to the module; this project connects it to 5V;
- **G (GND, ground)**: The current’s return path to the controller board; it must be connected.

![Pinout diagram](../media/KS0048_pinout.png)

In the previous projects, we have repeatedly used the controller board, jumper wires, and USB Type-B cable, and have also become familiar with the onboard LED. We will not explain them again here and will focus directly on the water level sensor.

(Identify the letters, not the positions)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Water level sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | < 20 mA |
| Control signal | Analog |
| Sensing area dimensions | 40 × 16 mm |
| Operating temperature | 10 ℃ ~ 30 ℃ |
| Operating humidity | 10 % – 90 %RH (non-condensing) |

Water level is determined by the conductivity between the plates; readings may drift depending on the water’s conductivity. Do not leave it immersed for long periods.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The water level sensor uses the electrical conductivity of water: a row of exposed electrodes is printed on the board, and as the water reaches each level, it conducts the corresponding electrodes.

The deeper it is immersed in water, the more electrodes are shorted, and the lower the output resistance.

The three-pin module shown here (S / V / G) has only one analog output wire, S, whose voltage changes with the water level. The example sketch only reads the analog value after S is connected to A0; it does not connect to or read a digital output. If your module is another model with a D / DO digital output, wire it and refer to its documentation separately; do not apply that information to this three-pin module.

The controller board can determine the current water level by reading the analog value.

![Schematic](../media/KS0048-1.gif)

![Schematic](../media/KS0048-2.png)

There is a row of exposed comb-shaped electrodes. At different water levels, different numbers of electrodes are shorted by the water. The water level sensor converts the immersion depth into resistance and then into voltage. In this project, it takes and prints a reading every 0.5 seconds, and turns on an LED and indicates low water when the reading is below the threshold. Insert the comb vertically into clean water, and the reading will rise step by step. Pull it out, and the reading will fall step by step. The changes are in steps because each additional layer of submerged electrodes connects one more path.

The Serial Monitor can stably print numbers, the numbers change noticeably with the water level, and the light’s state changes along with the values.
## Wiring instructions

Disconnect USB and all other power sources before wiring or changing the wiring. Before powering on, check against the module silkscreen and the course wiring instructions. Working with the power disconnected reduces the risk of hot-plugging, but powering up again with incorrect wiring may still damage components.

The idea is simple: power the module (connect V to 5V and G to GND), then connect the signal pin S to A0, which can read voltage. Connect the three wires one-to-one; do not mix up their order.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | A0 | Outputs a voltage that varies with the water level; must be connected to an analog input pin beginning with A |
| V (power) | 5V | Supplies power to the module; this project uses 5V |
| G (ground) | GND | Shares a common ground with the controller board to complete the circuit |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p21_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring note:** Keep the probe dry before powering on.

## Example sketch

This program reads the water level every half a second and prints the value to the Serial Monitor. When the reading falls below the threshold we set, it turns on the onboard LED to indicate that “the water level is too low.”

```cpp
/*
 * File name: Water Level Sensor
 * Function: Water level sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int waterPin = A0; // Water level sensor signal pin
const int ledPin = 13; // Onboard LED
const int dryThreshold = 300; // Dry threshold, adjust according to measurement

void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
 Serial.println("Water Level Sensor Ready");
}

void loop() {
 int level = analogRead(waterPin); // Read the water level voltage, 0-1023

 Serial.print("Water level: ");
 Serial.println(level);

 if (level < dryThreshold) {
 digitalWrite(ledPin, HIGH);
 Serial.println("Low water! Please add water.");
 } else {
 digitalWrite(ledPin, LOW);
 }

 delay(500);
}
```

Copy this code and upload it to the controller board. After the upload is successful, open the Serial Monitor and set the baud rate to 115200 to view the data.

## Code explanation

This program implements the core functionality of the water level sensor. Let’s look at it block by block:

**1. Code analysis**

```cpp
const int waterPin = A0;
const int ledPin = 13;
const int dryThreshold = 300;
```

*   The three constants at the top collect the “numbers that are likely to change” in one place. `waterPin` uses A0 instead of writing 0 directly because the module is connected to the analog pin A0; `ledPin` uses 13, which is the board’s built-in LED, so you can see the indicator without any extra wiring; `dryThreshold` is the cutoff for deciding that “the water level is too low,” with 300 as a starting point. If you change the wiring or the threshold later, you only need to edit these three lines instead of searching for numbers throughout the code.

**2. Code explanation**

```cpp
void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
}
```

*   setup() is the part that runs only once after the controller board is powered on or reset, and is used for initialization. Serial.begin(115200) opens the serial port and sets the speed to 115200 bits per second, so the monitor must also be set to 115200. pinMode(ledPin, OUTPUT) tells the controller board that pin 13 is for “output” and will drive the small LED. If you omit this line, the LED may not light or its brightness may be odd. Serial.println("Water Level Sensor Ready") simply prints a startup message to confirm that the serial connection is working.

**3. Code explanation**

```cpp
int level = analogRead(waterPin);
```

*   This is the core of the code. analogRead translates the voltage on A0 into an integer from 0 to 1023 and stores it in the variable level. The higher the water level, the higher the voltage sent by the module, and level is usually higher as well. You can think of this line as “holding up a thermometer to check the scale”; each execution is a new measurement.

**4. Code explanation**

```cpp
if (level < dryThreshold) {
 digitalWrite(ledPin, HIGH);
} else {
 digitalWrite(ledPin, LOW);
}
```

*   if means “if … then …”. When level is less than 300, the water is considered too low, so digitalWrite(ledPin, HIGH) sets pin 13 to a HIGH logic level and the LED lights up; otherwise, LOW turns it off. Note that HIGH and LOW are the only two states, which is a feature of digital output. Change 300 to 500 and the LED will light earlier (making it easier to trigger the warning); change it to 100 and it will be harder for the LED to light, with a warning only when the water is nearly gone.

**5. Code explanation**

```cpp
delay(500);
```

*   Make the program pause for 500 milliseconds before starting the next cycle. Without this line, it would print thousands of numbers per second, and the screen would scroll too quickly to read; with it, it prints twice per second, which is just right for observation. Change it to 1000 for once per second, or to 100 for faster but more “jumpy” updates.

*   The final combination of Serial.print and Serial.println outputs text and numbers together on one line: print does not start a new line, while println starts a new line at the end, so each reading neatly takes up one line.

## Expected results

After the upload succeeds, the Serial Monitor (baud rate 115200) will first display `Water Level Sensor Ready`.

Then it prints `Water level: value` every 0.5 seconds. When the sensor is in the air and the comb-shaped traces are completely dry, the reading is generally close to 0; slowly insert the comb-shaped traces vertically into clean water, and the reading will rise step by step as the immersion depth increases. In the screenshot, the readings are 99, 128, 141, 149, 165, 169, and 175 in sequence.

When the reading is below 300, the onboard LED lights up, and an additional line `Low water! Please add water.` appears (in the screenshot, this line follows every reading); when the reading returns to above 300, the LED turns off and the message no longer appears.

The Serial Monitor consistently prints numbers, the numbers change noticeably with the water level, and the LED state changes according to the value.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p21_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No numbers appear in the Serial Monitor, or all you see are garbled characters or symbols**
Cause: The most common reason is that the baud rate does not match—the code specifies 115200.
Solution: Set the monitor to 115200.

**Problem: The reading is always 0, or barely changes even when inserted into water**
Cause: S is not connected to A0 (for example, it was connected to a digital pin), or V and G are connected to the wrong positions.
Solution: Disconnect the power and check S→A0, V→5V, G→GND.

**Problem: The LED stays on all the time, or never lights up**
Cause: The threshold of 300 is not suitable for the module you have.
Solution: Record the readings when dry (such as 20) and when half-submerged (such as 400).

Safety tip: Use only 5V low voltage and keep away from hot water and mains electricity; only let the comb-shaped traces touch the water—do not immerse the entire board.
