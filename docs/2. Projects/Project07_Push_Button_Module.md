# Project 07: Button Module

## Overview

Starting with this project, the controller board begins reading the outside world. The module has a soldered pull-up resistor, which keeps the signal pin steadily at a HIGH logic level when no one is pressing the button; when pressed, the signal pin is shorted to ground and becomes a LOW logic level. This is the first time input and output form a closed loop: the reading determines the action.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Button module](../media/KS6012.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Button module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the button module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

Tip: The controller board already has a small LED built in, connected to pin 13 on the board. So we don't need to prepare an extra LED for this project; the onboard one is enough to observe the results.

## Getting to know the component
Held in your hand, it is a very small circuit board, with a small button with a square cap in the middle and three metal pins extending from the edge. Letters are printed next to the three pins: S, V, and G:

- **S** is short for Signal and is responsible for telling the controller board that the button has been pressed;
- **V** is the power supply; the module needs power to work;
- **G** is ground, also known as the negative return terminal.

![Pinout diagram](../media/KS6012_pinout.png)

The figure above shows the pinout diagram of the button module. Please note: the order of the three pins may vary slightly between module batches. Before wiring, be sure to check the letters printed on the board and follow the markings on the actual component. Do not connect it from memory.

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital |
| Trigger method | Conducts when pressed, disconnects when released |

This example uses a KS6012 button module with an onboard pull-up resistor: S is HIGH when released, and S is connected to ground and LOW when pressed, so the program uses `INPUT`. If you use a bare button without an onboard pull-up resistor or a module from another batch, you must use `INPUT_PULLUP` or add an external pull-up resistor; otherwise, the floating signal pin may trigger erroneously.
## How it works

Inside the button are two metal spring contacts that are normally separated, leaving the circuit open. When the cap is pressed, the contacts are pushed together, closing the contact and allowing current to flow. When released, they return to their original position by spring action, opening the circuit again.

So, a button is essentially a "switch controlled by hand."

A pull-up resistor is soldered to the module's spring contacts, which "gently pulls" the signal pin toward the power supply when no one is pressing the button, keeping it steadily at a HIGH logic level.

When released, S outputs a HIGH logic level (HIGH). When pressed, S is pulled to ground and becomes a LOW logic level (LOW), and the program determines the button state accordingly.

![Schematic](../media/KS6012.gif)

The advantage of this module is that the button and components such as the resistor are already soldered onto the board. You only need to supply power and connect one signal wire, and it is ready to use. We have already covered the controller board and jumper wires, so we will not repeat that here and will get straight to the point.

When a mechanical button is pressed or released, its contacts bounce rapidly, and the digital pin may repeatedly read HIGH and LOW over a few milliseconds. This is called bouncing. If you directly use one press to increment or decrement a counter, a single press may be interpreted as multiple presses. Therefore, programs often wait 10～20 milliseconds and then check again, or wait for the state to stabilize after a change. This is called software debouncing. The module’s pull-up resistor is typically around 10 kΩ, so it consumes only a very small current when idle.

### Specifications
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | D2 (digital pin 2) | Outputs a LOW logic level when pressed and a HIGH logic level when released |
| V (power) | 5V | Supplies power to the module |
| G (ground) | GND | Shares a common ground with the controller board so the circuit can form a loop |

![Wiring diagram](../media/p07_wiring.png)

## Example sketch

This sketch is intended to work as follows: when you press and hold the button, the small onboard LED lights up; when you release the button, the LED turns off. The Serial Monitor simultaneously prints whether the button is pressed or released.

```cpp
/*
 * File name: Button
 * Function: Hold the button to light the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 07 - Button module: hold the button to light the onboard LED, release to turn it off
const int buttonPin = 2; // Button module S pin connected to D2
const int ledPin = 13; // Onboard LED connected to D13

int lastState = HIGH; // Remember the previous button state

void setup() {
 pinMode(buttonPin, INPUT); // The module has a pull-up resistor, so normal input is fine
 pinMode(ledPin, OUTPUT); // Set the onboard LED as output
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 int buttonState = digitalRead(buttonPin); // Read the current button state

 digitalWrite(ledPin, buttonState == LOW); // LOW = pressed -> LED on

 if (buttonState != lastState) { // Print only on state change to avoid flooding
 if (buttonState == LOW) {
 Serial.println("Button pressed - LED ON");
 } else {
 Serial.println("Button released - LED OFF");
 }
 lastState = buttonState;
 }
}
```

Copy this entire sketch and upload it to the controller board, and it will run right away.

## Code explanation

This sketch implements the core function of the button module. Let’s look at it in sections:

*   We’ll go through this sketch section by section, explaining “why it is written this way” each time.

**1. Code analysis**

```cpp
const int buttonPin = 2;
const int ledPin = 13;
int lastState = HIGH;
```

*   The first two lines give the pins names. `const` means “this value will not change later,” which is a good habit. Why not just write the numbers 2 and 13 directly? Because if you want to move the button to pin 3 later, you only need to change this line instead of searching for the number throughout the entire sketch. If you change `buttonPin` to 3, you must also move the jumper wire to D3. The code and wiring must match; this is one of the easiest mistakes for beginners to make.
*   `int lastState = HIGH;`: Remember the previous button state and use it to determine whether the state has changed. Print to the Serial Monitor only when it changes, to avoid flooding it with output.

**2. Code explanation**

```cpp
pinMode(buttonPin, INPUT);
```

*   Tell the controller board: “Pin 2 is an input; I want to listen for signals here.” Because the KS6012 button module has a built-in pull-up resistor, the S pin already has a stable HIGH logic level when the button is released, so `INPUT` is sufficient here; there is no need to enable the Uno’s internal pull-up. If you use a button module without a built-in pull-up, change this to `INPUT_PULLUP` (or connect an external pull-up), and verify the active logic level when pressed.
*   At the end of `setup()`, `Serial.begin(115200);` is also called to open the serial port and set the baud rate to 115200.

**3. Code explanation**

```cpp
pinMode(ledPin, OUTPUT);
```

*   Tell the controller board: “Pin 13 is an output; I want to use it to drive the LED.”

**4. Code explanation**

```cpp
int buttonState = digitalRead(buttonPin);
```

*   This is the key part of the sketch. `digitalRead()` immediately checks whether pin 2 is HIGH or LOW and stores the result in the variable `buttonState`. `int` means that this variable stores an integer; HIGH is actually 1, and LOW is 0.

**5. Code explanation**

```cpp
digitalWrite(ledPin, buttonState == LOW);
```

*   This line performs both “judgment” and “output”: `buttonState == LOW` is a condition. If it is true (LOW logic level is read; the button is pressed), it outputs a HIGH logic level and the LED lights up; if it is false (the button is released and HIGH is read), it outputs a LOW logic level and the LED goes out. Note that `==` means “compare whether equal,” while a single equals sign, `=`, means “assign the value on the right to the left.” They are completely different.

*   If you want to change something and try it: change `buttonState == LOW` to `buttonState == HIGH`, and you’ll find that the behavior is completely reversed—the light is on when released and off when held down. This does not mean the program is broken; the condition has been reversed. Try it yourself once, and you’ll remember “active LOW” especially well.

**6. Code explanation: Printing state changes to the Serial Monitor**

```cpp
if (buttonState != lastState) {
  if (buttonState == LOW) {
    Serial.println("Button pressed - LED ON");
  } else {
    Serial.println("Button released - LED OFF");
  }
  lastState = buttonState;
}
```

*   `buttonState != lastState` is true only when the button state differs from the previous state: it prints `Button pressed - LED ON` at the instant the button is pressed and `Button released - LED OFF` at the instant it is released. It does not repeatedly print while the button is held down or continuously left released.

## Expected results

![Experimental result](../media/p07_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading the sketch, observe the following sequence:

1. Right after powering on, before your finger touches the button, the onboard indicator light is **off**.
2. Press and hold the button cap with your finger. The LED **lights up immediately**, almost in sync, with no perceptible delay.
3. Release your finger, and the LED **goes out immediately**.
4. Press it quickly several times in a row, and the LED flashes along with each press of your finger, as if responding to you.

The finger and light basically act “in sync”—hold the button down and the light comes on; release it and the light goes out. The example sketch only reads the logic level repeatedly and does not include dedicated debouncing: mechanical buttons experience contact bounce at the moment they are pressed or released. If sampling happens right at this transition, brief extra toggles may occur. If the light flickers while the button is held down, first check whether the jumper wires are fully inserted. If the wiring is secure, software debouncing is needed (for example, wait 10–20 ms after detecting a change, then check again). Be sure to debounce when using the button for counting or state switching; do not rely on this example to guarantee that there will “never be any bounce.”

Open the Serial Monitor (baud rate 115200). Press and hold the button to print `Button pressed - LED ON`; release it to print `Button released - LED OFF`. Each change prints only one line.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p07_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The light stays on and does not change whether the button is pressed or not**
Cause: The signal wire is not connected properly.
Solution: With the power off, check S→D2, V→5V, and G→GND.

**Problem: The light flickers while the button is held down, and disconnects with the slightest finger movement**
Cause: The female end of the jumper wire is not fully inserted into the module’s pin header.
Solution: Unplug the three wires and reinsert them fully.

**Problem: The board does not respond at all after powering on, and the light does not come on**
Cause: The USB Type-B cable is not fully inserted.
Solution: Reinsert both ends of the USB cable.

Safety tip: Disconnect the power before wiring; never connect 5V directly to GND.
