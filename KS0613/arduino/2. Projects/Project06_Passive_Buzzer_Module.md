# Project 06: Passive Buzzer Module

## Overview

With the same exterior but without the internal oscillator circuit, the sound must be driven directly by the controller board. In this project, the passive buzzer plays 8 ascending notes in sequence, each lasting about 0.4 seconds, then pauses before repeating. Pitch is determined by the signal frequency—a higher frequency produces a higher pitch, and a lower frequency produces a lower pitch; tone() outputs a square wave at the specified frequency, and arranging 8 frequencies in sequence creates a scale.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wire](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Passive buzzer module](../media/KS6011.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Passive buzzer module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses a passive buzzer module. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

This time, we only need three jumper wires: one for the signal, one for the 5V power supply, and one for ground. First, lay out the components and check that the pin header on the passive buzzer module is not bent, then start wiring.

## Getting to know the component

The new component in this project is the passive buzzer module. It has a small cylindrical buzzer on top and a small circuit board underneath, with three pin headers labeled S, V, and G.

- S: Signal input pin. The controller board sends the module a “vibration rhythm” through this wire.
- V: Power pin. In this project, connect it to the controller board’s 5V.
- G: Ground pin. Connect it to the controller board’s GND to complete the circuit.

You can think of an active buzzer as a “music box that plays by itself”: as soon as you power it, it sounds on its own. A passive buzzer is more like a small drum; it does not vibrate by itself and needs to be struck repeatedly from the outside to make a sound. The Arduino controller board is the “drummer,” using a rapid rhythm to drive the buzzer’s vibration, and that is how we hear the sound.

![Pinout diagram](../media/KS6011_pinout.png)

The figure above shows the pin locations on the passive buzzer module. When wiring, check the S, V, and G markings on the actual component; do not rely only on the wire colors.

### Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Square-wave drive (center frequency 2 kHz) |
| Output tone | Changes with the drive frequency; melodies can be played |
## How it works

A passive buzzer contains a metal diaphragm (metal film), a Permanent magnet (round magnet), and a coil (wire coil) wound around the magnet.

“Passive” means there is no oscillator circuit inside, so an alternating signal must be provided externally.

The signal frequency determines the pitch: a higher frequency sounds higher, and a lower frequency sounds lower.

The controller board can play notes by using the tone() function to output square waves at different frequencies.

It has one more pin requirement than an active buzzer: the signal pin must be connected to a digital output pin, and the program must continually toggle the logic level to generate a square wave. **`tone()` does not require a hardware PWM pin**; any digital output pin on the Uno can be used (this example uses pin 8). Only `analogWrite()` requires a hardware PWM pin with `~` (D3 / D5 / D6 / D9 / D10 / D11); it controls the duty cycle, not the tone frequency.

![Schematic](../media/KS6011.gif)

An alternating square wave must be output by the program for it to make a sound; simply applying a HIGH logic level will not make it sound. This example uses `tone()` to generate a square wave at the specified frequency; `analogWrite()` is hardware PWM duty-cycle control, and the two have different uses.

With the same appearance, removing the internal oscillator circuit means the controller board has to feed the sound itself. This project makes the passive buzzer play 8 ascending notes in sequence, about 0.4 seconds each, then pauses before repeating the sequence.

This line saves the signal pin number in the `buzzerPin` variable.

This is an array containing 8 frequency values in order.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S on the passive buzzer module | Pin 8 | Signal pin; the program sends square waves through it |
| V on the passive buzzer module | 5V | Supplies power to the module; must be connected to 5V |
| G on the passive buzzer module | GND | Ground, completing the circuit |

![Wiring diagram](../media/p06_wiring.png)

## Example sketch

This program makes the passive buzzer play 8 notes in sequence, from low to high. Each note sounds for about 0.4 seconds. After all the notes have played, it remains silent for about 1 second, then repeats the sequence. Meanwhile, it prints the index and frequency of each note to the serial port. The complete code is below; you can copy it directly into the program and upload the sketch:

```cpp
/*
 * File name: Passive Buzzer
 * Function: Passive buzzer plays a melody
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int buzzerPin = 8; // Passive buzzer signal pin connected to pin 8

int melody[] = {262, 294, 330, 349, 392, 440, 494, 523}; // Do Re Mi Fa Sol La Si Do
int noteDuration = 400; // Each note lasts 400 ms

void setup() {
  Serial.begin(115200);        // Open serial port at 115200 bps
  pinMode(buzzerPin, OUTPUT);  // Set the signal pin as output
  Serial.println("Passive Buzzer Ready");
}

void loop() {
  for (int i = 0; i < 8; i++) {
    Serial.print("Note ");
    Serial.print(i + 1);
    Serial.print(": ");
    Serial.print(melody[i]);
    Serial.println(" Hz");
    tone(buzzerPin, melody[i], noteDuration); // Play a sound at the corresponding frequency
    delay(noteDuration + 80); // Wait for the note to finish, then a short gap
  }

  noTone(buzzerPin); // Turn off the sound
  Serial.println("Pause 1s");
  delay(1000); // Pause 1 second before repeating
}
```

After uploading the sketch, the controller board will start running. If you hear a series of “beeps” rising in pitch, the wiring and program are both working properly.

## Code explanation

This program implements the core function of the passive buzzer module. Let’s look at it in sections:

**1. Code analysis**

```cpp
const int buzzerPin = 8;
```

*   This line saves the signal pin number in the `buzzerPin` variable. If you want to change the signal wire to pin 9 later, you only need to change this line; there is no need to search throughout the program for “8.” `const` means this value does not change while the program is running. Pin 8 is not a hardware PWM pin, but `tone()` can toggle it as an ordinary digital output pin to produce a square wave, so there is no need to change pins for this lesson.

**2. Code explanation**

```cpp
int melody[] = {262, 294, 330, 349, 392, 440, 494, 523};
```

*   This is an array containing 8 frequency values in order. You can think of it as a “score”: the first note is 262Hz, the second is 294Hz, and so on. Array indices start at 0, so `melody[0]` is the first note and `melody[7]` is the last note.

**3. Code explanation**

```cpp
int noteDuration = 400;
```

*   This variable controls how long each note sounds, in milliseconds. 400 milliseconds is 0.4 seconds. If you make it smaller, for example, change it to 200, the music will play faster; change it to 800 and the music will play slower.

**4. Code explanation**

```cpp
void setup() {
  Serial.begin(115200);
  pinMode(buzzerPin, OUTPUT);
  Serial.println("Passive Buzzer Ready");
}
```

*   `setup()` runs only once after power is applied or the board is reset. `Serial.begin(115200)` opens the serial port and sets the baud rate to 115200; `Serial.println("Passive Buzzer Ready")` prints a startup message. Seeing this line in the Serial Monitor indicates that the serial connection is working. `pinMode(buzzerPin, OUTPUT)` tells the controller board to use pin 8 for signal output. If this line is omitted, the buzzer may not be driven strongly enough, and the sound may be very quiet or absent.

**5. Code explanation**

```cpp
for (int i = 0; i < 8; i++) {
  Serial.print("Note ");
  Serial.print(i + 1);
  Serial.print(": ");
  Serial.print(melody[i]);
  Serial.println(" Hz");
  tone(buzzerPin, melody[i], noteDuration);
  delay(noteDuration + 80);
}
```

*   `for` uses a loop to play the 8 notes in the array in sequence; at the beginning of the loop, 4 `Serial.print`/`println` combinations print information about the current note, such as `Note 1: 262 Hz`, so you can check the frequency of each note in the serial output. `tone(pin, frequency, duration)` outputs a square wave at the specified frequency on the specified pin to control the **pitch**; it does not use a hardware PWM channel. `analogWrite()` controls the **duty cycle** on a hardware PWM pin; the two have different purposes. `delay(noteDuration + 80)` waits until the note has finished playing, then waits another 80 milliseconds, leaving a short gap between notes so they sound clearer.

**6. Code explanation**

```cpp
noTone(buzzerPin);
Serial.println("Pause 1s");
delay(1000);
```

*   `noTone()` is used to explicitly turn off the sound to avoid a residual signal. `Serial.println("Pause 1s")` prints an ending message in the serial output. Finally, `delay(1000)` pauses the program for 1 second, so you will hear “play a phrase, pause for a moment, then play it again”; if you change 1000 to 3000, the interval will become 3 seconds. You can also change the text of the serial message accordingly.

## Expected results

After the sketch uploads successfully, you should hear the passive buzzer play 8 notes in sequence: starting with a low Do, each note higher than the previous one, and ending with a high Do. Each note lasts about 0.4 seconds, with a very short pause between notes. After all 8 notes have played, the module will be silent for about 1 second, then automatically play them again from the beginning.

The sound changes in pitch instead of remaining on the same “buzz”; the sequence is regular, with a pause after each phrase; bringing your hand close to the buzzer lets you feel a slight vibration. If the sound is very quiet, first move your ear closer, then check that the jumper wires are firmly connected.

Also open the Serial Monitor (baud rate 115200). You will first see `Passive Buzzer Ready`, followed by `Note 1: 262 Hz` through `Note 8: 523 Hz`, then `Pause 1s`, repeating with the loop.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p06_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: No sound at all, and the module does not respond**
Cause: The signal wire is not connected to pin 8.
Solution: With the power off, check S→8, V→5V, and G→GND.

**Problem: You hear only a “click,” or the sound is very quiet and muffled**
Cause: The passive buzzer requires a continuous square-wave signal.
Solution: Check whether the S wire is loose and replace the wire.

**Problem: The sound keeps playing and won't stop**
Cause: The program may be stuck in a loop.
Solution: Press the reset button.

Safety tip: Disconnect the power before wiring to prevent short circuits; connect V to 5V, G to GND, and S to the signal pin according to the markings.
