# Project 35: Tilt Sensor

## Overview

You can tell whether a device is level or tilted without overcomplicating things with an angle sensor. It outputs a switching signal and can only answer whether a certain tilt angle has been exceeded; it cannot tell you the exact number of degrees. This project reads the module's state, turns on an LED and prints `TILT! Tilted` when tilted, and prints `Level - flat` when level.

## Required components

The components required for this project are listed in the table below; they are all from the learning kit.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Tilt sensor module](../media/KS6017.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Tilt sensor module ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses the tilt sensor module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is required. (Male-to-female jumper wires)

First clear a space on the desk and lay out the module and wires before getting started. This makes it less likely that you will mix up the wires.

## Getting to know the component

The controller board, jumper wires, and USB cable have been used many times in previous projects, so they are not introduced again here. **The new component is the tilt sensor module**; we’ll take a moment to get to know it.

![Pinout diagram](../media/KS6017_pinout.png)

- S: Signal pin. The module uses this wire to tell the controller board, “Am I tilted or level right now?”- V: The module’s power pin, connected to the controller board’s 5V; it supplies power to the module.- G: Ground, connected to the controller board’s GND; it serves as the circuit’s return path. Note: Do not connect these three letters incorrectly, especially V and G. Reversing them may damage the module. The back of the module usually has a small chip and several small components. These are its “brain,” responsible for converting the opening and closing of the small internal switch into clear electrical signals. You don’t need to worry about them; you only need to know how to use the three wires S, V, and G.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Trigger condition | When tilted into the operating position determined by the internal structure and mounting orientation, the ball shifts and the output switches |

It only outputs a switching signal indicating “whether the operating position has been reached”; it does not output an angle value. The trigger position is jointly determined by the internal structure and mounting orientation, so an exact threshold angle cannot be set.
## How it works

The tilt sensor contains a freely rolling small conductor (such as a metal ball or mercury bead) and fixed contacts.

When the module is level, the conductor rests between the contacts and the circuit is connected. Once tilted into the operating position determined by its structure and mounting orientation, the conductor rolls away from the contacts, the circuit opens, and the output logic level changes accordingly.

It can only determine “whether the operating position has been reached” and outputs a switching signal. The trigger point is determined by the component’s structure and mounting orientation; it cannot be set to an exact angle or measure a specific angle.

The controller board can read the digital pin to determine whether the device is upright or tilted over.

It is suitable for tilt-over alarms and position detection. Some products on the market contain mercury, so take care when using and handling them.

![Schematic](../media/KS6017.gif)

You can tell whether a device is level or tilted without overcomplicating things with an angle sensor. It outputs a switching signal and can only answer whether a certain tilt angle has been exceeded; it cannot tell you the exact number of degrees. This project reads the module's state, turns on an LED and prints `TILT! Tilted` when tilted, and prints `Level - flat` when level.

Tilt it and it changes; set it level and it returns to normal, while the text and indicator light always stay in sync.

If the text in the Serial Monitor never changes, don’t change the code yet. Check the wiring again—nine times out of ten, the S pin is in the wrong position or the wire is not firmly inserted.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | Digital pin 2 | The module uses this wire to report whether it is “level” or “tilted” |
| V (power) | 5V | Supplies power to the module; do not connect it to GND |
| G (ground) | GND | The circuit’s return path; must be connected |

![Wiring diagram](../media/p35_wiring.png)

## Example sketch

What this sketch does: continuously reads the tilt sensor’s state. When the module is tilted, it turns on the onboard light and prints `TILT! Tilted` to the Serial Monitor; when level, it turns off the light and prints `Level - flat`.

```cpp
/*
 * File name: Tilt Sensor
 * Function: Tilt sensor detects tilting
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int tiltPin = 2; // Tilt sensor S pin connected to digital pin 2
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(tiltPin, INPUT); // Set pin 2 as input to read the signal
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Tilt sensor ready");
}

void loop() {
 int state = digitalRead(tiltPin); // Read the current state

 if (state == LOW) { // The module outputs LOW when tilted
 digitalWrite(ledPin, HIGH);
 Serial.println("TILT! Tilted");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("Level - flat");
 }

 delay(200); // Wait 0.2 s before reading again to avoid flooding
}
```

You can copy the code directly into the editor and upload it. Once the upload is complete, open the Serial Monitor and set the baud rate to **115200** to see the text.

## Code explanation

This program implements the core functions of the tilt sensor. Let’s look at it in sections:

**1. Define the pin**

```cpp
const int tiltPin = 2;
const int ledPin = 13;
```

*   We store the pin numbers in named variables instead of writing the numbers 2 and 13 throughout the code. The benefit is that if you want to move the sensor to pin 3 later, you only need to change this line, and every place below that uses it will update automatically. `const` means “constant”; it tells the compiler that this number will not change in this program.

**2. Preparations in setup()**

```cpp
pinMode(tiltPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
```

*   The code in `setup()` runs only once after power-up or reset, so it is suitable for “setup work.”

- `pinMode(tiltPin, INPUT)`: Set pin 2 to **input**, meaning this pin is used to “listen” for signals from outside. If you omit this line, the pin is also an input by default, but explicitly stating it is good practice, as anyone reading the code can immediately see what it does.
- `pinMode(ledPin, OUTPUT)`: Set pin 13 to **output**, so it can actively supply power to light the LED. If it is set as an input and you try to light the LED, it will not light up.
- `Serial.begin(115200)`: Start serial communication and set the speed to 115200. Here, 115200 means “how many bits are sent per second”; you can think of it as the speaking speed between two people. **The controller board must use 115200, and the Serial Monitor must also be set to 115200**; otherwise, what you see will be garbled text.

**3. Read the status in loop()**

```cpp
int state = digitalRead(tiltPin);
```

*   `digitalRead()` takes a “look” at pin 2 and returns the result, which is either HIGH (HIGH logic level) or LOW (LOW logic level). We use the variable `state` to hold it so we can compare it later.

**4. Decisions and actions**

```cpp
if (state == LOW) {
 digitalWrite(ledPin, HIGH);
 Serial.println("TILT! Tilted");
} else {
 digitalWrite(ledPin, LOW);
 Serial.println("Level - flat");
}
```

*   `if ... else` means “if...otherwise”: if the status read is LOW, turn on the LED and print `TILT! Tilted`; otherwise, turn off the LED and print `Level - flat`.

*   Here are two things you can change and try for yourself once you understand them:

- If you find that **it displays `TILT! Tilted` when the module is laid flat**, this means the logic level direction of your module is opposite to the default assumption. Change `state == LOW` to `state == HIGH`; there is no need to change the rest of the code.
- Replace HIGH with LOW and LOW with HIGH in `digitalWrite(ledPin, HIGH)`, and the direction in which the LED turns on and off will also be reversed. You can use this to verify that you are indeed controlling it.

**5. Delay**

```cpp
delay(200);
```

*   `delay(200)` makes the program pause for 200 milliseconds (0.2 seconds) before continuing. Why pause? Because the loop can run tens of thousands of times per second. If it prints on every pass, the Serial Monitor will scroll down like a waterfall, and it will be impossible to read. Change 200 to 500 to slow down the printing; change it to 50 for a quicker response, but the screen will scroll faster.

## Expected results

After the sketch uploads successfully, you will see the following results:

1. **When first powered on**: The onboard LED is off (with the module laid flat). The Serial Monitor first shows one line of `Tilt sensor ready`, then repeatedly prints `Level - flat`.
2. **Slowly tilt the module**: When it reaches a certain angle, the steel ball inside the module rolls to one end, the onboard LED **lights up immediately**, and the serial line changes to `TILT! Tilted`.
3. **Return the module to an upright, flat position**: The LED turns off, and the serial output returns to `Level - flat`.
4. **Tilt and flatten it repeatedly**: The LED and text switch in sync, with almost no delay between responses (no more than 0.2 seconds). The screenshot shows `Level - flat` being printed continuously first, then changing to several consecutive lines of `TILT! Tilted` after tilting.

Tilt it and it changes; set it level and it returns to normal, while the text and indicator light always stay in sync.

If the text in the Serial Monitor stays the same, don’t change the code yet. Check the wiring again—most likely the S pin is in the wrong position or the wire isn’t inserted firmly.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p35_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No matter how you tilt the module, the Serial Monitor always prints the same text, and the small light does not change**
Cause: The S pin is not connected to pin 2.
Solution: Disconnect the power, reconnect S→2, V→5V, and G→GND, and gently pull to make sure the connections are secure.

**Problem: The text in the Serial Monitor and the small light change rapidly even though the module has barely moved**
Cause: The ball switch can chatter back and forth near its threshold angle.
Solution: Tilt the module to a clear angle or lay it flat and keep it still.

**Problem: The Serial Monitor shows garbled text or is completely blank when opened**
Cause: Garbled text is almost always caused by a baud rate mismatch—the program specifies 115200.
Solution: Set the monitor to 115200.

Safety tip: Disconnect the power before wiring to prevent short circuits; do not swap V and G; do not bend the module or poke the ball switch with a screwdriver.
