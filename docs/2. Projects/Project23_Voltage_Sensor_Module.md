# Project 23: Voltage Detection Module

## Overview

The voltage detection module first uses two resistors to divide the voltage being measured, then sends it to an analog input. In this project, the program reads the divided value once every half second, multiplies it by the voltage division ratio to restore the actual voltage, and prints it; the light turns on when the voltage is below 4.5V. This project is only a low-voltage demonstration using 5V and 3.3V: estimated using a nominal 5V reference and a 5:1 voltage division ratio, the reading is about 5.00V when the measurement terminal is connected to 5V, and about 3.30V when connected to 3.3V.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Voltage detection module](../media/KS0275.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Voltage detection module ×1 | Jumper wires ×4 | USB Type-B cable ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses the voltage detection module. Power the setup using the verified USB Type-B cable power supply arrangement; no additional external power supply is required. (Male-to-female jumper wires)

The controller board, jumper wires, and USB cable have already been used in previous lessons, so they will not be introduced again here. The only new component in this project is the voltage detection module. Before wiring, identify the five pins on the module: the silkscreen labels are VCC, GND, G, NC, and S. Connect VCC and GND to the positive and negative terminals of the voltage being measured. S outputs the divided signal to the controller board, G is signal ground and must be connected to the controller board GND, and NC is an unused pin and should not be connected.

## Getting to know the component

![Pinout diagram](../media/KS0275_pinout.png)

The image above shows the pin positions on the voltage detection module. Use the silkscreen on your actual module as the reference.

The voltage detection module is much like a “voltage scale”: it cannot tell you the voltage directly, but it scales down a higher voltage by a fixed ratio to produce a lower voltage that the controller board can safely read. Of the five pins, VCC and GND are the positive and negative terminals for the voltage being measured, S is the divided signal output, G is signal ground, and NC is an unused pin that should not be connected. In this project, we will only measure the 5V and 3.3V supplied by the controller board itself, making the process both safe and convenient for comparison.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Measurement range | DC 0 – 25 V |
| Voltage division ratio | Approx. 5 : 1 (R1 30 kΩ / R2 7.5 kΩ) |

The voltage being measured passes through an approximately 5:1 voltage divider before reaching the ADC, so the calculation must multiply the result by the actual voltage division ratio; **negative voltages cannot be measured**, and voltages above 25 V will damage the module. The nominal 0–25 V range is the module’s stated range (inferred from a 5V ADC full scale and a 5:1 ratio); it does not account for reference voltage and resistor tolerances, so do not treat 25 V as a safe measurement point with headroom. To extend measurement above 5V/3.3V, calculate using the measured voltage division ratio and leave headroom at the ADC endpoint; this example measures only 5V and 3.3V.
## How it works

The voltage detection module is a voltage divider circuit: the voltage being measured is divided by two resistors and then sent to the signal pin, reducing voltages that exceed the controller board’s input range proportionally to the safe 0–5V range.

The controller board’s analog input reads the divided voltage and then multiplies it by the voltage division factor to recover the actual voltage value.

This makes it possible to monitor battery level or power supply voltage.

When wiring, connect the positive terminal of the voltage being measured to the module input and connect the negative terminal to common ground. The voltage division ratio is determined by the resistors on the board, so use the module’s fixed ratio when calculating the voltage.

![Schematic](../media/KS0275.png)

The voltage detection module first uses two resistors to divide the voltage being measured, then sends it to an analog input. In this project, the program reads the divided value once every half second, multiplies it by the voltage division ratio to restore the actual voltage, and prints it; the light turns on when the voltage is below 4.5V. This project is only a low-voltage demonstration using 5V and 3.3V: estimated using a nominal 5V reference and a 5:1 voltage division ratio, the reading is about 5.00V when the measurement terminal is connected to 5V, and about 3.30V when connected to 3.3V.

In the screenshot, the measured input is connected to a power supply of around 10–12V, so the value varies between `ADC = 420 Module = 2.08 V Measured = 10.20 V` and `ADC = 470 Module = 2.30 V Measured = 11.49 V` (estimated using the nominal 5:1 ratio and 5V reference; uncalibrated and shown only as an example of the expected results). Because Measured is well above 4.5V, the onboard indicator light remains off. When the measured input is connected to the 5V used in this example, Measured is around 5V, and the indicator light also remains off; the exact deviation depends on the actual reference voltage and voltage-divider resistors.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Voltage detection module VCC | 5V | Positive terminal of the voltage being measured; connect to the controller board’s 5V for this project |
| Voltage detection module GND | GND | Negative terminal of the voltage being measured; share a common ground with the controller board’s GND |
| Voltage detection module G | GND | Signal output ground; must be connected to the controller board’s GND |
| Voltage detection module NC | Not connected | Unused pin; leave it floating |
| Voltage detection module S | A0 | Signal output after voltage division; connect to analog input A0. The code reads the value here |

![Wiring diagram](../media/p23_wiring.png)

VCC/GND are the positive and negative terminals of the voltage being measured. Leave NC unconnected, and do not connect 5V to S.

## Example sketch

This sketch reads the voltage on A0 every 0.5 seconds, converts it to the voltage being measured, and prints it to the Serial Monitor. It also lights the onboard LED when the voltage is below 4.5V.

```cpp
/*
 * File name: Voltage Sensor
 * Function: Voltage sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int voltagePin = A0;
const int ledPin = 13;
const float dividerRatio = 5.0;
const float adcMax = 1023.0;
const float referenceVoltage = 5.0;

void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
}

void loop() {
 int raw = analogRead(voltagePin);

 float moduleVoltage = raw * referenceVoltage / adcMax;
 float measuredVoltage = moduleVoltage * dividerRatio;

 Serial.print("ADC = ");
 Serial.print(raw);
 Serial.print(" Module = ");
 Serial.print(moduleVoltage, 2);
 Serial.print(" V Measured = ");
 Serial.print(measuredVoltage, 2);
 Serial.println(" V");

 digitalWrite(ledPin, measuredVoltage < 4.5);

 delay(500);
}
```

## Code explanation

This sketch implements the core functions of the voltage detection module. Let’s look at it in sections:

**1. Code analysis**

```cpp
const int voltagePin = A0;
const int ledPin = 13;
```

*   These two lines store the pin numbers in variables. If you change the wiring later, you only need to change them here instead of searching throughout the sketch for A0 and 13. A0 is an analog input, and 13 is the onboard LED.

**2. Code explanation**

```cpp
const float dividerRatio = 5.0;
const float adcMax = 1023.0;
const float referenceVoltage = 5.0;
```

*   `dividerRatio` is the module’s voltage division ratio; this project uses the nominal ratio of 5:1. `adcMax` is the maximum analog reading. `referenceVoltage` is the **nominal estimated value of 5.0** for the Uno’s default AVcc reference voltage; it is not guaranteed to be exactly 5.000V. The actual AVcc and voltage-divider resistors both have tolerances, so without calibration, the reading is only suitable for observing trends and low-voltage demonstrations. If the voltage division ratio of your module is not 5:1, change `dividerRatio` to the measured ratio. If a 5V input consistently reads low, measure the reference voltage with a multimeter (for example, 4.9V) and fine-tune `referenceVoltage`—this is calibration, and should be done when accurate readings are needed.

**3. Code explanation**

```cpp
void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
}
```

*   setup() runs only once when the board is powered on. Serial.begin(115200) opens the serial connection at a baud rate of 115200. The Serial Monitor must also be set to 115200; otherwise, you will see garbled text. pinMode(ledPin, OUTPUT) sets pin 13 as an output so it can light the LED.

**4. Code explanation**

```cpp
int raw = analogRead(voltagePin);
```

*   analogRead() reads the voltage on A0 and returns an integer from 0 to 1023. This number is not a voltage value, but a “step number,” so it must be converted in the next steps.

**5. Code explanation**

```cpp
float moduleVoltage = raw * referenceVoltage / adcMax;
float measuredVoltage = moduleVoltage * dividerRatio;
```

*   The first line converts the reading to the voltage at the module’s output; the second line then multiplies it by the voltage division ratio to obtain the actual voltage being measured. For example, if the reading is 204, the module output is about 1.00V; multiplying by 5 gives about 5.00V. The division is written as multiplication followed by division to make the calculation more intuitive. If you change dividerRatio to 10, the sketch will calculate the voltage using a 10:1 ratio.

**6. Code explanation**

```cpp
Serial.print("ADC = ");
Serial.print(raw);
Serial.print(" Module = ");
Serial.print(moduleVoltage, 2);
Serial.print(" V Measured = ");
Serial.print(measuredVoltage, 2);
Serial.println(" V");
```

*   These lines print the reading, the voltage at the module output, and the voltage being measured. The 2 in Serial.print(moduleVoltage, 2) means that two decimal places are displayed. This lets you see both the “raw reading” and the “converted result” at the same time, which is useful for troubleshooting.

**7. Code explanation**

```cpp
digitalWrite(ledPin, measuredVoltage < 4.5);
```

*   This is the decision and action. When the voltage being measured is below 4.5V, the onboard LED lights up; when it is above 4.5V, the LED turns off. You can change 4.5 to 3.0 or another threshold and observe at what voltage the LED turns on. Changing the threshold does not affect the measurement result; it only affects the alert action.

## Expected results

After uploading the sketch, open the Serial Monitor and set the baud rate to 115200. You will see one line of data printed about every 0.5 seconds, in the format `ADC = 420 Module = 2.08 V Measured = 10.20 V` (raw ADC value, voltage after division by the module, and voltage being measured after multiplying back by 5, in that order).

The measured end in the screenshot is connected to a power supply of about 10～12V, so the value varies between `ADC = 420 Module = 2.08 V Measured = 10.20 V` and `ADC = 470 Module = 2.30 V Measured = 11.49 V` (estimated using the nominal 5:1 ratio and a 5V reference; not calibrated, provided only as an example of the observed behavior). Because Measured is much higher than 4.5V, the onboard indicator stays off. When the measured end is connected to the 5V in this example, Measured is around 5V, and the indicator likewise stays off; the specific deviation depends on the actual reference voltage and voltage-divider resistors.

To see the indicator light up, first unplug the USB cable, change the connection at the measured end to the controller board's 3.3V (leave GND unchanged), and then plug the USB cable back in. The Serial Monitor will show something like `ADC = 135 Module = 0.66 V Measured = 3.30 V`; because 3.30V is below 4.5V, the onboard indicator will light up. The actual reading may fluctuate slightly. The specific deviation depends on the AVcc reference voltage and voltage-divider resistor tolerances; no fixed error range is guaranteed without calibration. For quantitative accuracy, first measure the reference voltage and voltage-divider ratio, then calibrate. If you can see the number change with the wiring and the indicator respond according to the threshold, the wiring and program are both working successfully.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p23_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No numbers appear in the Serial Monitor, or all the characters are garbled**
Cause: The Serial Monitor baud rate is not 115200.
Solution: Set the monitor to 115200.

**Problem: The reading is always 0 or always 1023**
Cause: VCC/GND/G/S are connected incorrectly.
Solution: Disconnect the power and check VCC→5V, GND→GND, G→GND, S→A0; leave NC unconnected.

**Problem: The reading is much too low when measuring 5V, or the numbers jump around**
Cause: The USB power supply itself is slightly below 5V, or a jumper wire has a poor connection.
Solution: Reinsert the jumper wires.

Safety tip: Measure only low voltages of 5V/3.3V. Never touch 220V.
