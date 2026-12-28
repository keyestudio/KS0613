# Project 14: Infrared Receiver Module

## Overview

The infrared light emitted by the remote control is invisible to the naked eye, but the receiver can convert it back into an electrical signal. This project does not decode button presses; it only counts the signal pin's logic-level transitions every 0.5 seconds and turns on the light if the count exceeds 3. The receiver contains an infrared photodiode and amplification and demodulation circuits: the remote control modulates infrared pulses with a 38kHz carrier, and the receiver filters out the carrier and restores the signal as a digital square wave output from OUT.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Infrared receiver module](../media/KS6036.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Infrared receiver module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the infrared receiver module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

The infrared receiver module is a new component appearing for the first time in this project kit. Let's take two minutes to get to know it.

The module's core is a black, integrated infrared receiver (typically a model in the VS1838 family). Its front looks like a little plastic “eye” with one corner flattened, and it receives infrared light and processes the signal. It is soldered onto a small circuit board, with three pins extending from the edge of the board and lettering printed beside them. Look carefully at the silkscreen; the pins are:

- **S**: The first letter of the English word Signal, meaning “signal.” Whatever the module detects is communicated to us through this pin.
- **V**: An abbreviation of the English term VCC, meaning “power positive.” It supplies power to the module and connects to the controller board's 5V.
- **G**: An abbreviation of the English term GND, meaning “ground,” or the negative power terminal. It connects to the controller board's GND.

![Pinout diagram](../media/KS6036_pinout.png)

The image above shows the module's pin definitions. The S, V, and G pins each have a separate function. When wiring, check against this diagram to confirm their orientation; this is much more reliable than plugging them in by guesswork.

(Identify the letters, not the positions)

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital (demodulated output) |
| Carrier frequency | 38 kHz |
## How it works

The infrared receiver contains an infrared photodiode and amplification and demodulation circuits.

The remote control emits infrared pulses modulated with a 38kHz carrier: when transmitting a LOW logic level, its LED flashes at 38kHz and the receiver outputs a LOW logic level; when idle, it outputs a HIGH logic level (as shown in the timing diagram).

The receiver demodulates the received infrared light and restores it as a digital square wave, output from the OUT pin.

The controller board can decode the widths of these HIGH and LOW logic levels according to the protocol to obtain the value of the button pressed on the remote control.

It only receives and does not transmit, and is sensitive only to modulated signals near 38kHz, so it can suppress some ambient-light interference; it may still be affected by strong light or fluorescent lamps, and does not completely keep sunlight and lamplight out.

![Schematic](../media/KS6036.png)

For example: this module is like an “ear wearing sunglasses that listens only for a specific secret signal.” In a noisy environment (sunlight and light bulbs both contain infrared), it does not listen indiscriminately. Only when it hears the specific rhythm of a remote control does it respond, and it tells us through the S wire.

It is responsible only for receiving and demodulating; decoding must be done by the program (the NEC protocol is the most common); it is susceptible to interference under strong light or fluorescent lamps.

The infrared light emitted by the remote control is invisible to the naked eye, but the receiver can convert it back into an electrical signal.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Infrared receiver module **S** (signal) | **Digital pin 2** | The module uses this wire to tell the controller board what it “sees”; in the code, write `irPin = 2` |
| Infrared receiver module **V** (positive power) | **5V** | Powers the module. Connecting it incorrectly may burn out the module; be sure to confirm it is 5V, not 3.3V or another socket. |
| Infrared receiver module **G** (ground) | **GND** | Power circuit ground; must be connected. The module will not work if it is not connected. |

![Wiring diagram](../media/p14_wiring.png)

The overall wiring is simple: first power the module (V to 5V, G to GND), then connect the module’s signal wire S to a digital pin on the controller board. Wiring points: the infrared receiver should face outward, remain unobstructed, and not be placed against metal.

## Example sketch

This program counts and prints the number of logic-level changes on the infrared receiver module’s signal pin every 0.5 seconds; if there are more than 3 changes within half a second, it lights the onboard LED.

```cpp
/*
 * File name: IR Receiver
 * Function: IR receiver detects remote control signals
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int irPin = 2; // IR receiver S pin connected to digital pin 2
const int ledPin = 13; // Onboard LED

int lastState = HIGH; // Previous level
unsigned long changeCount = 0; // Number of level changes within 0.5 s
unsigned long lastReport = 0; // Time of the last report

void setup() {
 pinMode(irPin, INPUT); // Set the signal pin as input
 pinMode(ledPin, OUTPUT); // Set the onboard LED as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("IR Receiver Ready");
}

void loop() {
 int state = digitalRead(irPin); // Read the current level

 if (state != lastState) { // Level differs from last time, meaning one transition
 changeCount++;
 lastState = state;
 }

 if (millis() - lastReport >= 500) { // Count once every 0.5 s
 lastReport = millis();

 Serial.print("Level changes in 0.5s: ");
 Serial.println(changeCount);

 digitalWrite(ledPin, changeCount > 3); // More than 3 changes means an IR signal was received

 changeCount = 0; // Reset to zero for the next 0.5 s
 }
}
```

Upload method: connect the USB Type-B cable, select the correct controller board model and port in the software, then click the upload button. When you see the message “Upload successful,” click the **Serial Monitor** icon in the upper right, and set the baud rate at the lower right to **115200**.

## Code explanation

**1. Pin Constants**

```cpp
const int irPin = 2;
const int ledPin = 13;
```
Write the pin number in only one place; when connecting the module to a different pin, change only this line.

**2. State variables**

```cpp
int lastState = HIGH;
unsigned long changeCount = 0;
unsigned long lastReport = 0;
```
`lastState` stores the last-read logic level, with an initial value of `HIGH` (S is HIGH when there is no signal), to avoid falsely detecting a transition in the first loop; `changeCount` counts the number of transitions; `lastReport` records the time of the previous count. The latter two use `unsigned long`, because the value of `millis()` keeps increasing, and using `int` would cause an overflow.

**3. `setup()`**

```cpp
pinMode(irPin, INPUT);
pinMode(ledPin, OUTPUT);
Serial.begin(115200);
Serial.println("IR Receiver Ready");
```
The input pin receives signals, and the output pin lights the LED; the Serial Monitor baud rate must match, or the text will be garbled; finally, print a line to confirm that the program has started.

**4. Read the logic level and count**

```cpp
int state = digitalRead(irPin);
if (state != lastState) {
 changeCount++;
 lastState = state;
}
```
`!=` means “the current value is not equal to the previous one,” indicating that the logic level has just changed; the count is therefore incremented and the stored value updated.

**5. Report every 0.5 seconds**

```cpp
if (millis() - lastReport >= 500) {
 lastReport = millis();
 ...
 changeCount = 0;
}
```
When 500 milliseconds have elapsed since the previous count, print once and reset the count to zero to start counting again; reducing 500 makes updates faster but the values smaller, while increasing it makes the response less sensitive.

**6. Make a decision and light the LED**

```cpp
digitalWrite(ledPin, changeCount > 3);
```
A remote-control signal is considered received only after more than 3 transitions. Setting the threshold to 0 will cause false triggering due to power fluctuations and static electricity, while setting it too high requires you to be closer and press harder.

## Expected results

![Experimental result](../media/p14_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the sketch uploads successfully, observe the following in order:

**Step one: Do nothing.** Open the Serial Monitor (baud rate 115200). You will first see `IR Receiver Ready`, then approximately every half second, a line showing a count of logic level changes such as `Level changes in 0.5s: 0` will appear:

The digital reading remains steadily at 0, and the onboard LED stays off, indicating that the module is powered normally and is quietly “listening,” and that the program is also running normally in a loop.

**Step two: Get a remote control from home.** A remote control for a TV, set-top box, air conditioner, or fan will do—any one is fine. Point the **top end of the remote control (the end with the small LED)** at the module's black receiver head, from a distance of 5～20 cm, and press any button once.

You will see:

- The number on the screen suddenly jumps to tens or even over a hundred (the screenshot shows a measured value of 72) (the value depends on how hard and how long you press each time).
- At the same time, the onboard LED **lights up for about half a second**, then turns off.
- After you release the button, the number returns to 0, and the LED remains off.

**Press it several times in a row**, and the number will keep changing while the small light flashes.

When the remote control is not pressed, the digital value remains steadily at 0; when the remote control is pressed, the value jumps noticeably higher and the small LED lights up. If the second result does not occur, don't rush to suspect that the module is faulty; follow the troubleshooting steps in the next section.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p14_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: When pressing the remote control, the number on the screen does not change, and the small light does not turn on**
Cause: Wiring issue—the S wire is not fully inserted or is plugged into the wrong hole (for example, A2 instead of 2).
Solution: Disconnect the power and check that S→2, V→5V, and G→GND.

**Problem: The Serial Monitor shows only garbled text, or no text at all**
Cause: The baud rates do not match.
Solution: Select 115200 baud in the Serial Monitor.

**Problem: The numbers keep jumping around and the small LED keeps flashing even though no buttons on the remote control have been pressed**
Cause: Interference from a strong infrared source nearby.
Solution: Block out the light and check whether the number stays steady at 0.

Safety tips: Disconnect power before wiring to prevent short circuits; do not reverse the V/G connections; do not poke the pin headers with metal objects or press them against a metal tabletop.
