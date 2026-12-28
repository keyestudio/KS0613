# Project 36: Knock Sensor

## Overview

Sustained pressure is easy to measure, but brief knocks are easy to miss. Inside the knock sensor is a piezoelectric ceramic element. When struck, it bends and deforms, producing a voltage across its two ends. After conditioning the signal, the module outputs a very brief logic-level transition from its signal pin.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Knock sensor](../media/KS6021.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Knock sensor ×1 | Jumper wires ×3 | USB Type-B cable ×1 |

**Component description**: The controller board is an Arduino Uno. This project mainly uses the knock sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

Take a close look at the module in your hand. It is a very small circuit board. On the front is a sensing element that is very sensitive to knocks and vibrations, and inside the module is a small circuit that handles the “decision-making.” A row of metal pins extends from one side of the board. In this project, we only use the three labeled **S, V, G**:

- **S (Signal)**: This is the module’s “mouth.” It normally outputs a HIGH logic level. The instant it is knocked, it switches to a LOW logic level, then quickly returns to HIGH, using this transition to tell the controller board, “Someone just knocked me.”
- **V (VCC, power)**: The pin that powers the module. In this project, connect it to 5V on the controller board.
- **G (GND, ground)**: The “exit” for the circuit. It must be connected; otherwise, current cannot flow and the module will not work at all.

One more thing: this module outputs a **digital signal** with only two states—it is normally HIGH, and changes to LOW at the instant it is knocked. So the controller board does not need to read continuously changing analog values; it only needs to detect that instant when the signal changes from HIGH to LOW.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital (falling-edge pulse) |
| Sensing element | Piezoelectric disc / vibration switch |
## How it works

Inside the knock sensor is a piezoelectric ceramic disc attached to a vibrating surface.

The mechanical vibrations caused by a knock bend and deform the ceramic disc, producing a voltage across its two ends—this is the piezoelectric effect.

The module’s internal circuit amplifies and shapes the weak voltage, outputting clean digital pulses from the S pin: it stays at a HIGH logic level when idle, is quickly pulled LOW when tapped, and then automatically returns to a HIGH logic level.

On the Arduino Uno, digital pin 2 corresponds to external interrupt 0 (INT0). Connect S to pin 2, and use `attachInterrupt(0, StateChanged, FALLING)` to set the trigger mode to falling edge (HIGH→LOW). The interrupt function executes immediately as soon as a pulse occurs; this is much more reliable than repeatedly `digitalRead()` in `loop()`.

![Schematic](../media/KS6021.png)

![Pinout diagram](../media/KS6021_pinout.png)

If the module you have is labeled with full names such as GND / VCC / SIG, they mean the same thing: SIG is S, VCC is V, and GND is G. Simply match them one-to-one when wiring.

When the piezoelectric ceramic deforms under force, charges separate on its two electrodes, producing a brief high-voltage pulse. After amplification and shaping by the module, this becomes a clean LOW logic level that the digital pin can easily recognize. A falling-edge interrupt is more responsive than polling and can catch taps lasting only milliseconds. However, residual vibration in the ceramic disc can produce multiple pulses from one tap, so the program needs a lockout window of tens to hundreds of milliseconds to prevent repeated triggering. The ceramic disc must be firmly attached to the vibrating surface, and the tapping force kept consistent, for triggering to be stable.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S (signal) | Digital pin 2 (external interrupt 0) | The module sends the falling-edge pulse indicating a “tap” to the controller board through this wire |
| V (power) | 5V | Supplies power to the module; it must be 5V and must not be connected to 3.3V or VIN |
| G (ground) | GND | The circuit’s return path; it must be connected or the module will not work |

![Wiring diagram](../media/p36_wiring.png)

Wiring note: S must be connected to digital pin 2 (INT0). Do not connect it to serial pins 0/1, or the external interrupt will not receive the signal or the upload may fail.

## Example sketch

This program uses an external interrupt to monitor pin 2. Each time the module outputs a falling edge (“HIGH→LOW”), it records one tap. The main loop turns on the onboard LED for 2 seconds and then turns it off, while printing the tap count in the Serial Monitor. Copy the entire code below into the Arduino IDE, select the board and port, and click Upload.

```cpp
/*
 * File name: Knock Sensor
 * Function: Knock sensor counts knocks by external interrupt
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <util/atomic.h>

const int interruptA = 0; // Interrupt 0 is at digital pin 2
const int LED = 13; // Onboard LED
const unsigned long LED_ON_MS = 2000; // LED stays on for 2 s after each knock
const unsigned long DEBOUNCE_MS = 150; // Ignore bounce within 150 ms

volatile int knockCount = 0; // Changed inside the ISR, so mark it volatile
volatile unsigned long lastKnock = 0; // Time of the last accepted knock

void StateChanged() { // Runs when pin 2 goes from HIGH to LOW
 unsigned long now = millis();
 if (now - lastKnock >= DEBOUNCE_MS) { // One knock counts only once
  lastKnock = now;
  knockCount++;
 }
}

void setup() {
 pinMode(2, INPUT); // S pin outputs a digital level (idle HIGH, knock LOW)
 pinMode(LED, OUTPUT); // Set LED to output
 digitalWrite(LED, LOW);
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Knock Sensor Ready");
 attachInterrupt(interruptA, StateChanged, FALLING); // Trigger on falling edge
}

void loop() {
 static int shownCount = 0; // Last count already shown
 static unsigned long ledStart = 0; // Time when the LED was lit
 static bool ledOn = false; // Whether the LED is still in its 2 s window

 int count;
 ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
  count = knockCount;
 }

 if (count != shownCount) { // A new knock was captured
  shownCount = count;
  ledStart = millis();
  ledOn = true;
  digitalWrite(LED, HIGH); // LED is on
  Serial.print("Knock! No. ");
  Serial.print(count);
  Serial.println(" knocks");
 }

 if (ledOn && (millis() - ledStart >= LED_ON_MS)) {
  digitalWrite(LED, LOW); // LED gets dim after 2 s
  ledOn = false;
 }
}
```

After the upload is complete, open the Serial Monitor, set the baud rate in the lower-right corner to **115200**, and then start tapping.

## Code explanation

**1. Pins and constants**

```cpp
const int interruptA = 0; // Interrupt 0 is at digital pin 2
const int LED = 13; // Onboard LED
const unsigned long LED_ON_MS = 2000; // LED stays on for 2 s after each knock
const unsigned long DEBOUNCE_MS = 150; // Ignore bounce within 150 ms
```

`interruptA = 0` indicates the use of external interrupt 0, which is fixed to digital pin 2 on the Uno; `LED = 13` is the onboard LED. `LED_ON_MS` and `DEBOUNCE_MS` are defined using `unsigned long` because `millis()` returns an unsigned long integer, and the types must match when subtracting times.

**2. Interrupt function `StateChanged()`**

```cpp
void StateChanged() { // Runs when pin 2 goes from HIGH to LOW
 unsigned long now = millis();
 if (now - lastKnock >= DEBOUNCE_MS) { // One knock counts only once
  lastKnock = now;
  knockCount++;
 }
}
```

`StateChanged()` does not need to be called in `loop()`: the hardware triggers it automatically when the level on pin 2 changes from HIGH to LOW. The function first checks whether more than 150 milliseconds have passed since the previous count—a single tap’s mechanical bounce can produce multiple falling edges within tens of milliseconds, and this “debouncing” ensures that one tap is counted only once. `knockCount` and `lastKnock` are modified in the interrupt, so `volatile` must be added when declaring them to tell the compiler to reread them from memory each time instead of optimizing this away.

**3. Initialization in `setup()`**

```cpp
pinMode(2, INPUT); // S pin outputs a digital level (idle HIGH, knock LOW)
pinMode(LED, OUTPUT); // Set LED to output
Serial.begin(115200); // Open serial at 115200 baud
attachInterrupt(interruptA, StateChanged, FALLING); // Trigger on falling edge
```

`attachInterrupt(interruptA, StateChanged, FALLING)` is the key: attach `StateChanged()` to interrupt 0 (digital pin 2), and select `FALLING` as the trigger mode (falling edge, that is, the instant the logic level changes from HIGH to LOW). The Serial baud rate of 115200 must match the Serial Monitor, or the output will be garbled.

**4. Respond to a single tap in `loop()`**

```cpp
int count;
ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
 count = knockCount;
}

if (count != shownCount) { // A new knock was captured
```

First, `#include <util/atomic.h>` at the top of the file. `volatile` ensures the variable is read from memory each time; the Uno is an 8-bit AVR, and reading or writing a 16-bit counter is not an atomic operation, so use a short critical section when copying the counter: `ATOMIC_BLOCK(ATOMIC_RESTORESTATE)` temporarily disables interrupts only for these lines that copy `knockCount`; interrupts are restored to their previous state as soon as the code block ends. Keep Serial printing and LED control outside the critical section to avoid keeping interrupts disabled for too long. As soon as the count differs from the last displayed value, a new tap has occurred: light the LED and print the sequence number to Serial.

**5. Keep the light on for 2 seconds with `millis()`**

```cpp
if (ledOn && (millis() - ledStart >= LED_ON_MS)) {
 digitalWrite(LED, LOW); // LED gets dim after 2 s
 ledOn = false;
}
```

Here, `delay(2000)` is not used to wait 2 seconds and then turn the light off. There are two reasons: first, calling `delay()` inside an interrupt function would leave the CPU waiting idly in the interrupt, stopping all other interrupts and the main loop; second, during `delay()`, the main loop can do nothing, including responding promptly to another tap. Instead, use `millis()` to record when the light turns on, and turn it off when the time is up. Another tap within the 2 seconds can still be counted immediately and restarts the timer.

**Why not turn on the light and delay directly in the interrupt?**

## Expected results

After the sketch uploads successfully, you will see the following results. Check them one by one:

**1. At power-up**: The small onboard light will flash once (this is normal and is a trace left by uploading the program), then turn off.

**2. In the Serial Monitor**: A `Knock Sensor Ready` ready message appears immediately, indicating that the program is running.

**3. Gently tap the module with your finger** (tap the module itself, or the tabletop 2–3 cm beside it): The small light on the controller board will turn on for about 2 seconds, then turn off automatically. At the same time, a `Knock! No. 1 knocks` record will be printed to Serial and the count will increase by 1. Tap again and the count will continue to increase; the small light will stay on for a full 2 seconds from the most recent tap.

**4. When it means it did not work**: If the light never turns on no matter how you tap, and the Serial Monitor only shows that `Knock Sensor Ready` line, the program has not received an interrupt. Don't suspect a faulty component just yet; follow the troubleshooting steps below in order.

**5. Normal but somewhat annoying behavior**: Tapping a table leg or setting the module down on a table may also trigger it once. Taps less than 150 milliseconds apart are counted only once. This is not a fault: the module is inherently very sensitive to environmental vibration, and the program also implements debounce—it has “good hearing”; it is not “broken.”

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p36_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No response no matter how you tap; the Serial Monitor only shows `Knock Sensor Ready`**
Cause: S is connected to the wrong pin (for example, pin 4), or the module's output polarity is reversed.
Solution: Disconnect the power and confirm that S→2, V→5V, and G→GND are fully inserted; pin 2 on the Arduino Uno corresponds to interrupt 0. If the wiring is correct but there is still no response, change `FALLING` to `RISING` and try again (the trigger polarity is reversed on some module batches).

**Problem: It keeps printing “Knock” even though I haven’t knocked on it**
Cause: The module is very sensitive to vibration, or the debounce time is too short.
Solution: Place the module flat and leave the wires slack; you can increase `DEBOUNCE_MS` (for example, to 300).

**Problem: Compilation error saying the `attachInterrupt` parameter is incorrect**
Cause: The interrupt function has parameters or a return value, or the interrupt number or pin is incorrect.
Solution: The interrupt function must be written as `void StateChanged()`, with no parameters and no return value; on the Uno, interrupt 0 corresponds to digital pin 2.

Safety tip: Disconnect the power before wiring; connect V only to 5V. Do not connect it to 12V/VIN/an external power supply.
