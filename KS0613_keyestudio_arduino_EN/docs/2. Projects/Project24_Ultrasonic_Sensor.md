# Project 24: Ultrasonic Sensor

## Overview

Sound waves reflect when they encounter an obstacle, and the time taken for the round trip can be used to calculate the distance. The ultrasonic sensor has two signal wires, Trig and Echo: send a trigger pulse to Trig, and it emits a burst of 40kHz sound waves and starts timing; when the echo returns, Echo is pulled HIGH, and the duration of the HIGH logic level is the round-trip time. This project takes a measurement every 200 milliseconds and prints the distance in centimeters; it turns on the light when the distance is less than 10 centimeters.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Ultrasonic sensor](../media/MD0017.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×4 | USB Type-B cable ×1 | Ultrasonic sensor ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

In the previous few projects, we got to know the controller board, jumper wires, and USB cable. This project introduces just one new friend: the ultrasonic sensor.

![Pinout diagram](../media/MD0017_pinout.png)

The image above shows the pin layout of this module. The four pins, from left to right, are VCC, Trig, Echo, and GND. Before connecting any wires, be sure to look at the actual module and read through the silkscreen labels (the small text printed on the module), because the arrangement may differ between batches. Use the labels printed on the module you have as your guide. It cannot think for itself; it simply “makes a sound and listens for the echo.” The program on the controller board is what actually calculates the distance.- VCC: The power pin; connect it to 5V on the controller board. The module needs this 5V to operate; connecting it to 3.3V may not provide enough power to run it.- GND: Ground; it must be connected to GND on the controller board, otherwise the circuit will not be complete.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Ultrasonic sensor (HC-SR04) |
| Operating voltage | DC 5 V |
| Operating current | 15 mA |
| Control signal | Trigger (Trig) + Echo (Echo) |
| Measurement range | 2 – 400 cm |
| Measurement accuracy | Approx. 3 mm |
| Operating frequency | 40 kHz |
| Interface | 4P: VCC / Trig / Echo / GND |

The HC-SR04 is rated for a 5 V supply; if the controller board only outputs 3.3 V (such as a micro:bit), this is derated operation, and distance measurements may be unstable. It is recommended to test it before deciding whether to connect an external 5 V supply.

Source of parameters: Cross-checked against keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production materials.

## How it works

The ultrasonic sensor has a pair of transducer heads: one transmits and the other receives.

To measure distance, the controller board first sends a trigger pulse to the Trig pin. The module transmits a burst of 40kHz ultrasound (Transmit) and starts timing at the same time. The sound waves reflect off an obstacle (Obstacle), and when the receiving head detects the echo (Echo), the module drives the Echo pin HIGH. The duration of the HIGH logic level is the round-trip time of the sound waves.

The speed of sound is approximately 340m/s. Distance = time × speed of sound ÷ 2 (divide by 2 because the sound waves travel a round trip).

The controller board measures the duration of the HIGH logic level on Echo and substitutes it into the formula to obtain the distance to the obstacle.

![Schematic](../media/MD0017-1.gif)

![Schematic](../media/MD0017-2.gif)

Sound waves reflect when they encounter an obstacle, and the time taken for the round trip can be used to calculate the distance. The ultrasonic sensor has two signal wires, Trig and Echo: send a trigger pulse to Trig, and it emits a burst of 40kHz sound waves and starts timing; when the echo returns, Echo is pulled HIGH, and the duration of the HIGH logic level is the round-trip time. This project takes a measurement every 200 milliseconds and prints the distance in centimeters; it turns on the light when the distance is less than 10 centimeters.

At this point, hold your palm flat about 30 centimeters in front of the module and slowly move it forward. The numbers in the Serial Monitor will gradually decrease: 28, 25, 20, 15... When the number is less than 10 (9 cm and 6 cm in the screenshot), the small onboard light will turn on. Move your hand back, and the number will increase. Once it exceeds 10 centimeters, the small light will turn off again.
## Wiring instructions

Disconnect the USB cable and any other power supplies before wiring or changing the wiring. Before powering on, check the module's silkscreen and the course wiring instructions. Working with the power off reduces the risk of hot-plugging, but incorrect wiring can still damage components when power is reconnected. The basic idea is: connect the module's power pin to 5V on the controller board, connect ground to GND, and connect the two signal pins to digital pins 10 (Trig) and 9 (Echo), respectively. We have already agreed on these two numbers in the program, so the wiring must match the code.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| VCC | 5V | Module power input; must connect to 5V, not 3.3V |
| GND | GND | Ground; must share a common ground with the controller board, or the signals cannot be compared |
| Trig | Digital pin 10 | The controller board sends a “command” from here to make the module transmit ultrasound |
| Echo | Digital pin 9 | The module “reports” from here how long the echo took |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p24_wiring.png)

The image shows the actual wiring. When wiring, follow the labels on the module and the wiring table in this document.

**Wiring notes:** Connect all four wires before powering on. With only VCC/GND connected, Trig/Echo are floating, so the Serial Monitor can only show a timeout/no-echo message and cannot be used to verify distance. Connect the Trig output to 10 and the Echo input to 9; do not swap them.

## Example sketch

This sketch makes the ultrasonic module measure the distance every 200 milliseconds and prints the result to the Serial Monitor. When the distance is less than 10 centimeters, it turns on the small onboard light; otherwise, it turns it off.

```cpp
/*
 * File name: Ultrasonic Sensor
 * Function: Ultrasonic distance measurement
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int trigPin = 10; // Trigger pin
const int echoPin = 9; // Echo pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(trigPin, OUTPUT);
 pinMode(echoPin, INPUT);
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200);
}

// Measure distance once, return centimeters; return -1 if no echo
long readDistanceCm() {
 digitalWrite(trigPin, LOW);
 delayMicroseconds(2);
 digitalWrite(trigPin, HIGH);
 delayMicroseconds(10); // Give the module a 10 microsecond trigger pulse
 digitalWrite(trigPin, LOW);

 unsigned long duration = pulseIn(echoPin, HIGH, 30000UL);
 if (duration == 0) {
 return -1; // Timeout, no echo
 }
 return duration * 17 / 1000;
}

void loop() {
 long distance = readDistanceCm();

 if (distance < 0) {
 Serial.println("No echo detected");
 digitalWrite(ledPin, LOW);
 } else {
 Serial.print("Distance: ");
 Serial.print(distance);
 Serial.println(" cm");

 digitalWrite(ledPin, distance < 10); // Too close: light the LED as a warning
 }

 delay(200);
}
```

Upload method: Connect the controller board to the computer with a USB Type-B cable, select the corresponding board type and port in the software, and click the upload button. Once the message “Upload successful” appears, you can open the Serial Monitor (set the baud rate to 115200) to view the data.

## Code explanation

**1. Three constants**

```cpp
const int trigPin = 10;
const int echoPin = 9;
const int ledPin = 13;
```
The pin numbers are stored in variables, so when changing the wiring, only this line needs to be changed, `const` to prevent accidental changes later.

**2. Direction of `setup()`**

```cpp
pinMode(trigPin, OUTPUT);
pinMode(echoPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```
Trig sends commands from the controller board, so it is an output; Echo reports back from the module, so it is an input. If they are written the other way around, the data will be completely incorrect. The Serial Monitor's baud rate must match, or the text will be garbled.

**3. Triggering a distance measurement**

```cpp
digitalWrite(trigPin, LOW);
delayMicroseconds(2);
digitalWrite(trigPin, HIGH);
delayMicroseconds(10);
digitalWrite(trigPin, LOW);
```
First ensure the signal is at a LOW logic level, then pull it HIGH and hold it for 10 microseconds before pulling it LOW. The module emits ultrasound after this rising edge. `delayMicroseconds()` The unit is microseconds, one-thousandth of `delay()` milliseconds; if you write it incorrectly as `delay(10)`, the module will not have time to respond.

**4. Read the echo**

```cpp
unsigned long duration = pulseIn(echoPin, HIGH, 30000UL);
```
Start timing when Echo goes HIGH and stop when it returns to a LOW logic level; the function returns the number of microseconds. If no echo is received within 30 milliseconds, it times out and returns 0. Reducing the timeout value shortens the measurement range; increasing it makes the program loop slower.

```cpp
if (duration == 0) return -1;
return duration * 17 / 1000;
```
A return value of 0 means no measurement was obtained; use -1 to indicate this. Otherwise, convert the value to centimeters using the formula. Multiplying by 17 first and then dividing by 1000 preserves precision when using integer arithmetic.

**5. `loop()` judgment**

```cpp
if (distance < 10) {
 digitalWrite(ledPin, HIGH);
} else {
 digitalWrite(ledPin, LOW);
}
```
10 is the alarm distance. Change it to 20 and the light will turn on when your palm is a little farther away; change it to 5 and it must be very close. `delay(200)` makes measurements about 5 times per second; removing it will cause the output to scroll rapidly.

## Expected results

After the upload succeeds, open the Serial Monitor and set the baud rate to 115200. You will see lines of distance readings in a format such as `Distance: 38 cm`. As the palm moves back and forth in the screenshot, the readings shown in sequence are `Distance: 38 cm`, `40 cm`, `20 cm`, `17 cm`, `18 cm`, `21 cm`, `24 cm`, `22 cm`, `15 cm`, `6 cm`, `16 cm`, `25 cm`, `13 cm`, `9 cm`, `23 cm`.

Now hold your palm flat about 30 centimeters in front of the module and slowly move it forward. The numbers in the Serial Monitor will gradually decrease: 28, 25, 20, 15... When the number is less than 10 (9 cm and 6 cm in the screenshot), the small onboard light will turn on. Move your hand back and the number will increase; once it exceeds 10 centimeters, the small light will turn off again.

If you place a piece of stiff cardboard at 20 centimeters and keep it still, the reading should remain around 20, with small fluctuations (±1–2 centimeters of variation is normal; air movement and the reflecting surface can both cause a little error). Move the cardboard to 50 centimeters and the reading will jump to around 50, showing that it is measuring in real time.

If the reading jumps around when measuring your palm, try a flat piece of stiff cardboard instead—the soft surface of clothing and the edges of your palm absorb some of the ultrasound. Also note that there is a “blind zone” about 2 centimeters in front of the module. If the target is too close, the measurement will actually be inaccurate; this does not mean the module is broken.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p24_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps printing “No echo detected,” or the number is always 0**
Cause: Trig and Echo are connected in reverse.
Solution: Disconnect the power and reconnect the four wires.

**Problem: The number fluctuates wildly, jumping from 20 centimeters to 200 centimeters**
Cause: The target surface is too soft or at too much of an angle.
Solution: Use a flat, hard surface facing the module.

**Problem: The sketch fails to upload, or the Serial Monitor shows garbled text**
Cause: Upload failures are usually due to selecting the wrong port or board type.
Solution: Confirm the board type and port.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not reverse-connect VCC/GND.
