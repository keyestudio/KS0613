/*
 * File name: Joystick Magic Wand
 * Function: Joystick controls a WS2812 LED strip
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Adafruit_NeoPixel.h>

#define JOY_X A0
#define JOY_Y A1
#define LED_PIN 6
#define BUZZER_PIN 8
#define NUMPIXELS 8

Adafruit_NeoPixel pixels(NUMPIXELS, LED_PIN, NEO_GRB + NEO_KHZ800);

const int center = 512; // Joystick center value
const int deadZone = 150; // Dead zone: deviation smaller than this is treated as no movement
int lastDir = 0; // Last printed direction: 0 center, 1 right, 2 left, 3 down, 4 up

void flowLights(int direction, uint32_t color) {
 for (int k = 0; k < NUMPIXELS; k++) {
 pixels.clear();
 if (direction > 0) {
 pixels.setPixelColor(k, color); // Forward flow
 } else {
 pixels.setPixelColor(NUMPIXELS - 1 - k, color); // Reverse flow
 }
 pixels.show();
 delay(80);
 }
}

void setup() {
 Serial.begin(115200);
 pixels.begin();
 pixels.clear();
 pixels.show();
}

void loop() {
 int x = analogRead(JOY_X);
 int y = analogRead(JOY_Y);

 int dir = 0; // 0 center, 1 right, 2 left, 3 down, 4 up
 if (x > center + deadZone) dir = 1;
 else if (x < center - deadZone) dir = 2;
 else if (y > center + deadZone) dir = 3;
 else if (y < center - deadZone) dir = 4;

 if (dir != lastDir) { // Print only when the direction changes
 lastDir = dir;
 if (dir == 1) Serial.println("Right");
 else if (dir == 2) Serial.println("Left");
 else if (dir == 3) Serial.println("Down");
 else if (dir == 4) Serial.println("Up");
 else Serial.println("Center");
 }

 if (x > center + deadZone) {
 // Right
 flowLights(1, pixels.Color(255, 0, 0));
 tone(BUZZER_PIN, 523, 200);
 } else if (x < center - deadZone) {
 // Left
 flowLights(-1, pixels.Color(0, 255, 0));
 tone(BUZZER_PIN, 659, 200);
 } else if (y > center + deadZone) {
 // Down
 flowLights(1, pixels.Color(0, 0, 255));
 tone(BUZZER_PIN, 784, 200);
 } else if (y < center - deadZone) {
 // Up
 flowLights(-1, pixels.Color(255, 255, 0));
 tone(BUZZER_PIN, 1047, 200);
 } else {
 // Center: standby
 pixels.clear();
 pixels.show();
 noTone(BUZZER_PIN);
 }
 delay(50);
}
