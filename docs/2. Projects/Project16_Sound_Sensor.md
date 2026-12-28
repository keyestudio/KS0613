# Project 16: Sound Sensor

## Overview

Sound is a continuous quantity, which the controller board cannot understand. A sound sensor uses an electret condenser microphone to convert sound waves into a weak voltage, which the module then amplifies and outputs. This project continuously samples the analog value and turns on the LED when it exceeds the threshold.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Sound sensor](../media/KS6027.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Sound sensor ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the sound sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

- **S** means Signal. The module converts the sound it detects into a voltage and sends it out through this pin;
- **V** means Voltage. It supplies power to the module; connect it to the 5V pin on the controller board in this project;
- **G** means Ground. It is the return path for the circuit; connect it to GND on the controller board.

![Pinout diagram](../media/KS6027_pinout.png)

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Sound sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA |
| Maximum power | 0.5 W |
| Control signal | Analog |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

This example uses timed, single-sample readings (once every 0.1 seconds). Transient sounds such as clapping may be missed if they occur between two samples.

## How it works

The core of the sound sensor is an electret condenser microphone (ECM).

Sound waves (Sound Pressure) cause the internal diaphragm (Diaphragm) to vibrate, changing the capacitance and producing a slight voltage variation. This is then amplified by the field-effect transistor (FET) and output as an electrical signal (Electric Signal).

The module sends the analog signal to an analog input on the controller board. The louder the sound, the greater the voltage fluctuation.

The program periodically reads the analog value from A0 (the instantaneous sample value) and compares it with a threshold to determine whether the current sound exceeds the set intensity. To view the peak-to-peak value or the difference between the maximum and minimum values over a period of time, a sampling window must be set up and the maximum and minimum values within it recorded. This example does not use that algorithm.

![Schematic](../media/KS6027.gif)

Here, the threshold is only 60: in quiet conditions, readings are usually just a few to a few dozen, and any sound will push them above 60 and turn on the small light.

An electret microphone outputs an AC signal in the millivolt range. The module first amplifies it, then rectifies and filters it, converting the sound envelope into a DC voltage. Therefore, the analog value reflects sound intensity rather than the instantaneous waveform. The potentiometer on the board adjusts the gain. If it is set too high, environmental noise can trigger it by mistake; if it is set too low, clapping may not produce an obvious change in the readings. It is recommended to test and set the threshold in the target environment. If the sampling interval is too short, a single noise event can affect the readings; taking several consecutive readings and averaging them is more stable.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Sound sensor S (signal) | A0 | Analog input pin; the program reads the sound-related value from A0, from 0 to 1023 |
| Sound sensor V (power) | 5V | Supplies power to the module; must be connected to 5V, not 3.3V or any other pin |
| Sound sensor G (ground) | GND | Circuit return path; must be connected to the controller board's GND, otherwise the readings will jump around |

![Wiring diagram](../media/p16_wiring.png)

## Example sketch

This program continuously reads the sound value on A0, prints it to the Serial Monitor, and compares it with the threshold: if the value exceeds the threshold, the onboard light turns on; if it is below the threshold, the light turns off.

```cpp
/*
 * File name: Sound Sensor
 * Function: Sound sensor turns the LED on above a threshold
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int soundPin = A0; // Sound sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 60; // Sound threshold, adjust according to the serial reading

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 pinMode(soundPin, INPUT); // Set A0 as input
}

void loop() {
 int soundValue = analogRead(soundPin); // Read the current sound level

 Serial.print("Sound value: ");
 Serial.print(soundValue);

 if (soundValue > threshold) {
 digitalWrite(ledPin, HIGH); // Above threshold: turn the LED on
 Serial.println(" -> LED ON");
 } else {
 digitalWrite(ledPin, LOW); // Below threshold: turn the LED off
 Serial.println(" -> LED OFF");
 }

 delay(100); // Read every 0.1 s for easy observation
}
```

Copy the code into the editor, select the correct controller board model and port, and click Upload. After the upload succeeds, open the Serial Monitor and set the baud rate in the lower-right corner to 115200 to view the data.

## Code explanation

This program implements the core function of the sound sensor. Let's look at it in sections:

**1. Three constants**

```cpp
const int soundPin = A0;
const int ledPin = 13;
const int threshold = 60;
```

*   Here, variables are used to store the three numbers “A0,” “13,” and “60,” rather than writing the numbers directly throughout the code. This is useful because if you want to change the wiring or sensitivity later, you only need to change these three lines. `const` means these values do not change while the program is running; they are “hard-coded configuration.”

*   Here, the threshold is only 60: in quiet conditions, readings are usually just a few to a few dozen, and any sound will push them above 60 and turn on the small light. If you change the threshold from 60 to 80 or 100, the light will become “less sensitive,” requiring a louder sound to turn on; if you change it to below 30, even a little environmental noise may keep the light on. This is what the threshold means—it determines how sensitive the program’s “ears” are.

**Four steps for threshold calibration (`threshold = 60` is only an initial reference value and must be determined through testing)**:

1. **Record the baseline**: Keep the actual operating environment quiet, open the Serial Monitor, and observe the readings for 10–20 seconds. Note the highest reading when it is quiet (the noise floor).
2. **Record the trigger readings**: Repeat the triggering method used in this project (clapping or speaking) several times, and note the typical readings for clearly audible sounds.
3. **Choose a threshold**: Set `threshold` between the “maximum baseline reading” and the “minimum trigger reading,” leaving some margin from both. If the two ranges overlap, first improve the installation position or reduce environmental noise; do not blindly use 60.
4. **Verify triggering and recovery**: Trigger it 3–5 times and confirm that the small light turns on each time. After stopping the sound, confirm that the reading drops and the small light turns off, without staying on or triggering frequently by mistake. If more stable switching is needed, add confirmation after multiple consecutive samples or a hysteresis range in the program (if you do not change the example sketch, simply adjust the threshold based on actual measurements).

**2. setup()**

```cpp
void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
 pinMode(soundPin, INPUT);
}
```

*   The code in `setup()` runs only once when the device starts up, serving as preparation. `Serial.begin(115200)` opens serial communication. 115200 is the communication speed, which must match the setting selected in the Serial Monitor; otherwise, what you see will be garbled text. `pinMode(ledPin, OUTPUT)` tells the controller board that pin 13 is used for “output” and that I want it to control the light. `pinMode(soundPin, INPUT)` indicates that A0 is used for “input” and that I want to receive signals from it.

**3. Read the value and print it**

```cpp
int soundValue = analogRead(soundPin);
Serial.print("Sound value: ");
Serial.print(soundValue);
```

*   `analogRead(soundPin)` converts the voltage on A0 into a number from 0 to 1023 and stores it in `soundValue`. Then `Serial.print()` sends it to the Serial Monitor. Note the difference between `print` and `println`: `print` does not start a new line after printing, while `println` does. Here, the prompt text is printed first, followed by the value, so it appears as a line like “Sound value: 523”.

**4. Checking and lighting the LED**

```cpp
if (soundValue > threshold) {
 digitalWrite(ledPin, HIGH);
 Serial.println(" -> LED ON");
} else {
 digitalWrite(ledPin, LOW);
 Serial.println(" -> LED OFF");
}
```

*   `if...else` is an “if...else...” conditional. When the value is greater than the threshold, the upper block is executed, turning on the small LED and appending “-> LED ON” to the serial output; otherwise, the lower block is executed, turning off the small LED and printing “-> LED OFF”. This way, the serial output contains not only numbers but also directly shows how the program makes its decision, which is very convenient when troubleshooting.

**5. delay(100)**

```cpp
delay(100);
```

*   `delay(100)` pauses the program for 100 milliseconds, so it takes readings 10 times per second. Without this statement, the program would take readings thousands of times per second, and the serial output would scroll too quickly to read. However, also note that if the delay is too long (for example, 1000 milliseconds), a brief clap might fall between two readings and be missed, so 100 milliseconds is a fairly suitable compromise.

## Expected results

![Experimental result](../media/p16_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload is complete, open the Serial Monitor (baud rate 115200). You should see a display like this:

When it is quiet, lines like `Sound value: 0 -> LED OFF` and `Sound value: 48 -> LED OFF` scroll through the Serial Monitor, with values mostly fluctuating slightly within the tens, while the small onboard LED stays off.

Clap your hands toward the small hole in the module, or say a sentence, and the value will suddenly rise to several hundred (the actual measured values in the screenshot are 123～321, and the threshold is 60). The end of the same line changes to `-> LED ON`, while the small onboard LED lights up briefly, then goes out as the value drops back down. When you clap repeatedly, the small LED will flash along with the claps.

The exact values will vary depending on how quiet your room is, how hard you clap, and the distance between the module and your mouth. This is normal; they do not need to match the numbers in the project example exactly. Under normal conditions, the Serial Monitor should print values steadily, the values should increase noticeably when you clap, and the small light should turn on and off in response to sound.

If the small light stays on continuously, the threshold is set too low; increase `threshold` a little. If it does not light up when you clap, first check whether the value in the Serial Monitor changes—the value changes but the light does not turn on means there is a threshold issue; if the value does not change, it is a wiring issue.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p16_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The value in the Serial Monitor is always 0, or stays fixed at a certain number**
Cause: The signal wire is not connected correctly.
Solution: Disconnect the power and reconnect the wires.

**Problem: The value stays around 1023 and will not go down**
Cause: V and G may be connected in reverse.
Solution: Disconnect the power immediately and check the three wires.

**Problem: The value changes when you clap, but the small light never turns on**
Cause: The threshold is set too high.
Solution: Record the readings when quiet and when clapping.

Safety tip: Disconnect the power before changing the wiring; connect V to 5V and G to GND, and do not reverse the connections.
