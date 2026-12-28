# Project 20: Soil Moisture Sensor

## Overview

To decide whether watering is needed, looking at a number is better than feeling the soil. The soil moisture module measures the soil's electrical conductivity using two probes: the wetter the soil, the more ions it contains, and the lower the resistance between the probes.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Soil moisture sensor](../media/KS0049.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Soil moisture sensor ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

- **S**: Signal, the signal pin. Its output voltage changes with soil moisture, so connect it to an analog input on the controller board.
- **V**: VCC, the power pin. It supplies power to the module; connect it to 5V on the controller board.
- **G**: GND, the ground pin. It must be connected to the controller board's ground to complete the circuit.

![Pinout diagram](../media/KS0049_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Soil moisture sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | ≤ 20 mA |
| Control signal | Analog |
| Output voltage | 0 – 2.3 V (about 2.3 V when fully immersed in water; the wetter it is, the higher the voltage) |
| Interface definition | Pin1: S (signal); Pin2: VCC (power); Pin3: GND (ground). |

Prolonged power to the probes causes electrolytic corrosion. It is recommended to power them only at the moment of measurement; readings are affected by soil salinity, so calibration with the actual soil sample is required.

## How it works

The soil moisture sensor uses two probes inserted into the soil, with the soil conducting electricity between them.

The flower in the diagram represents a plant. The two gold probes are inserted into the soil to a certain depth (between Min and Max). The wetter the soil, the better it conducts electricity, and the lower the resistance between the probes; the drier the soil, the higher the resistance.

The module converts changes in resistance into changes in voltage and outputs them from the signal pin.

The controller board can determine how dry or moist the soil is by reading the analog value, and use a threshold to decide whether to water.

Probes left in the soil for a long time will undergo electrochemical corrosion. Remove and clean them when not in use to extend their service life.

![Schematic](../media/KS0049.gif)

When the probes are powered, soil moisture and soluble salts form a conductive path, equivalent to a resistor whose value varies with the moisture content. The module combines it with a fixed resistor to form a voltage divider, then outputs an analog voltage from the S pin. Therefore, readings are also affected by salinity, insertion depth, and soil compaction; different locations in the same plot may give different readings. Prolonged DC power accelerates electrochemical corrosion, so it is recommended to power the probes only while sampling. When first using the sensor, take one measurement in dry soil and one in wet soil to determine the upper and lower limits before setting a threshold. Conductivity varies greatly between soil types, so the same threshold cannot be applied indiscriminately. Keep the probe insertion depth and position as consistent as possible to make readings comparable.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | A0 | Analog input pin; the module converts moisture into a voltage and sends it to the controller board through this pin |
| V (power) | 5V | Supplies power to the module. **Do not connect it to 3.3V or VIN** |
| G (ground) | GND | Must share a common ground with the controller board; otherwise, the circuit will not work and readings will jump around |

![Wiring diagram](../media/p20_wiring.png)

## Example sketch

This sketch does the following: it reads the soil moisture once per second and prints the reading to the Serial Monitor. When the reading falls below the threshold we set, it lights the onboard LED to indicate “time to water.”

```cpp
/*
 * File name: Soil Moisture Sensor
 * Function: Soil moisture sensor with a dry warning LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // Soil moisture module S pin connected to A0
const int ledPin = 13; // Onboard LED
const int dryThreshold = 400; // Dry threshold, adjust according to measurement

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
}

void loop() {
 int moisture = analogRead(sensorPin); // Read the moisture, range 0-1023

 Serial.print("Soil moisture: ");
 Serial.println(moisture);

 digitalWrite(ledPin, moisture < dryThreshold);

 delay(1000); // Wait 1 second before the next measurement
}
```

Copy this entire code into the Arduino IDE, select the correct controller board model and port, and click Upload. After uploading successfully, open the Serial Monitor (the magnifying glass icon in the upper-right corner) and set the baud rate in the lower-right corner to **115200**.

## Code explanation

This sketch implements the core functionality of the soil moisture sensor. Let’s look at it section by section:

**1. Three constants**

```cpp
const int sensorPin = A0;
const int ledPin = 13;
const int dryThreshold = 400;
```

*   We store “which pin it is connected to” and “what the threshold is” in named variables, rather than writing numbers everywhere in the code. The advantage is that if you change the pin later, you only need to edit this line instead of searching through the whole code for that number. `const` means “this value will not be changed later,” like putting a lock on the variable to prevent it from being changed accidentally if the program goes haywire.

*   A0 in `sensorPin = A0` is the printed label on the controller board, not the number 0. Writing `A0` tells the compiler that you want analog input 0.

**2. setup()—preparation work that runs only once**

```cpp
void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
}
```

*   `setup()` runs **only once** after the controller board is powered on or reset, like preparations before opening a shop. `Serial.begin(115200)` opens the serial channel; the 115200 in parentheses is the speed, and it must match the setting selected at the bottom right of the Serial Monitor, or you will see a jumble of garbled characters. `pinMode(ledPin, OUTPUT)` tells the controller board: I want to use pin 13 as an “output” (that is, to drive the small light), not as an “input.”

*   If you write `OUTPUT` as `INPUT`, `digitalWrite` can still change the pin state, but its drive capability is very weak. The onboard light may only glow faintly for a moment. This is a hidden reason why many students find that their “light doesn’t turn on.”

**3. loop()—repeats continuously**

```cpp
int moisture = analogRead(sensorPin);
```

*   The code in `loop()` is executed **over and over in an infinite loop**. This is why the controller board can “keep an eye on” the soil. `analogRead()` has the ADC measure the voltage on A0, returns an integer from 0 to 1023, and stores it in the variable `moisture`. Note that `int` (integer) is used here because the reading is always an integer; it will never be a value like 512.7.

**4. Print to the computer**

```cpp
Serial.print("Soil moisture: ");
Serial.println(moisture);
```

*   `print` prints without starting a new line; `println` prints and then starts a new line. First, we use `print` to output the English prompt `Soil moisture: `, then use `println` to output the number and start a new line. This way, each line in the Serial Monitor is a complete record, for example `Soil moisture: 49`, making it easy to compare changes in the readings. If you want to see them more clearly, you can replace `Serial.println` with `Serial.print` to make the data run together on one line—but then the screen will scroll very quickly.

**5. Checking and lighting the LED**

```cpp
digitalWrite(ledPin, moisture < dryThreshold);
```

*   `digitalWrite(ledPin, moisture < dryThreshold)` first evaluates the comparison expression `moisture < dryThreshold`: when the result is true (`true`, equivalent to `HIGH`), it sets pin 13 HIGH and turns on the onboard light; when false (`false`, equivalent to `LOW`), it sets the pin LOW and turns off the light. In this example, `dryThreshold = 400`, so a reading below 400 is judged to indicate insufficient water, and the light turns on as a reminder to water the plant; when the reading reaches or exceeds 400, the light turns off. The program does not use `if` / `else`; the comparison result is passed directly as the logic level to `digitalWrite()`.

**Here is a key point**: If your actual results are exactly the opposite (the reading is high in dry soil and low in wet soil), you need to change `<` in the expression to `>`. The program will not report an error, but the logic will be reversed, and the light will behave in exactly the opposite way. So, in the Expected results section below, I’ll guide you through measuring both extremes first.

**6. Delay**

```cpp
delay(1000);
```

*   Pause the program for 1 second. Without this line, the program would take thousands of readings per second, and the Serial Monitor would scroll too fast to read. Soil moisture also changes slowly, so there is no need to sample so frequently.

## Expected results

After the upload succeeds, open the Serial Monitor (baud rate 115200). One line, `Soil moisture: value`, refreshes every second. The screenshot shows measured values of `Soil moisture: 0`, `17`, `39`, `42`, `45`, `49`, and `47`; the readings increase as soil moisture rises:

**Step one: Measure the “dry” reading.** First, suspend the module in the air with neither probe touching anything, and note the number in the Serial Monitor (this module gives a lower reading when dry; in the screenshot, it is around 0–50).

**Step two: Measure the “wet” reading.** Put some soil in a cup, add some water, and stir it into wet mud. Insert the two probes so that about two-thirds of their length is buried. Wait two or three seconds; the reading will stabilize at a higher new value (the more water is absorbed, the higher the reading, usually reaching several hundred).

**Step three: Set the threshold.** In the sketch, `dryThreshold = 400`; the rule is to **light the onboard LED when the reading is below 400 as a reminder to water**. Record the dry and wet readings, choose a threshold that reliably distinguishes “dry” from “wet,” and enter it back into the code; if the measured reading for wet soil is still below 400, reduce the threshold appropriately.

**Step four: Watch the light.** Now pull the probe out of the wet soil and wipe it clean. The reading will slowly return to the “dry” range (below 400). When the reading is below the threshold, the small onboard light will **turn on**, reminding you that it is time to water; insert the probe back into the wet soil, and when the reading rises above 400, the small light **turns off**.

If you see this result—the number changes and the LED turns on and off accordingly—the experiment was successful.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p20_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The reading in the Serial Monitor is always 0 (or always 1023), and does not change when the probes are inserted into the soil.**
Cause: The wires are not connected properly or are connected to the wrong positions.
Solution: Disconnect the power and reconnect the three wires.

**Problem: The reading fluctuates wildly, jumping around by tens or hundreds in the same pot of soil.**
Cause: Poor contact between the probes and the soil.
Solution: Insert the probes deeper and press the soil down firmly.

**Problem: The LED is either always on or always off, and nothing you do changes it.**
Cause: The threshold is not set appropriately.
Solution: Measure the readings for dry and wet soil.

Safety tip: Disconnect the power before wiring. Connect V to 5V and G to GND; do not reverse them.
