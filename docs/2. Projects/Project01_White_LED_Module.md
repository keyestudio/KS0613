# Project 01: White LED Module

## Overview

A light has only two states: on and off. These are the smallest units in the digital world. In this project, the white LED turns on for 1 second and off for 1 second in a repeating cycle. It may look like simple blinking, but it actually links three actions—“output HIGH logic level,” “output LOW logic level,” and “wait”—into a complete control flow. The timing is determined by delay(1000); change this number, and the blinking speed changes immediately.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![White LED module](../media/KS6001.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | White LED module ×1 | Jumper wires ×3 | USB Type-B cable ×1 |

Power it using the verified USB Type-B cable power supply solution; no additional external power supply is needed.

## Getting to know the component
The white LED module is a simple module with a white light-emitting diode. It has three pins: S (signal), V (power), and G (ground). According to testing of this batch, the LED lights when the S pin receives a HIGH logic level and turns off at a LOW logic level. It is suitable for beginners to practice basic light-control operations.

![Pinout diagram](../media/KS6001_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | White LED module |
| Operating voltage | DC 3.3–5 V |
| Operating current | 20 mA |
| Maximum power | 0.1 W |
| Control signal | Digital / PWM (0–255) |
| Luminous intensity | Maximum 14000 mcd |
| Operating temperature | −25 ℃ ~ +85 ℃ |
| Module dimensions | 32 × 24 mm |

According to testing of this batch, a HIGH logic level on the S pin turns the LED on, and a LOW logic level turns it off (the effective polarity depends on the actual module or testing for the corresponding batch; it may be reversed in different batches). **In this lesson, S is connected to pin 13 on the Uno, and only `digitalWrite()` is used for on/off blinking; dimming is not demonstrated**: the Uno’s D13 is not a hardware PWM pin, so `analogWrite(13, ...)` cannot adjust brightness.

> Extended knowledge: To achieve stepless dimming, connect S to one of the Uno’s hardware PWM pins marked with `~`, namely **D3 / D5 / D6 / D9 / D10 / D11**, and update `ledPin` in both the wiring table and the program accordingly. Then use `analogWrite(ledPin, 0~255)` to adjust the duty cycle. Not all digital pins support hardware PWM; whether increasing the duty cycle makes the light brighter or dimmer depends on the module’s actual polarity.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The inside of a light-emitting diode (LED) is a small semiconductor chip packaged in a transparent epoxy resin lens.

When a positive voltage is applied to the anode and the cathode is connected to ground, electrons and holes recombine in the junction region, releasing energy in the form of photons, and we see the light turn on; when connected the other way around, there is no current and the light does not turn on.

S is the signal pin, V is the positive power pin, and G is ground; the onboard driver circuit controls the LED according to the logic level on pin S. In tests on this batch, the LED lights when S is HIGH and turns off when S is LOW (the active polarity may be reversed in different batches; verify by testing).

The sketch repeatedly switches between HIGH and LOW logic levels to make the LED blink.

![Schematic](../media/KS6001-1.png)

![Schematic](../media/KS6001-2.gif)

A light has only two states: on and off. These are the smallest units in the digital world. In this project, the white LED turns on for 1 second and off for 1 second in a repeating cycle. It may look like simple blinking, but it actually links three actions—“output HIGH logic level,” “output LOW logic level,” and “wait”—into a complete control flow. The timing is determined by delay(1000); change this number, and the blinking speed changes immediately.

Also open the Serial Monitor in the Arduino IDE (set the baud rate to 115200). You will see `LED ON` and `LED OFF` alternate, printing one line per second in sync with the LED turning on and off.

`const int ledPin = 13;`: Store the pin 13 connected to the LED as a constant. If you change the wiring later, you only need to change this line.
## Wiring instructions
First, disconnect power from the controller board to avoid wiring errors. The basic idea is to connect both the LED module’s power and signal to the controller board: V to power, G to ground, and S to the control signal. Connect them according to the table below:

| Component pin | Arduino Uno R3 pin | Description |
|---------|------------|------|
| S | 13 | Digital signal that controls the LED on/off state (D13 does not support hardware PWM) |
| V | 5V | Provides 5V power |
| G | GND | Ground connection completes the circuit |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p01_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** This lesson uses pin 13 only for on/off blinking. To adjust brightness, connect S to D3/D5/D6/D9/D10/D11 (with `~`) and also change `ledPin`.

## Example sketch
This code makes the LED turn on for 1 second and off for 1 second in a continuous loop, while printing each on/off state to the serial port.

```cpp
/*
 * File name: White LED
 * Function: LED blinks every 1 second
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int ledPin = 13;

void setup() {
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 digitalWrite(ledPin, HIGH);
 Serial.println("LED ON");
 delay(1000);
 digitalWrite(ledPin, LOW);
 Serial.println("LED OFF");
 delay(1000);
}
```

## Code explanation

This program makes the LED turn on and off once per second. Let’s look at it in sections:

**1. Pin definition (global definition)**

```cpp
const int ledPin = 13;
```

*   `const int ledPin = 13;`: Store the pin 13 connected to the LED as a constant. If you change the wiring later, you only need to change this line. In this lesson, use `digitalWrite()` to make the LED blink on and off; D13 cannot output hardware PWM. To adjust brightness instead, move S to a pin with `~` (D3/D5/D6/D9/D10/D11), change this line, and then use `analogWrite()`.

**2. Initialization (setup function)**

```cpp
void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
}
```

*   `pinMode(ledPin, OUTPUT)`: Set pin 13 to **output mode** so it can actively send HIGH/LOW logic levels to control the LED. `setup()` runs only once at startup.
*   `Serial.begin(115200)`: Open the serial port and set the baud rate to 115200. The Serial Monitor must also be set to 115200 to display the output.

**3. On/off loop (loop function)**

```cpp
void loop() {
  digitalWrite(ledPin, HIGH);
  Serial.println("LED ON");
  delay(1000);
  digitalWrite(ledPin, LOW);
  Serial.println("LED OFF");
  delay(1000);
}
```

*   `digitalWrite(ledPin, HIGH)`: Output a HIGH logic level to turn on the LED; immediately afterward, `Serial.println("LED ON")` prints a line, `LED ON`, to the serial port.
*   `delay(1000)`: Wait for 1000 milliseconds (1 second) to keep the LED on.
*   `digitalWrite(ledPin, LOW)`: Output a LOW logic level to turn off the LED; `Serial.println("LED OFF")` prints `LED OFF`.
*   The final `delay(1000)` keeps the LED off for 1 second; `loop()` repeats continuously, so the LED keeps blinking and the serial port prints one line for on and one line for off.

## Expected results

![Experimental result](../media/p01_result.gif)

*Figure: Actual behavior while the program is running (animated image)*
After uploading the sketch, the white LED on the module will turn on for 1 second and off for 1 second, repeating continuously. If you see the light change at this pace, the experiment is successful.

Also open the Serial Monitor in the Arduino IDE (set the baud rate to 115200). You will see `LED ON` and `LED OFF` alternate, printing one line per second in sync with the LED turning on and off.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p01_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips
**Problem: The LED does not light at all**
Cause: The pins are connected in reverse, or the power is not connected properly.
Solution: Check that S is connected to 13, V to 5V, and G to GND.

**Problem: LED stays on and does not turn off**
Cause: The delay time in the code is too short, or the pin is set incorrectly.
Solution: Confirm that delay is set to 1000.

**Problem: Controller board is not recognized**
Cause: The USB cable is not plugged in securely, or there is a driver issue.
Solution: Try another USB cable and plug it in securely.

Safety tip: Disconnect the power before wiring; connect V only to 5V; make sure the jumper wires are firmly inserted before powering on.
