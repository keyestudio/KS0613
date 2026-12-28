 # Project 44: Rain detector

## Overview

This project makes a simple rain detector: place the steam sensor outdoors or on a windowsill. When raindrops land on its sensing surface, the reading rises; once it exceeds the set threshold, the active buzzer sounds “beep—beep—” to let you know it is raining. When the weather is clear and the sensing surface is dry, the buzzer stays quiet. Using just one steam sensor to detect rain and one buzzer to provide an alert, both the circuit and the sketch are very short, making this a suitable comprehensive practice project.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×6 | USB Type-B cable ×1 |

| ![Steam sensor](../media/KS6048.jpg) | ![Active buzzer](../media/KS6010.jpg) |
| :---: | :---: |
| Steam sensor ×1 | Active buzzer ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses a steam sensor and an active buzzer. Power the board using the verified USB Type-B cable power supply solution; no additional external power supply is needed. (Male-to-female jumper wires) 

> Note: The steam sensor works by detecting changes in moisture on its sensing surface. Raindrops or breathing on it will make the reading increase; place it where it can get rained on but will not remain submerged in water.

## How it works

When water reaches the steam sensor’s sensing surface, its output analog voltage changes. The sketch reads the voltage on the S pin every 50 milliseconds; the higher the reading, the wetter the sensing surface. When the reading exceeds the threshold `steam > 600`, it is considered to be “raining,” and the buzzer is activated. As the rainwater dries, the reading falls and the buzzer automatically goes quiet.

The active buzzer has a built-in oscillator circuit: it sounds when given a HIGH logic level and stops when given a LOW logic level. The sketch creates a “beep—beep—” alert rhythm by sounding it for 300 milliseconds and stopping it for 200 milliseconds.

![Steam sensor principle](../media/KS6048.png)

This project makes a simple rain detector: place the steam sensor outdoors or on a windowsill. When raindrops land on its sensing surface, the reading rises; once it exceeds the set threshold, the active buzzer sounds “beep—beep—” to let you know it is raining. When the weather is clear and the sensing surface is dry, the buzzer stays quiet. Using just one steam sensor to detect rain and one buzzer to provide an alert, both the circuit and the sketch are very short, making this a suitable comprehensive practice project.

Read an analog value once from A1. The wetter the sensing surface, the higher the reading. The value is printed to the Serial Monitor in real time, making it easy to observe the dry reading first and then set the threshold.

The sensing surface’s resistance changes with the condensed water film. It is more reliable to record the baseline value when dry first, then set the threshold based on the measured reading when raindrops are present. The reading will fall slowly as the rainwater dries.
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board. **Wire with the power off**.

**Steam sensor wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | A1 | Analog input; the wetter the sensing surface, the higher the reading |
| V | 5V | Module power supply |
| G | GND | Ground |

**Active buzzer wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | Digital pin 8 | Sounds at a HIGH logic level |
| V | 5V | Module power supply |
| G | GND | Ground |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p44_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** The threshold of 600 is only an initial value. First check the reading when dry using the Serial Monitor, then set the threshold between the dry reading and the reading when rained on. The buzzer sounds at a HIGH logic level.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p44_flowchart.png)

**Flow summary**: Every 50 ms the main loop reads the steam sensor: a reading above 600 means rain, so it calls alarm() to beep 300 ms on and 200 ms off; otherwise the buzzer is driven low to stay silent.

## Example sketch

What this sketch does is continuously read the steam sensor. If the reading exceeds the threshold, the buzzer sounds an alert “beep—beep—”; if it is below the threshold, the buzzer stays quiet.

```cpp
/*
 * File name: Rain Detector
 * Function: Steam sensor detects rain and triggers the buzzer
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#define STEAM_PIN A1
#define BUZZER_PIN 8

const int rainThreshold = 600; // Steam sensor threshold, adjust for the environment

void alarm() {
 digitalWrite(BUZZER_PIN, HIGH);
 delay(300);
 digitalWrite(BUZZER_PIN, LOW);
 delay(200);
}

void setup() {
 Serial.begin(115200);
 pinMode(STEAM_PIN, INPUT);
 pinMode(BUZZER_PIN, OUTPUT);
 digitalWrite(BUZZER_PIN, LOW);
}

void loop() {
 int steam = analogRead(STEAM_PIN);
 Serial.print("steam="); Serial.println(steam);

 // More water on the steam sensor gives a larger reading; above the threshold means rain
 if (steam > rainThreshold) {
 alarm();
 } else {
 digitalWrite(BUZZER_PIN, LOW);
 }
 delay(50);
}
```

## Code explanation

This sketch implements the core functionality of the rain detector. Let’s look at it in sections:

**1. Sensor input**

```cpp
int steam = analogRead(STEAM_PIN);
```

*   Read an analog value once from A1. The wetter the sensing surface, the higher the reading; it is printed to the Serial Monitor in real time so you can first observe the dry reading and then set a threshold.

**2. Threshold check**

```cpp
if (steam > rainThreshold) {
 alarm();
} else {
 digitalWrite(BUZZER_PIN, LOW);
}
```

*   If the reading exceeds `rainThreshold`, consider it raining and call `alarm()`; otherwise, drive the buzzer LOW to keep it quiet.

**3. Alert rhythm**

```cpp
void alarm() {
 digitalWrite(BUZZER_PIN, HIGH);
 delay(300);
 digitalWrite(BUZZER_PIN, LOW);
 delay(200);
}
```

*   An active buzzer can only sound or stop, so loop “on for 300 milliseconds, off for 200 milliseconds” to create a “beep—beep—” rhythm, which is more noticeable than a continuous long tone.

## Expected results

![Experimental result](../media/p44_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. When the sensing surface is dry, the Serial Monitor continuously prints a line of `steam=value`; the reading is relatively low (the screenshot starts at `steam=576` and `steam=587`), below the threshold of 600, and the buzzer is quiet.
2. Drop a few drops of water onto the sensing surface or place it in the rain. The reading rises above the threshold (in the screenshot, it rises to `steam=637`, `777`, and `844`), and the buzzer immediately gives a “beep—beep—” alert.
3. Wipe it dry or wait for the rainwater to evaporate, and the reading falls; the subsequent values `steam=726`, `714`, and `648` in the screenshot are still above the threshold of 600, so the alert continues. It will stop when the reading drops below 600.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p44_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The buzzer sounds continuously**
Cause: The steam threshold is set too low, or the sensing surface has remained damp for a long time.
Solution: Check the dry reading in the Serial Monitor and adjust `rainThreshold` to a value between the dry and rain readings.

**Problem: The buzzer does not respond after water is dripped on the sensor**
Cause: The threshold is set too high, or the S pin is not connected to A1.
Solution: Compare the dry/rain readings in the Serial Monitor and confirm S→A1, V→5V, and G→GND.

**Problem: The buzzer is too quiet**
Cause: The active buzzer is underpowered or its polarity is reversed.
Solution: Confirm V→5V, G→GND, and S→8.

Safety tip: Disconnect the power before wiring. Do not get the controller board or USB port wet, and do not leave the sensor module submerged in water for a long time.
