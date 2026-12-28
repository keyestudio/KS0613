# Project 39: Smart Firefighting Fan

## Overview

As soon as the flame sensor reports a fire, the fan should start turning and the light should change color—this project connects detection and action in a cause-and-effect relationship. The flame sensor is sensitive to infrared; the stronger the flame, the lower the reading, and the program uses flame < 500 to determine this. The 130 motor has a built-in H-bridge: IN- connects to PWM for speed control, and IN+ sets the direction (keep it at LOW logic level). The higher the duty cycle, the faster it turns; when triggered, it is set directly to full speed. The RGB module has a common cathode; red indicates firefighting in progress, and green indicates safety.

<span style="color:#e53935">⚠️ **Reminder: A DC power supply must be connected to drive the 130 motor. The DC power supply range is 7–12V.**</span>

![Arduino Uno DC power input (7~12V)](../media/UNO_DC_power.png)

> Power supply instructions: The **7–12V shown above is the range for the Arduino Uno barrel-jack DC input**. Power is supplied to the controller board after passing through the onboard voltage regulator; this is not the voltage that can be connected to the 130 motor module's V terminal. The 130 motor module has a rated operating voltage of **DC 5 V** (see the project 28 specifications table). In this example, it is powered from the Uno's 5V pin as shown in the wiring table. Never connect 7–12V to the module's V terminal. The module's G pin must be connected to Uno GND to establish a common ground. When debugging with only a USB Type-B cable connected, the Uno's 5V comes from the computer's USB port and is subject to its current limit (about 500 mA for standard USB 2.0, less the power consumed by the onboard components and sensors). When 7–12V is supplied through the barrel jack, 5V is provided by the onboard voltage regulator, which also has a current limit. The motor's startup and stall currents are relatively high. USB or onboard 5V is suitable only for short, light-load demonstrations. If you notice a significant decrease in speed, the controller board resetting, or unstable power, power the motor module separately according to its rated DC 5V and connect its ground to the Uno's ground. Do not connect the external power supply's positive terminal to the Uno's 5V / USB power rail, and do not connect 7–12V directly to the module's V terminal.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×11 | USB Type-B cable ×1 |
| ![Flame sensor](../media/KS6020.jpg) | ![130 motor module](../media/KS6038.jpg) | ![RGB module](../media/KS6074.jpg) |
| Flame sensor ×1 | 130 motor module ×1 | RGB module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses a flame sensor, a 130 motor module, and an RGB module. (Male-to-female jumper wires)

> Tip: The RGB module here is the standard version with three signal wires (R/G/B), not the single-wire version of the 6812. You can tell them apart by counting the pins.

## How it works

The three modules in this project each have a separate job: the flame sensor "detects fire," the motor "blows air," and the RGB light "reports the status."

How the flame sensor detects: It works using a photosensitive tube that is sensitive to infrared light.   

![Flame sensor principle](../media/KS6020.gif)

The controller board uses PWM (pulse-width modulation) to control the motor: the greater the proportion of time the signal is HIGH during each cycle, the higher the average voltage supplied to the motor, and the faster it spins. The 130 motor module has a built-in H-bridge. IN- is the speed-control input, and the HIGH/LOW logic level at IN+ determines the direction. In this project, IN+ is kept LOW and IN- is connected to PWM, so the motor blows air forward. Note that when both pins are HIGH, the H-bridge brakes the motor and stops it, so the direction pin must be kept LOW and must not be driven HIGH.

![130 motor module principle](../media/KS6038.gif)

How the RGB light displays status: The standard RGB module contains three independent LEDs. The R, G, and B wires each control one color. The module has a common cathode, and a HIGH logic level turns the LEDs on.

As soon as the flame sensor reports a fire, the fan should start spinning and the light should change color—the detection and response are connected as cause and effect in this project. The flame sensor is sensitive to infrared, and the lower the reading, the stronger the flame; the sketch uses flame < 500 as the threshold. The 130 motor has a built-in H-bridge; IN- is connected to PWM for speed control, and IN+ sets the direction (kept LOW). The higher the duty cycle, the faster it spins; when triggered, it is set directly to full speed. The RGB module has a common cathode; the red light indicates that firefighting is in progress, and the green light indicates safety.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| A / AO | A0 | Analog signal; the stronger the flame, the more noticeably the reading changes |
| VCC | 5V | Module power supply |
| GND | GND | Ground |
| D / DO | Not connected | Digital output pin; this lesson reads only the analog value |

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| IN+ | Digital pin 9 | H-bridge direction input; kept LOW in this project (blows air forward) |
| IN- | Digital pin 10 (marked “~10” on the board) | H-bridge input, connected to a PWM pin for speed control; the larger the duty cycle, the faster it turns |
| V | 5V | Module power positive; powered by the controller board’s 5V supply |
| G | GND | Common ground; must share a ground with the controller board |

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| R | Digital pin 5 | Controls red |
| G | Digital pin 6 | Controls green (not ground) |
| B | Digital pin 7 | Controls blue |
| GND | GND | Common ground; must share a ground with the controller board |

![Wiring diagram](../media/p39_wiring.png)

Before wiring, unplug the USB Type-B cable from the controller board and disconnect the power.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p39_flowchart.png)

**Flow summary**: After init the fan is stopped and the green LED is on; the main loop reads the flame sensor once per iteration. With no flame, the loop waits `delay(50)` (about 50 ms per read); when a reading below 500 means fire, the fan runs at full speed and the RGB turns red, then the branch waits `delay(200)` plus the final `delay(50)` (at least about 250 ms per read). Otherwise the fan stops and the green LED returns.

## Example sketch

This program continuously reads the flame sensor’s analog value. Once a flame is detected, it runs the motor at maximum speed to blow air and turns the RGB light red to indicate “extinguishing”; after the flame goes out, the motor stops and the RGB light turns green to indicate “safe.”

```cpp
/*
 * File name: Smart Fire-Fighting Fan
 * Function: Flame triggers the fan and a red warning
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#define FLAME_PIN A0 // Flame sensor signal pin
#define MOTOR_IN_PLUS 9 // 130 motor IN+ pin (direction, held LOW)
#define MOTOR_IN_MINUS 10 // 130 motor IN- pin (PWM speed, HIGH = forward blow)
#define RGB_R 5 // RGB red pin
#define RGB_G 6 // RGB green pin
#define RGB_B 7 // RGB blue pin

const int flameThreshold = 500; // Flame detection threshold, adjust for the environment

void setColor(int r, int g, int b) {
 // The RGB module is common-cathode: HIGH turns the LED on
 digitalWrite(RGB_R, r ? HIGH : LOW);
 digitalWrite(RGB_G, g ? HIGH : LOW);
 digitalWrite(RGB_B, b ? HIGH : LOW);
}

void setup() {
 Serial.begin(115200);
 pinMode(FLAME_PIN, INPUT);
 pinMode(MOTOR_IN_PLUS, OUTPUT);
 pinMode(MOTOR_IN_MINUS, OUTPUT);
 digitalWrite(MOTOR_IN_PLUS, LOW); // direction: forward blow
 pinMode(RGB_R, OUTPUT);
 pinMode(RGB_G, OUTPUT);
 pinMode(RGB_B, OUTPUT);
 setColor(0, 1, 0); // Initial: green LED means safe
}

void loop() {
 int flame = analogRead(FLAME_PIN);
 Serial.println(flame);

 if (flame < flameThreshold) {
 // Flame detected: full-speed fan to put out the fire, red LED warning
 analogWrite(MOTOR_IN_MINUS, 255);
 setColor(1, 0, 0);
 delay(200);
 } else {
 // No flame: motor stops, green LED means safe
 analogWrite(MOTOR_IN_MINUS, 0);
 setColor(0, 1, 0);
 }
 delay(50);
}
```

## Code explanation

This program implements the core functions of the smart fire-extinguishing fan. Let’s look at it in sections:

**1. Pin definitions**

```cpp
#define FLAME_PIN A0
#define MOTOR_IN_PLUS 9
#define MOTOR_IN_MINUS 10
```

*   Assigning meaningful names to the pin numbers makes the program easy to read at a glance. When changing the wiring, you only need to change these lines. IN- is the H-bridge speed-control input and connects to a PWM pin marked with ~ (pin 10 is used in this project); IN+ determines the direction and is connected to pin 9 in this project, where it is kept LOW to set the direction so the fan blows forward.

**2. RGB color control**

```cpp
void setColor(int r, int g, int b) {
 digitalWrite(RGB_R, r ? HIGH : LOW);
 ...
}
```

*   We wrote a small function specifically to control the color. When calling it, you only need to pass three 0s or 1s: `setColor(1, 0, 0)` is red, and `setColor(0, 1, 0)` is green. This way, you don’t have to repeatedly write three lines of `digitalWrite` in the main loop. The RGB module in this kit has a common cathode, and lights up when driven HIGH, so passing 1 corresponds to on.

**3. Flame detection and motor control**

```cpp
if (flame < flameThreshold) {
 analogWrite(MOTOR_IN_MINUS, 255);
 setColor(1, 0, 0);
}
```

*   The flame sensor has a feature: **the reading actually decreases when a flame is detected** (the module outputs a LOW logic level to indicate a flame). Therefore, the condition is `flame < flameThreshold`. Be sure to remember this, as it differs from sound and light sensors.

*   `analogWrite(MOTOR_IN_MINUS, 255)` runs the motor at full speed (0～255 corresponds to 0%～100% speed); IN+ is pulled LOW in setup to set the direction, so the fan blows forward. If you want the fan to blow harder as the flame gets stronger, you can calculate the speed dynamically based on the reading, for example `analogWrite(MOTOR_IN_MINUS, map(flame, 0, 500, 255, 100))`.

**Why add delay(50)?** This is the **wait time / refresh interval** at the end of each loop: when there is no flame, sampling occurs about every 50 milliseconds, making the serial output easier to observe; when there is a flame, `delay(200)` is executed first as well, so each loop takes at least about 250 milliseconds. This is a delay, **not filtering or debouncing**; the program compares only a single reading with the threshold of 500, so if the reading fluctuates near the threshold, the motor may still repeatedly start and stop. For more stable switching, you can add a hysteresis range or confirm the result with multiple consecutive samples (not implemented in this example).

## Expected results

![Experimental result](../media/p39_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. Under normal conditions, the RGB LED displays green and the motor does not rotate. The Serial Monitor continuously prints the raw flame sensor readings. With no flame present, the readings are close to full scale (999 and 1000 in the screenshot).
2. Bring a lighter flame close to the sensor. The readings quickly drop below the threshold of 500 (41, 93, 90, and 79 in the screenshot).
3. As soon as the reading drops below 500, the RGB LED immediately turns red, and the motor starts spinning with a "whir" to blow air.
4. Move the flame away. The reading rises above 500 (951 in the screenshot), the RGB LED turns green again, and the motor stops.

Flame detected → red light + fan running; no flame → green light + fan stopped. Because the program makes decisions based on single readings and does not use hysteresis or confirm consecutive samples, switching may be unstable when readings are near the threshold of 500. If it stays triggered, the threshold is probably set too high or ambient light is interfering. If it never triggers, raise the threshold slightly.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p39_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*


## Troubleshooting and safety tips

**Problem: The motor keeps running, the RGB LED stays red, and it does not stop even after the flame is moved away**
Cause: The flame threshold is set too high.
Solution: Check the reading with no flame present.

**Problem: The motor does not run, but the RGB color changes normally**
Cause: IN- is not connected to a PWM pin, or IN+ is not connected properly.
Solution: Connect IN- to 10 (PWM ~) to control speed, and connect IN+ to 9 and keep it at LOW logic level. The motor runs only when both H-bridge inputs are connected.

**Problem: The RGB color is wrong; for example, blue is displayed when red is expected**
Cause: The R/G/B wires are connected to the wrong positions.
Solution: Check that R→5, G→6, and B→7.

Safety tip: Disconnect the power before wiring. Take care during the flame test, and extinguish the flame afterward.
