# Project 19: LM35 Temperature Sensor

## Overview

Linearity is what makes the LM35 so useful: its output voltage is strictly proportional to the temperature in degrees Celsius, at 10 millivolts per degree, with 0V corresponding to 0℃.

This project reads the voltage once per second, averages multiple samples, converts the result to temperature, and prints the raw ADC value, voltage, and temperature together.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![LM35 temperature sensor](../media/KS6035.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | LM35 temperature sensor ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

Only three jumper wires are needed for the wiring. The module has male header pins, while the controller board has female headers, so we need to use male-to-female jumper wires: fit the female ends over the module pins, and insert the male pins into the board's female header holes.

## Getting to know the component

The LM35 temperature sensor is a linear temperature-sensing chip that converts temperature directly into voltage: for every 1 ℃ increase in temperature, the output rises by 10 mV; at 0 ℃, the output is 0 V. No lookup table or calibration is needed. The module has three pins: S is the signal (analog voltage output), V is power, and G is ground.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | LM35 temperature sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Analog (10 mV/℃ linear output) |
| Temperature measurement range | −40 ℃ ~ +110 ℃ |
| Measurement accuracy | ±0.25 ℃ (at 25 ℃) |
| Operating temperature | −10 ℃ ~ +50 ℃ (module level) |
| Module dimensions | 32 × 24 mm, 2.6 g |

Output voltage = temperature × 10 mV/℃ (chip-level linear relationship; no lookup table is needed); converting the analog reading into voltage/temperature depends on the reference voltage, so calibrate using the actual AVcc and note differences in the ADC bit width of the main board.

## How it works

The LM35 is a linear temperature sensor whose output voltage is strictly proportional to Celsius temperature: for every 1℃ increase in temperature, the output rises by 10mV (0.01V).

At 0℃, the output is 0V; at 25℃, the output is 0.25V; and at 100℃, the output is 1.00V. The relationship is easy to remember.

Unlike a thermistor, whose response curve is nonlinear and requires a lookup table, or a digital sensor, which requires a communication protocol, the measured voltage divided by 0.01 gives the temperature.

The controller board's analog inputs (A0–A5, 6 channels total) have a built-in ADC that quantizes 0–5V into digital values from 0 to 1023.

![LM35 temperature sensing schematic](../media/KS6035.png)

![LM35 pinout diagram](../media/KS6035_pinout.png)

Linearity is what makes the LM35 so useful: its output voltage is strictly proportional to the temperature in degrees Celsius, at 10 millivolts per degree, with 0V corresponding to 0℃.

The LM35 uses an internal bandgap reference to convert temperature linearly into voltage and does not need external calibration. Reversing Vcc and GND on the three pins will cause heating and damage; before wiring, identify the flat-face orientation according to the pinout diagram. The Uno's 10-bit ADC quantizes 0–5V into values from 0 to 1023, converted using Temperature = Reading × 5.0 ÷ 1023 ÷ 0.01; deviations in the actual supply voltage will affect the result proportionally, so if higher accuracy is desired, first measure Vcc and then substitute it into the calculation. For long leads, a 0.1 µF capacitor can be connected between Vout and GND for filtering. The rated 10 mV/℃ is an ideal linear relationship; actual devices have zero-point and gain errors. If the reading deviates significantly, measure the output in an ice-water mixture to correct the zero point. Vout can be connected directly to an analog input, but must not exceed 5V. Compare the serial readings with a thermometer to quickly verify whether the conversion is correct.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | A0 | Analog input; the voltage output by the module is sent to the controller board from here |
| V (power) | 5V | Powers the module so that it can produce an output |
| G (ground) | GND | Must share a common ground with the controller board; otherwise, there is no voltage reference and readings will jump around |

![Wiring diagram](../media/p19_wiring.png)

## Example sketch

This sketch does the following: once per second, it reads the LM35 voltage, averages the readings, converts them to Celsius temperature, and then prints all three values—“raw reading, voltage, temperature”—to the serial port so we can monitor them and assess the results.

```cpp
/*
 * File name: LM35 Temperature Sensor
 * Function: LM35 measures temperature
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // LM35 S pin connected to A0
const int sampleCount = 10; // Read 10 times per round and average, for a stable value

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("LM35 temperature sensor ready");
}

void loop() {
 long sum = 0;

 // Sample 10 times in a row and add up the readings
 for (int i = 0; i < sampleCount; i++) {
 sum += analogRead(sensorPin);
 delay(10);
 }

 float averageValue = sum / (float)sampleCount; // Averaged raw reading (0-1023)
 float voltage = averageValue * 5.0 / 1024.0; // Convert to voltage (V)
 float celsius = voltage * 100.0; // 10 mV/C, so 100 C per volt

 Serial.print("ADC: ");
 Serial.print(averageValue, 0);
 Serial.print(" Voltage: ");
 Serial.print(voltage, 3);
 Serial.print(" V Temperature: ");
 Serial.print(celsius, 1);
 Serial.println(" C");

 delay(1000); // Refresh once per second
}
```

Copy this code in full into the editor, select the controller board model and port, and click Upload. After the upload succeeds, open the Serial Monitor and **set the baud rate in the lower-right corner to 115200** to see the data.

## Code explanation

This sketch implements the core functionality of the LM35 temperature sensor. Let’s look at it in sections:

**1. Two constants**

```cpp
const int sensorPin = A0;
const int sampleCount = 10;
```

*   The pin number is stored in a variable so that if you change the wiring later, you only need to change this one line. If you want to move the sensor to A2, for example, just change it here; there’s no need to search for “A0” throughout the entire program. `sampleCount` determines how many readings to average. We found 10 to be a good balance: stable enough without making each loop take too long (10 readings × 10 ms is only 0.1 seconds). If you change it to 30, the values will be smoother, but the response will be a little slower; set it to 1 and there will be no averaging at all, so the values will start dancing.

**2. setup()**

```cpp
Serial.begin(115200);
Serial.println("LM35 temperature sensor ready");
```

*   The code in setup() runs only once after power-on or reset, so it is best suited for “startup preparation.” Serial.begin(115200) opens the serial channel and sets the communication speed to 115200. The next line prints a sentence in English as a **startup self-test**: if you can see this sentence in the Serial Monitor, it means the board is working, the serial connection is working, and the baud rate matches—this one sentence can help you rule out half of the “no response” problems.

**3. Sampling and averaging**

```cpp
long sum = 0;
for (int i = 0; i < sampleCount; i++) {
 sum += analogRead(sensorPin);
 delay(10);
}
float averageValue = sum / (float)sampleCount;
```

*   `analogRead(sensorPin)` does the job of “measuring the voltage on A0 with that 1024-step ruler” and returns an integer from 0 to 1023. Here, `long` rather than `int` is used to store the sum: the Uno (AVR) `int` is 16-bit, with a range of −32768 to 32767; the maximum cumulative total of 10 readings of 1023 is 10230, which `int` can easily hold. Using the 32-bit `long` (−2147483648 to 2147483647) leaves plenty of headroom for increasing `sampleCount` or accumulating more channels later; it is not necessary to prevent overflow in the current example. Adding `(float)` when dividing by `sampleCount` tells the controller board “I want a decimal result”; otherwise, integer division would truncate 51.8 directly to 51.

**4. Two conversions**

```cpp
float voltage = averageValue * 5.0 / 1024.0;
float celsius = voltage * 100.0;
```

*   The first line converts the “number of divisions” back into “voltage.” `5.0` is the **nominal estimated value** of the Uno’s default AVcc reference voltage (it is not guaranteed to be exactly 5.000V; the actual value is affected by USB power and the onboard voltage regulator), and 1024 is the total number of divisions. `5.0 / 1024.0` is only a nominal conversion factor; if the reference voltage deviates, the calculated voltage and temperature will deviate proportionally. To obtain an accurate temperature, measure AVcc with a multimeter and replace `5.0` to calibrate. The second line converts “voltage” into “temperature.” Since every 0.01V corresponds to 1℃, 1V corresponds to 100℃. If you ever change the module to use a 3.3V supply (although this project does not do that), `5.0` on the first line must be changed to 3.3; otherwise, the calculated temperature will be much too high overall—that is why these two numbers are there.

**5. Printing and timing**

```cpp
Serial.print("ADC: ");
Serial.print(averageValue, 0);
Serial.print(" Voltage: ");
Serial.print(voltage, 3);
Serial.print(" V Temperature: ");
Serial.print(celsius, 1);
Serial.println(" C");

delay(1000);
```

*   These lines match the complete `.ino` program line by line, combining to form one complete output line, for example `ADC: 53 Voltage: 0.259 V Temperature: 26.4 C`. `Serial.print()` prints without a line break, while `Serial.println()` automatically adds a line break after printing, so one line of information is pieced together using several `print`, with `Serial.println(" C")` added at the end to append the unit and start a new line. `averageValue, 0` prints the average ADC value as an integer; `voltage, 3` keeps 3 decimal places because the voltage is only a fraction of a volt, and fewer digits would make changes hard to see; `celsius, 1` keeps 1 decimal place for a cleaner look. The final `delay(1000)` makes it output only one line per second; otherwise, the Serial Monitor would scroll so fast that you could barely read it.

## Expected results

After the upload succeeds, open the Serial Monitor and set the baud rate to 115200. You will first see a ready message `LM35 temperature sensor ready`.

Then one line of readings will appear every second in a format such as `ADC: 53 Voltage: 0.259 V Temperature: 26.4 C`, displaying the ADC value, converted voltage, and temperature in that order (the values will vary with the environment).

In the screenshot, when the room temperature is in the twenties, the temperature reading fluctuates slightly between 25.7～27.3℃ (such as 25.7, 25.8, 25.9, 26.2, 26.9, 27.1, 27.2, and 27.3), with fluctuations generally not exceeding 0.5℃. This indicates that the module is working normally.

Next, try three small tests—you'll find them very satisfying:

1. **Pinch the small black tube on the LM35 with your fingers** (for about 10 seconds). The chip senses your body temperature, and the temperature reading will slowly rise, usually reaching around 30℃, because it takes a little time for your finger temperature to transfer to the chip.
2. **Breathe onto it.** The reading will rise noticeably faster because your breath is warm and humid, transferring heat more directly.
3. **Let go and do nothing.** The reading will slowly fall back toward room temperature over several dozen seconds. This process of “rising first and then slowly falling” shows that the sensor is genuinely responding to changes in the environment, rather than the program outputting a fixed number.

The readings change with your actions, and the direction and magnitude of the changes are reasonable.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p19_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor is completely blank, or filled with garbled characters (symbols like “”)**
Cause: The baud rate does not match.
Solution: Set the monitor to 115200.

**Problem: The temperature is always 0.0℃, or stuck at a large number without changing**
Cause: Most likely, one of the three S/V/G wires is not connected properly.
Solution: Disconnect the power, check S→A0, V→5V, and G→GND, and push the connections in all the way.

Safety tip: Disconnect the power before changing wires to prevent a short circuit; do not reverse V/G; the LM35 is not waterproof—do not put it in water or place it near a boiling-water outlet, to avoid burns.
