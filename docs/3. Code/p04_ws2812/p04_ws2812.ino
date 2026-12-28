/*
 * File name: WS2812 RGB LED
 * Function: Four WS2812 RGB LEDs show color effects
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Adafruit_NeoPixel.h>

#define PIN       6
#define NUMPIXELS 4              // 4 LEDs on the module

Adafruit_NeoPixel pixels(NUMPIXELS, PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  Serial.begin(115200); // Open serial at 115200 baud
  pixels.begin();
  pixels.setBrightness(80);    // Four LEDs together draw high current, dim them first
  pixels.show();
}

void loop() {
  // 1. Each of the four LEDs shows one color: red, green, blue, white
  Serial.println("4 colors: R G B W");
  pixels.setPixelColor(0, pixels.Color(255, 0, 0));
  pixels.setPixelColor(1, pixels.Color(0, 255, 0));
  pixels.setPixelColor(2, pixels.Color(0, 0, 255));
  pixels.setPixelColor(3, pixels.Color(255, 255, 255));
  pixels.show();
  delay(2000);

  // 2. All four LEDs turn red, green, and blue together
  Serial.println("All RED");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(255, 0, 0));
  }
  pixels.show();
  delay(1000);

  Serial.println("All GREEN");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(0, 255, 0));
  }
  pixels.show();
  delay(1000);

  Serial.println("All BLUE");
  for (int i = 0; i < NUMPIXELS; i++) {
    pixels.setPixelColor(i, pixels.Color(0, 0, 255));
  }
  pixels.show();
  delay(1000);

  // 3. Chasing: only one LED on at a time, two loops
  Serial.println("Chasing");
  for (int k = 0; k < 8; k++) {
    pixels.clear();
    pixels.setPixelColor(k % NUMPIXELS, pixels.Color(0, 180, 255));
    pixels.show();
    delay(150);
  }
}
