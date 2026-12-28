# Project 25: Obstacle Avoidance Sensor

## Overview

Sometimes you only need to know whether there is something in front of you, not how far away it is. An obstacle avoidance sensor outputs a digital signal. This project continuously reads the signal pin, turns on the light and prints a message when there is an obstacle, and turns the light off when there is none.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Obstacle avoidance sensor](../media/KS6019.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Obstacle avoidance sensor ×1 |

**Component description**: See the table above. The controller board is the controller board (Arduino Uno). Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

![Pinout diagram](../media/KS6019_pinout.png)

- S (Signal): The module’s “mouth.” It sends the result of its “is there something in front?” judgment from this pin as a HIGH or LOW logic level. Connect it to a digital pin on the controller board. - V (VCC, power): The module’s “food bowl.” Connect it to the controller board’s 5V pin so the module has power to operate. - G: Ground wire; connect it to the controller board’s GND. Together with V, it completes the current loop. Without it, the module will not work at all.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Obstacle avoidance sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 50 mA |
| Maximum power | 0.3 W |
| Control signal | Digital |
| Detection distance | 2 – 40 cm (adjustable with the onboard potentiometer) |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

Infrared reflective type. The detection distance for black/light-absorbing objects will be significantly shorter; readjust the threshold in strong light.

## How it works

The obstacle avoidance sensor consists of an infrared emitter and a receiver.

The potentiometer on the board is used to adjust the detection distance.

When there is no obstacle, no reflected light is received, and the output remains at one logic level; when there is an obstacle, reflected light is received, and the output switches.

The controller board can determine whether the path is blocked by reading a digital pin.

![Schematic](../media/KS6019.gif)

Sometimes you only need to know whether there is something in front of you, not how far away it is. An obstacle avoidance sensor outputs a digital signal. This project continuously reads the signal pin, turns on the light and prints a message when there is an obstacle, and turns the light off when there is none.

The Serial Monitor readings switch between 0 and 1 as your hand moves closer or farther away, the onboard LED turns on and off in sync, and the printed messages match the status.

**Four steps for calibrating the detection distance (the onboard potentiometer position and 2–40 cm parameter are initial references only; determine the setting through actual testing)**:

The infrared emitter sends out invisible light. When it encounters an object, some of the light is reflected to the receiver. The comparator circuit compares the reflected-light intensity with the reference voltage set by the potentiometer; when it exceeds the threshold, the output switches. Rotate the potentiometer to adjust the detection distance. Dark, light-absorbing materials reflect less light, and infrared in strong sunlight can also cause interference. During installation, point the sensor toward the direction being tested and keep it clean. While adjusting it, block the sensor with your hand and watch for changes in the logic level in the Serial Monitor.
## Wiring instructions

Disconnect the power, then wire the components according to the table below.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (Signal) | Digital pin 2 | The module sends the result of its “is there an obstacle?” judgment to the controller board from here |
| V (Power) | 5V | Supplies power to the module; connect it to the female header row marked 5V |
| G (Ground) | GND | Must be connected; together with 5V, it completes the current loop. Without it, the module will not work |

![Wiring diagram](../media/p25_wiring.png)

## Example sketch

This sketch makes the controller board continually “ask” the obstacle avoidance sensor whether there is something in front: when an obstacle is detected, it turns on the onboard LED and prints a message to the Serial Monitor; when there is no obstacle, it turns the LED off. You can copy the code below directly into the program and upload it.

```cpp
/*
 * File name: Obstacle Avoidance Sensor
 * Function: Obstacle avoidance sensor
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = 2; // Obstacle sensor S pin connected to this digital pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(sensorPin, INPUT); // Pin 2 receives the module signal
 pinMode(ledPin, OUTPUT); // Pin 13 is used to light the onboard LED
 Serial.begin(115200); // Open serial to view readings on the computer
}

void loop() {
 int sensorState = digitalRead(sensorPin); // Read the current level

 Serial.print("S = ");
 Serial.println(sensorState); // Print the 0 or 1 reading

 if (sensorState == LOW) { // LOW means an obstacle is detected
 digitalWrite(ledPin, HIGH);
 Serial.println("Obstacle detected");
 } else { // HIGH means the path is clear
 digitalWrite(ledPin, LOW);
 }

 delay(200); // Pause 0.2 s before checking again
}
```

After the upload is complete, open the Serial Monitor and set the baud rate to 115200 to see the readings refresh continuously.

## Code explanation

This sketch implements the core functions of the obstacle avoidance sensor. Let’s look at it in sections:

**1. Two constants**

```cpp
const int sensorPin = 2;
const int ledPin = 13;
```

*   We store the pin numbers in variables instead of writing the numbers 2 and 13 throughout the code. The benefit is practical: if you move the module to pin 3 later, you only need to change this line; you won’t have to search the whole document for “2.” `const` means “once set, it must not be changed,” preventing the pin number from being accidentally changed while the program is running.

**2. Set roles in setup()**

```cpp
pinMode(sensorPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```

*   `setup()` runs only once when power is applied or the board is reset, making it suitable for “one-time setup.” `pinMode(pin, INPUT)` tells the controller board: “This pin is an ear; it only listens to the voltage coming from outside.” If you omit it, the pin defaults to input mode, and the value read may be erratic. `pinMode(pin, OUTPUT)` means: “This pin is a mouth; I want it to actively supply power to light the small LED.”

*   `Serial.begin(115200)` starts serial communication. Here, 115200 is the “speaking speed” (baud rate), which must match the speed selected at the bottom right of the Serial Monitor; otherwise, you will see a jumble of garbled characters. This is a commonly used communication speed and generally does not need to be changed. If you do change it, you must change it in both the code and the monitor.

**3. Read the status in loop()**

```cpp
int sensorState = digitalRead(sensorPin);
```

*   `loop()` repeats over and over indefinitely, like continually patrolling. `digitalRead(2)` measures the voltage at pin 2: it returns 1 when the voltage is close to 5V and 0 when it is close to 0V. We store the result in `sensorState` to make it easier to check and print below.

**4. Use if to check and light the LED**

```cpp
if (sensorState == LOW) {
 digitalWrite(ledPin, HIGH);
 ...
```

*   `if` means “if…then…”. Note that two equal signs are used here, `==`. One equal sign means “assignment”; two equal signs mean “comparison.” Using one is the most common syntax error for beginners, and the program will fail to compile.

*   `digitalWrite(ledPin, HIGH)` supplies 5V to pin 13, turning on the onboard LED; `LOW` pulls it back to 0V, turning the LED off. If the module you bought outputs a HIGH logic level when an obstacle is detected, the results will be exactly the opposite—in this case, you do not need to reconnect the wires; just change the condition to `sensorState == HIGH`, and the logic will immediately match.

**5. delay(200)**

```cpp
delay(200);
```

*   Pause the program for 200 milliseconds. Without this, the Serial Monitor will print thousands of lines per second, scrolling across the screen so fast that you cannot make anything out. Changing it to `delay(1000)` makes it report once per second, which is suitable for observing slowly; changing it to `delay(50)` makes it more responsive, but printing will be faster. This value only affects the “pace at which you view the numbers”; it does not affect the module’s detection capability.

## Expected results

After the upload succeeds and the Serial Monitor is open (baud rate 115200), you should see the following sequence:

1. **When the area in front is clear**: The Serial Monitor prints one line of `S = 1` every 0.2 seconds, and the onboard LED stays off. If the module has its own indicator LED, it is usually off as well.
2. **Move your palm slowly closer**: Point your palm directly at the pair of small black tubes on the module and slowly approach from about 20～30 centimeters away. At a certain distance, the Serial Monitor will suddenly change to `S = 0`, and the next line will print `Obstacle detected`; at the same time, the onboard LED will light up.
3. **Hold your palm still**: The LED will stay lit, and the Serial Monitor will continue repeating `S = 0` and `Obstacle detected`. In the screenshot, `S = 0` is followed by `Obstacle detected`; after you move your palm away, it returns to `S = 1`.
4. **Move your palm away**: The LED turns off immediately, and the Serial Monitor returns to `S = 1`.

The serial readings can switch between 0 and 1 as the palm moves closer to or farther from the sensor, the onboard LED lights up and turns off in sync, and the printed message matches the state. If the onboard LED lights up and turns off but the serial output does not respond, the Serial Monitor is probably not open or the baud rate is incorrect; if the serial output changes but the LED does not light up, check whether `ledPin` is set to 13.

**Four steps for calibrating the detection distance (the onboard potentiometer position and 2–40 cm parameter are initial references only; determine the setting through actual testing)**:

1. **Record the baseline**: In the final operating environment, keep the target object away from the sensor and confirm that the Serial Monitor steadily outputs `S = 1` (unobstructed); note the state at this point.
2. **Record the trigger distance**: Slowly move the actual object to be detected (a palm, cardboard, or the target object) closer to the sensor from a distance, and note the distance at which the serial output just switches to `S = 0` and the LED lights up.
3. **Set the detection point**: Slowly turn the potentiometer with a small flat-head screwdriver to adjust the switching point to the required distance. The clockwise/counterclockwise direction should be determined by testing the module in this batch. Retest after each small adjustment to avoid making it so sensitive that it triggers falsely at a distance.
4. **Verify triggering and recovery**: Repeat approaching and moving away 3～5 times, both within and beyond the set distance. Confirm that it steadily outputs `S = 0` when approached and immediately returns to `S = 1` when moved away, without switching back and forth while stationary. Recalibrate when using dark-colored or furry objects, or in strong light.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p25_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The palm is far away, but the Serial Monitor keeps showing `Obstacle detected` and the LED stays on**
Cause: The module's potentiometer is set too sensitively.
Solution: Move your palm away and check whether the Serial Monitor returns to S=1.

**Problem: The Serial Monitor shows garbled text or will not open at all**
Cause: The baud rate is incorrect (the code uses 115200).
Solution: Set the Monitor to 115200.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not reverse V/G; do not place the back or metal parts on a metal tabletop.
