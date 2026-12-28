# Project 38: Clap-Controlled Music Box

## Overview

The electret microphone converts sound-wave intensity into voltage. If the reading exceeds 50, it is judged to be a “clap”; tone() outputs a square wave at the note frequency. Each time you clap, it switches to the next melody (an ascending four-note tune, “Twinkle, Twinkle, Little Star,” and “Ode to Joy” in a loop) and switches to a different lighting effect; 6812 is a single-bus light strip, with a control chip built into each LED, so one wire can make each LED display a different color.

## Required components

All the components required for this project are listed in the table below. They are all included in the learning kit, so no additional components are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×9 | USB Type-B cable ×1 |
| ![Sound sensor](../media/KS6027.jpg) | ![Passive buzzer](../media/KS6011.jpg) | ![6812 RGB module](../media/KS6009.jpg) |
| Sound sensor ×1 | Passive buzzer ×1 | 6812 RGB module ×1 |

**Component description**: The controller board is a controller board (Arduino Uno); this project mainly uses a sound sensor, a passive buzzer, and a 6812 RGB module. Power the board using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

> Quick reminder: The 6812 LED strip uses a single signal wire, unlike the three wires on a regular RGB module, so don’t mix them up. This project uses a “single-wire bus” 6812.

## How it works

This project connects three modules in a “hear—sing—light up” chain. Let's look at how each one works.

How the sound sensor “hears”: The module has a tiny electret microphone. Sound waves push its diaphragm to vibrate, and the circuit converts the vibration intensity into voltage.

The louder the sound, the higher the analog voltage output at pin S, and the higher the reading `analogRead()` gets.

![Sound sensor operating principle](../media/KS6027.gif)

How the passive buzzer “sings”: Unlike the active buzzer in Project 05, it does not produce sound on its own; the controller board must continuously send it a square wave that switches between HIGH and LOW.

![Passive buzzer operating principle](../media/KS6011.gif)

`analogRead(A0)` returns a value from 0 to 1023. The reading is low when it is quiet and rises sharply for an instant when you clap. `clapThreshold` is the decision threshold: a reading above it counts as “hearing a clap.”

A clap is short and loud, and the microphone converts it into a voltage spike. When it exceeds the threshold, the program enters the playback branch. A passive buzzer has no built-in oscillator, so the controller board must send a square wave at the corresponding frequency to produce a pitch; changing the frequency lets it play melodies. The 6812 LEDs receive colors over a single bus and latch them all together after a frame is sent. Working together in the same loop, the three components create the effect of lighting up and sounding when you clap. Different notes correspond to different square-wave frequencies, and short pauses between notes make them easier to hear.
## Wiring instructions

Disconnect the power, then wire the components according to the table below.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | A0 | Analog signal; the louder the sound, the higher the reading |
| V | 5V | Module power supply |
| G | GND | Ground; must be connected |

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | Digital pin 8 | Square-wave signal; controls the tone |
| V | 5V | Module power supply |
| G | GND | Ground |

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | Digital pin 6 | Single-wire data line |
| V | 5V | Module power supply |
| G | GND | Ground |

![Wiring diagram](../media/p38_wiring.png)

Wiring note: V on the 6812 must be connected to 5V.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p38_flowchart.png)

**Flow summary**: After power-on setup the main loop reads the sound sensor every 30 ms; only when 'reading > 50' AND 'more than 500 ms since the last clap' both hold does it record the time, play a melody with synced LED effects, and advance the melody index; otherwise it goes straight to the next round.

## Example sketch

This sketch continuously reads the sound sensor. Once the reading exceeds the threshold (indicating that a clap has been heard), it plays a melody and makes the 6812 light strip display a lighting effect. Three built-in melodies play in rotation—the first clap plays an ascending four-note tune, the second plays “Twinkle, Twinkle, Little Star,” and the third plays “Ode to Joy”; then the sequence repeats. Each melody is paired with a lighting effect: a blue running light, flowing rainbow colors, or red breathing. They are linked using the same index, so the music and lighting effect change together. After playback, the lights turn off and the sound stops, and the program waits for the next clap.

Before writing the code, install the library: search for `Adafruit NeoPixel` in the Arduino IDE Library Manager and install it. This library handles the complex single-wire timing of the 6812 light strip for us—you just tell it “which color the Nth light should be,” and it sends the signal.

```cpp
/*
 * File name: Clap Music Box
 * Function: Clap triggers buzzer and RGB LED effects
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Adafruit_NeoPixel.h>

#define SOUND_PIN A0 // Sound sensor signal pin
#define BUZZER_PIN 8 // Passive buzzer signal pin
#define LED_PIN 6 // 6812 LED strip signal pin
#define NUMPIXELS 8 // Number of LEDs on the strip

Adafruit_NeoPixel pixels(NUMPIXELS, LED_PIN, NEO_GRB + NEO_KHZ800);

const int clapThreshold = 50; // Clap detection threshold, adjust for the environment
const int noteDuration = 150; // Each note lasts 150 ms

// Three melodies, played in turn on each clap
const int tuneUp[] = {523, 659, 784, 1047}; // Do-Mi-Sol-Do (C5 E5 G5 C6)
const int tuneStar[] = {523, 523, 784, 784, 880, 880, 784}; // Twinkle Twinkle: Do Do Sol Sol La La Sol
const int tuneOde[] = {659, 659, 698, 784, 784, 698, 659, 587}; // Ode to Joy: Mi Mi Fa Sol Sol Fa Mi Re
const int* melodies[] = {tuneUp, tuneStar, tuneOde};
const int melodyLengths[] = {4, 7, 8};
const int MELODY_COUNT = 3;
int melodyIndex = 0; // Which melody to play on the next clap

// Three LED effects, matched to the melodies by the same index
// Effect 0: blue chasing light; 1: rainbow flow; 2: red breathing
const uint32_t effectColors[][8] = {
 { // 0 - chasing blue: one LED on at a time
 pixels.Color(0, 0, 255), pixels.Color(0, 0, 255), pixels.Color(0, 0, 255), pixels.Color(0, 0, 255),
 pixels.Color(0, 0, 255), pixels.Color(0, 0, 255), pixels.Color(0, 0, 255), pixels.Color(0, 0, 255)
 },
 { // 1 - rainbow: each LED a different color, flowing each note
 pixels.Color(255, 0, 0), pixels.Color(255, 128, 0), pixels.Color(255, 255, 0), pixels.Color(0, 255, 0),
 pixels.Color(0, 255, 255), pixels.Color(0, 0, 255), pixels.Color(128, 0, 255), pixels.Color(255, 0, 255)
 },
 { // 2 - breathing red: all LEDs share a brightness that rises each note
 pixels.Color(16, 0, 0), pixels.Color(32, 0, 0), pixels.Color(64, 0, 0), pixels.Color(96, 0, 0),
 pixels.Color(128, 0, 0), pixels.Color(160, 0, 0), pixels.Color(192, 0, 0), pixels.Color(255, 0, 0)
 }
};

unsigned long lastClap = 0; // Record the time of the last clap
const int cooldown = 500; // Cooldown time to avoid one clap being counted multiple times

// Show one frame of the current effect; step is the current note number
void showEffect(int effect, int step) {
 for (int j = 0; j < NUMPIXELS; j++) {
 if (effect == 0) {
 // Chasing: only one LED on, its position moves with the note
 pixels.setPixelColor(j, (j == step % NUMPIXELS) ? effectColors[0][j] : pixels.Color(0, 0, 0));
 } else if (effect == 1) {
 // Rainbow: all LEDs on, colors flow one position per note
 pixels.setPixelColor(j, effectColors[1][(j + step) % NUMPIXELS]);
 } else {
 // Breathing: all LEDs share the brightness that rises with the note
 pixels.setPixelColor(j, effectColors[2][step % NUMPIXELS]);
 }
 }
 pixels.show();
}

void playMelody(const int *melody, int length, int effect) {
 for (int i = 0; i < length; i++) {
 tone(BUZZER_PIN, melody[i], noteDuration); // Make the buzzer play the current note
 showEffect(effect, i); // Update LEDs to match the current melody
 delay(noteDuration + 50);
 }
 noTone(BUZZER_PIN); // Stop the sound
 pixels.clear(); // Turn off all LEDs
 pixels.show();
}

void setup() {
 Serial.begin(115200);
 pinMode(SOUND_PIN, INPUT);
 pixels.begin();
 pixels.clear();
 pixels.show();
}

void loop() {
 int level = analogRead(SOUND_PIN);
 Serial.println(level); // Print the sound reading on serial for threshold tuning

 if (level > clapThreshold && millis() - lastClap > cooldown) {
 lastClap = millis();
 // Melody and LED effect share the same index, so they change together
 playMelody(melodies[melodyIndex], melodyLengths[melodyIndex], melodyIndex);
 melodyIndex = (melodyIndex + 1) % MELODY_COUNT; // Next clap plays the next melody
 }
 delay(30);
}
```

## Code explanation

This sketch implements the core functions of the clap music box. Let’s look at it in sections:

**1. Including the library and defining pins**

```cpp
#include <Adafruit_NeoPixel.h>
#define SOUND_PIN A0
#define BUZZER_PIN 8
#define LED_PIN 6
```

*   `Adafruit_NeoPixel.h` is the driver library for the 6812 light strip. The three pin numbers are defined as names using `#define`, so if you change the wiring later, you only need to change these lines instead of searching for numbers throughout the program.

```cpp
Adafruit_NeoPixel pixels(NUMPIXELS, LED_PIN, NEO_GRB + NEO_KHZ800);
```

*   This line “registers” a light strip: 8 LEDs, with the data line connected to pin 6, a GRB color order, and a communication rate of 800K. The color order of 6812 LEDs is green-red-blue (GRB), unlike ordinary RGB. Using the wrong order will swap red and blue.

**2. Detecting a clap**

```cpp
const int clapThreshold = 50;
if (level > clapThreshold && millis() - lastClap > cooldown) {
```

*   `analogRead(A0)` returns a value from 0 to 1023. The reading is low when it is quiet and spikes momentarily when there is a clap. `clapThreshold` is the detection threshold: a reading above it counts as “a clap has been heard.” Adjust this value according to your environment—open the Serial Monitor, check the reading when it is quiet and how high it spikes when you clap, and set the threshold between the two for the best results.

*   `millis() - lastClap > cooldown` is the “cooldown period”: the sound of a single clap lasts for a short time. Without this check, the program would trigger repeatedly within a few dozen milliseconds. A 500-millisecond cooldown ensures that one clap triggers only once.

**3. Playing melodies and the three lighting effects**

```cpp
const int tuneUp[] = {523, 659, 784, 1047};
const int tuneStar[] = {523, 523, 784, 784, 880, 880, 784};
const int tuneOde[] = {659, 659, 698, 784, 784, 698, 659, 587};
const int* melodies[] = {tuneUp, tuneStar, tuneOde};
```

*   The three arrays each store the note frequencies for one melody (523Hz is C5, 659Hz is E5, and so on). `melodies[]` uses pointers to arrange the three melodies into a playlist, and `melodyLengths[]` records how many notes each melody has (4, 7, and 8). Because the arrays have different lengths, the playback function must also be passed `length`; playback stops when it reaches the end of that melody. The third parameter, `effect`, specifies the lighting effect number to pair with it.

```cpp
tone(BUZZER_PIN, melody[i], noteDuration);
```

*   `tone()` is a built-in Arduino function that makes a passive buzzer emit a square wave at a specified frequency. Playing the frequencies in the array in order creates a melody. Note that `tone()` can drive only a **passive** buzzer—a active buzzer has a built-in oscillator and sounds continuously when powered, so its pitch cannot be changed.

```cpp
playMelody(melodies[melodyIndex], melodyLengths[melodyIndex], melodyIndex);
melodyIndex = (melodyIndex + 1) % MELODY_COUNT;
```

*   The function definition is `playMelody(const int *melody, int length, int effect)`, with three parameters: `melody` is the starting address of the current melody’s note-frequency array, `length` is the number of notes in that melody (4, 7, 8), and `effect` is the lighting effect number (0, 1, 2). Inside the function, it is passed to `showEffect(effect, i)` to determine the lighting effect corresponding to each note. Therefore, when calling the function, you must pass the third argument `melodyIndex` so that it corresponds one-to-one with the melody number.
*   Each time a clap is detected, the current melody is played according to `melodyIndex`, and the lighting effect with the same number is displayed; then the index is incremented by 1. `% MELODY_COUNT` makes the index return to 0 after it reaches 3, so the three melodies (and three lighting effects) cycle through and then start again from the beginning. To change a song or lighting effect, or add a song, simply edit the arrays above and change `MELODY_COUNT` to the actual number of melodies. After uploading the sketch or pressing Reset, playback starts again from the first song.

```cpp
const uint32_t effectColors[][8] = {
 { /* 0 - blue chasing: one LED at a time */ ... },
 { /* 1 - rainbow flow: different color per LED, shifts one step per beat */ ... },
 { /* 2 - red breathing: all LEDs same brightness, brighter each beat */ ... }
};
```

*   The colors for the three lighting effects are stored in advance in `effectColors[][8]`, paired with `melodies[]` using the same index. Effect 0 is a blue running light: when the i-th note sounds, only the i-th LED lights up (`i % 8` ensures the position cycles), while the other LEDs turn off. Effect 1 is flowing rainbow: the 8 LEDs each display a different color, and the whole pattern shifts by one position with each note, like a moving rainbow. Effect 2 is red breathing: all 8 LEDs have the same brightness, which gradually increases from dim to bright with each note.

## Expected results

![Experimental result](../media/p38_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. When it is quiet, the LED strip is completely off and the buzzer is silent. Open the Serial Monitor (baud rate 115200) and you will see a continuous stream of readings. The values are low when it is quiet (mostly 0 in the screenshot, with an occasional 6 or 18).
2. Clap once toward the sound sensor. The Serial Monitor reading will instantly jump above 50 (the threshold is 50; in the screenshot, it jumps to 53 at the end, triggering the response).
3. At the same time, the buzzer plays a melody: the first clap plays “Do-Mi-Sol-Do” (four ascending notes), the second plays “Twinkle, Twinkle, Little Star” (Do-Do-Sol-Sol-La-La-Sol), and the third plays “Ode to Joy” (Mi-Mi-Fa-Sol-Sol-Fa-Mi-Re); then the sequence repeats. The lighting effects cycle in sync: the first is a blue running light, with one blue LED following the notes; the second is flowing rainbow, with all eight LEDs of different colors moving together; the third is red breathing, with the whole LED strip gradually brightening with each note.
4. When the melody ends, the lights turn off and the sound stops. Clap again to switch to the next melody and lighting effect, and the cycle continues.

Clap once → a melody plays + the LED strip lights up in motion. This coordinated response should occur reliably. If clapping produces no response, first check the readings in the Serial Monitor. If the readings do not change, there is a sensor or wiring problem; if the readings change but nothing happens, the threshold is set too high.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p38_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor reading does not change when clapping and stays at a fixed, low value**
Cause: The sound sensor’s S pin is not connected to A0.
Solution: Disconnect the power and check S→A0, V→5V, and G→GND.

Safety tip: Disconnect the power before wiring; do not reverse V and G; do not leave the LED strip on continuously at full brightness for a long time.
