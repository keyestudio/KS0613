# Project 22: Steam Sensor

## Overview

Water vapor is invisible, yet it changes the conductance on the surface of the sensing element. The steam sensor works on this principle: when moisture contacts the sensing surface or condenses on it, the output deviates noticeably from its dry baseline.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Steam sensor](../media/KS6048.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Steam sensor ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

The module has three pins, labeled S, V, and G on the component:

- **S** is the signal pin, short for “signal.” It converts the “current state of the sensing surface” into a voltage and sends it to the controller board to read.
- **V** is the power pin, short for “voltage.” In this project, connect it to 5V on the controller board.
- **G** is the ground pin, short for “ground.” It connects to GND on the controller board, providing a return path for the current.

![Pinout diagram](../media/KS6048_pinout.png)

The image above shows the pin locations on the steam sensor,

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Steam sensor |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |
| Detection target | Water vapor / mist condensation; increased conductance between parallel traces |
| Output characteristics | Confirm the output direction for the actual batch: readings may increase or decrease as moisture increases |

Condensation droplets can cause the readings to saturate; simply wipe the sensor dry after testing to restore it. This module is for educational demonstrations of changes in moisture / condensation only. It is not suitable for corrosive gases and must not be used as a substitute for a dedicated combustible-gas detector or fire safety alarm.

## How it works

The steam sensor actually detects changes in the conductance between parallel traces caused by water vapor condensing on the sensing surface.

When moisture contacts the sensing element, its resistance changes, and the module converts this change into a voltage signal for output.

The controller board’s analog input reads the voltage, allowing you to observe changes in the readings caused by moisture condensing near the sensing surface, rather than measuring gas or smoke concentration.

The more pronounced the moisture condensation, the greater the deviation from the dry baseline is usually; the direction of change depends on the module batch and must be confirmed by testing.

It outputs an analog signal. Before use, first record the dry baseline D, then record the reading W in the target moist state. Set a notification threshold between the two, and verify triggering and recovery. Keep the sensor away from open flames and direct high-temperature heat. This module must not be used as a combustible-gas detector or fire safety alarm.

![Schematic](../media/KS6048.png)

Water vapor is invisible, yet it changes the conductance on the surface of the sensing element.

Now gently breathe onto the sensor’s metal sensing surface. Be careful not to spray saliva onto it.

As soon as a thin film of water condenses between the electrode traces, conductance rises noticeably. Temperature, humidity, and airflow also affect the rate of condensation, so set the threshold based on measurements of the dry baseline at the site.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Steam sensor S | A0 | Signal pin, connected to analog input A0; the program reads values from here |
| Steam sensor V | 5V | Positive power supply, powers the module; this project is designed to connect it to 5V |
| Steam sensor G | GND | Ground wire, must be connected to controller board GND; otherwise the signal has no reference |

![Wiring diagram](../media/p22_wiring.png)

## Example sketch

This program does something very straightforward: it reads the steam sensor value every half-second and prints the raw reading and the converted voltage to the serial port. When the reading crosses the set threshold (by default, it triggers when the reading increases; see the calibration steps below), it turns on the onboard LED and prints “Moisture detected” in the serial output.

```cpp
/*
 * File name: Steam Sensor
 * Function: Steam sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int steamPin = A0; // Steam sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 500; // Trigger threshold, start with 500 and adjust later

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.println("Steam sensor is ready.");
}

void loop() {
 int rawValue = analogRead(steamPin); // Read the raw value from 0 to 1023
 float voltage = rawValue * 5.0 / 1023.0; // Convert to voltage

 Serial.print("raw = ");
 Serial.print(rawValue);
 Serial.print(" voltage = ");
 Serial.print(voltage, 2);
 Serial.print(" V -> ");

 if (rawValue > threshold) { // Above threshold means plenty of steam
 digitalWrite(ledPin, HIGH);
 Serial.println("STEAM DETECTED");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("dry");
 }

 delay(500); // Read every half second for easy observation
}
```

Copy the code into the Arduino IDE, select the correct board and port, and click Upload. After the upload succeeds, open the Serial Monitor and set the baud rate in the lower-right corner to 115200 to see the data.

## Code explanation

This program performs the core function of the steam sensor. Let's look at it in sections:

**1. Code analysis**

```cpp
const int steamPin = A0;
const int ledPin = 13;
const int threshold = 500;
```

*   We gave names to both the pin number and the threshold value. The benefit is that if you want to move the sensor to A1 later, you only need to change this line, `steamPin`, instead of searching throughout the entire program for “A0”. `threshold` is the dividing line for determining whether there is “significant moisture condensation.” Its unit is ADC counts (0–1023), **not a concentration unit**. Setting it to 500 is just a starting point; later, change it to a value you measured yourself using the calibration steps below.

*   Next is `setup()`:

**2. Code explanation**

```cpp
Serial.begin(115200);
pinMode(ledPin, OUTPUT);
Serial.println("Steam sensor is ready.");
```

*   `Serial.begin(115200)` opens serial communication; 115200 is the communication speed and must match the baud rate selected in the lower-right corner of the Serial Monitor, or garbled text will appear on the screen. `pinMode(ledPin, OUTPUT)` tells the controller board that pin 13 is used for “output”; we use it to turn on the LED. The last line simply prints a message at startup, making it easy to confirm that the program is running.

**3. Code explanation**

```cpp
int rawValue = analogRead(steamPin);
float voltage = rawValue * 5.0 / 1023.0;
```

*   `analogRead()` reads back an integer from 0 to 1023, which we store in `rawValue`. The second line converts it to voltage using the formula just mentioned. `5.0` and `1023.0` have decimal points so the calculation result retains its decimal places; otherwise, integer division would discard the fractional part.

**4. Code explanation**

```cpp
if (rawValue > threshold) {
 digitalWrite(ledPin, HIGH);
 Serial.println("STEAM DETECTED");
} else {
 digitalWrite(ledPin, LOW);
 Serial.println("dry");
}
```

*   If the reading crosses the threshold, pin 13 outputs a HIGH logic level, the LED turns on, and the serial output prints “STEAM DETECTED”; otherwise, the LED turns off and it prints “dry”. The program is written with `rawValue > threshold` by default, which assumes that the reading increases as moisture increases. The output direction may be reversed for modules from different batches, so be sure to calibrate it by testing as described in the following four steps before finalizing it:

    1. **Record the dry baseline D**: Place the module somewhere dry and away from water vapor, take 5–10 readings in a row, and note the stable reading (or its range). Choose a representative value as D.
    2. **Record the target-moisture reading W**: Gently breathe onto the detection surface (or use the vapor from a cup of warm water). Once the reading stabilizes, take several readings in a row and note a representative value as W. Note that W corresponds to the “target moist state” you want to trigger, not a state saturated with water droplets.
    3. **Choose the threshold and comparison operator**: Set the threshold to a value between D and W (for example, `threshold = (D + W) / 2`, still in ADC counts, not a concentration); if **W > D**, keep `>` in the program; if **W < D**, change `>` to `<`. The default `500` is only a starting point and should be replaced with a measured value.
    4. **Verify triggering and recovery**: Repeat “dry → target moist → move away and let it rest” once more, and confirm that the small light and serial prompt trigger when moist and return to `dry` after the water vapor dissipates. If it does not recover for a long time, dry the detection surface or move the threshold a little closer to D.

*   Finally, there is `delay(500)`. It makes the program take a reading only once every half second, so the serial data will not scroll too quickly and is easier to observe with the naked eye. If you want it to respond more quickly, you can change 500 to 200; if the numbers change too quickly to read, you can change it to 1000.

## Expected results

Now gently breathe onto the sensor’s metal detection surface. Be careful not to spit water onto it. You will see the `raw` value in the Serial Monitor jump noticeably in one direction, and `voltage` will change along with it; the following is an **example result from one batch**: raw rises from 445, 483, and 477 to 503, 544, and 542. When it crosses the example threshold of 500, the end of the line changes to `STEAM DETECTED`, and the onboard small light turns on at the same time. After you stop breathing on it, the water vapor on the detection surface slowly dissipates, the value falls below 500, the end of the line changes back to `dry`, and the small light turns off as well. If the reading on your module instead gets smaller after breathing on it, this is a normal batch variation. Follow step 3 above, change `>` to `<`, and set the threshold between D and W; the recovery time should also be determined from actual measurements.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p22_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: Nothing appears in the Serial Monitor, or it displays a jumble of garbled characters.**
Cause: The Serial Monitor baud rate is not set to 115200.
Solution: Set the monitor to 115200.

**Problem: The reading never changes, and breathing on it has no effect.**
Cause: The S pin is not actually connected to A0.
Solution: Disconnect the power and check that S→A0, V→5V, and G→GND are connected and firmly plugged in.

**Problem: The small light stays on, or the readings jump around / do not recover after triggering.**
Cause: The threshold or comparison direction is not suitable, or there may be residual moisture on the detection surface.
Solution: Follow the four steps in “Code explanation” again to record the dry baseline D and target-moisture reading W. Set the threshold between the two, choose `>` or `<` according to the relative sizes of W and D, then verify triggering and recovery. If the water vapor dissipates slowly, dry the detection surface first; do not set the threshold using a state saturated with water droplets.

Safety tip: Disconnect the power before changing wires to prevent short circuits; do not direct steam from boiling water at the sensor, to prevent scalding and water ingress.
