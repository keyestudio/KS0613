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
