# Project 05: Active buzzer module

## Overview

This project makes it beep three times, about 0.3 seconds per beep, with 0.3 seconds between beeps, then stays quiet for 2 seconds after the third beep, repeating this cycle. The only thing the controller board needs to do is output a HIGH logic level to make it beep and a LOW logic level to stop it. The component handles the complex task of “making sound” itself, so the code boils down to simple on/off control, with all the rhythm coming from delays.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Active buzzer module](../media/KS6010.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Active buzzer module ×1 |

**Component description**: The main controller board is a controller board (Arduino Uno); this project mainly uses an active buzzer module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

The controller board, jumper wires, and USB cable have already been used in the previous few projects, so they will not be introduced again here. Today, we will get to know just one new friend—the ** active buzzer module**.

![Pinout diagram](../media/KS6010_pinout.png)

- S: Signal. The controller board uses this pin to tell the buzzer whether to “beep” or “not beep.”- V: Power. Connect it to the controller board's 5V to power the module.- G: Ground. Connect it to the controller board's GND to complete the circuit. For this reason, when writing the program, we only need to control whether it is “powered on” or “powered off”; we do not need to generate the tone ourselves.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Active buzzer module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital (HIGH logic level produces a beep) |
| Output tone | Fixed frequency; pitch cannot be changed |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The active buzzer has a built-in oscillator and beeps when powered; use a passive buzzer if you want to play melodies.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

Inside the active buzzer is a piezoelectric diaphragm (Piezoelectric Diaphragm), fixed inside the casing (Case), with a drive circuit (Drive Circuits) underneath.

When powered, the drive circuit makes the piezoelectric element bend and vibrate rapidly, pushing the air to produce sound.

“Active” means that it has a built-in oscillation circuit: as soon as it is connected to DC power, the drive circuit automatically makes the ceramic element vibrate at a fixed frequency and produce a fixed-pitch sound.

The controller board only needs to output a HIGH logic level to make it beep and a LOW logic level to stop it; it does not need to provide an oscillating signal.

It is suitable for alerts and alarm sounds; to play melodies with different pitches, use a passive buzzer instead.

![Schematic](../media/p05_schematic.gif)

This project makes it beep three times, about 0.3 seconds per beep, with 0.3 seconds between beeps, then stays quiet for 2 seconds after the third beep, repeating this cycle. The only thing the controller board needs to do is output a HIGH logic level to make it beep and a LOW logic level to stop it. The component handles the complex task of “making sound” itself, so the code boils down to simple on/off control, with all the rhythm coming from delays.

The entire cycle lasts about 3.8 seconds: the three beeps and the intervals total 1.8 seconds, followed by the final 2 seconds of silence. The sound should be clear and steady; it should not cut in and out or continue beeping without stopping.

Also open the Arduino IDE Serial Monitor (set the baud rate to 115200). You will first see `Active Buzzer Ready`, then a line `Beep 1`, `Beep 2`, and `Beep 3` will be printed with each beep. After the third beep, `Pause 2s` will be printed, and this will repeat continuously with each cycle.
## Wiring instructions

Disconnect the USB cable and any other power source before wiring or changing the wiring. Before powering on, check the module’s silkscreen and the course wiring instructions again. Working with the power off reduces the risk of plugging and unplugging while powered, but powering on again with incorrect wiring may still damage components. We use only three jumper wires in total. Insert one end into the module’s pin header and the other end into the controller board’s female header.

| Component pin | Arduino Uno R3 pin | Description |
|---------|------------|------|
| S (signal) | Digital pin 8 | The program controls whether the buzzer sounds via pin 8 |
| V (power) | 5V | Powers the module; connect to the female header marked 5V on the controller board |
| G (ground) | GND | Common ground; must be connected, otherwise the circuit is incomplete |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p05_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** S connects to pin 8 and corresponds to the code `buzzerPin = 8`; do not connect S directly to 5V, or the buzzer will sound continuously as soon as power is applied.

## Example sketch

This program makes the buzzer sound three times, with each beep lasting 0.3 seconds and a 0.3-second pause between beeps. After the three beeps, it remains silent for 2 seconds and then repeats automatically; meanwhile, it prints the number of each beep and a pause message to the serial port.

```cpp
/*
 * File name: Active Buzzer
 * Function: Active buzzer beeps three times
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int buzzerPin = 8; // Buzzer S pin connected to pin 8

void setup() {
  Serial.begin(115200);         // Open serial port at 115200 bps
  pinMode(buzzerPin, OUTPUT);   // Set pin 8 as output
  digitalWrite(buzzerPin, LOW); // Keep quiet at power-on
  Serial.println("Active Buzzer Ready");
}

void loop() {
  for (int i = 0; i < 3; i++) { // Repeat three times
    Serial.print("Beep ");
    Serial.println(i + 1);
    digitalWrite(buzzerPin, HIGH); // Sound on
    delay(300);
    digitalWrite(buzzerPin, LOW); // Sound off
    delay(300);
  }
  Serial.println("Pause 2s");
  delay(2000); // Pause two seconds after three beeps
}
```

## Code explanation

This program implements the core functions of the active buzzer module. Let’s look at it in sections:

**1. Define the pin**

```cpp
const int buzzerPin = 8;
```

*   We store pin 8 in the variable `buzzerPin`. This way, if you want to move the buzzer to pin 9 later, you only need to change this line instead of searching for “8” throughout the program. `const` means this value does not change while the program is running.

**2. setup() initialization**

```cpp
void setup() {
  Serial.begin(115200);
  pinMode(buzzerPin, OUTPUT);
  digitalWrite(buzzerPin, LOW);
  Serial.println("Active Buzzer Ready");
}
```

*   The code in `setup()` runs only once after power is applied or the board is reset. `Serial.begin(115200)` opens the serial port and sets the baud rate to 115200; the Serial Monitor must also be set to 115200 to display the output. `Serial.println("Active Buzzer Ready")` prints a line first to indicate that the program has started and the serial connection is working. `pinMode(buzzerPin, OUTPUT)` tells the controller board to use pin 8 for signal output. `digitalWrite(buzzerPin, LOW)` keeps pin 8 at a LOW logic level initially to prevent the buzzer from sounding unexpectedly at power-up.

**3. loop() main loop**

```cpp
void loop() {
  for (int i = 0; i < 3; i++) {
    Serial.print("Beep ");
    Serial.println(i + 1);
    digitalWrite(buzzerPin, HIGH);
    delay(300);
    digitalWrite(buzzerPin, LOW);
    delay(300);
  }
  Serial.println("Pause 2s");
  delay(2000);
}
```

*   `loop()` automatically runs over and over. Inside it, the `for` loop starts `i` at 0 and increments it by 1 each time; it ends when `i` equals 3, so the loop body runs exactly 3 times.

*   In each iteration, `Serial.print("Beep "); Serial.println(i + 1);` first prints which beep it is (1, 2, or 3) to the serial port; then `digitalWrite(buzzerPin, HIGH)` sets the S pin to a HIGH logic level, and the buzzer sounds; `delay(300)` makes it sound for 0.3 seconds; then `digitalWrite(buzzerPin, LOW)` stops it; and `delay(300)` pauses for 0.3 seconds. After the three beeps, `Serial.println("Pause 2s")` prints a pause message, `delay(2000)` keeps the program silent for 2 seconds, and then `loop()` starts over.

*   To change the rhythm, you can make these changes:

- Change `delay(300)` to `delay(100)` to make the beeps faster.
- Change `delay(300)` to `delay(1000)` so that each beep lasts 1 second.
- Change the final `delay(2000)` to `delay(5000)` so that it pauses for 5 seconds after the three beeps.
- Change `i < 3` to `i < 5` so that it beeps five times.

## Expected results

After uploading the sketch, you should hear the buzzer make three short beeps: “beep—beep—beep—”. Each beep lasts about 0.3 seconds, with a 0.3-second pause between beeps, creating an even rhythm. After the three beeps, it remains silent for about 2 seconds, then sounds three beeps again, repeating this cycle.

The entire cycle lasts about 3.8 seconds: the three beeps and the intervals total 1.8 seconds, followed by the final 2 seconds of silence. The sound should be clear and steady; it should not cut in and out or continue beeping without stopping.

At the same time, open the Arduino IDE Serial Monitor (set the baud rate to 115200). You will first see `Active Buzzer Ready`, then one line of `Beep 1`, `Beep 2`, and `Beep 3` printed with each beep. After three beeps, `Pause 2s` is printed, and this repeats continuously with the loop.

If the sound continues nonstop or there is no sound at all, do not worry; check each of the common issues in the next section one by one.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p05_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*


## Troubleshooting and safety tips

**Problem: The buzzer does not sound at all after uploading the sketch.**
Cause: V or G is not connected to 5V and GND.
Solution: Disconnect the power and check S→8, V→5V, and G→GND.

**Problem: The buzzer sounds continuously, and the pauses in the sketch have no effect.**
Cause: The S terminal is connected to 5V.
Solution: Confirm that S is connected to 8.

**Problem: The sound is very quiet, muffled, or intermittent.**
Cause: This is usually due to poor power supply contact or insufficient power from the USB cable or USB port.
Solution: Securely plug in V/G.

Safety tips: Disconnect power before wiring to prevent short circuits; do not reverse the V/G connections, and do not connect S to 5V.
