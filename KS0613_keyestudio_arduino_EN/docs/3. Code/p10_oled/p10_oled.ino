/*
 * File name: OLED Display
 * Function: OLED display shows a counter
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_ADDR 0x3C

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

int counter = 0; // The number to display on the screen

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 Wire.begin(); // Start I2C communication

 // Initialize the screen; if it fails, stop here
 if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
 Serial.println("OLED init failed");
 while (true) {
 delay(1000);
 }
 }

 display.clearDisplay();
 display.setTextColor(SSD1306_WHITE);
 display.setTextSize(1);
 display.setCursor(0, 0);
 display.println("Hello Keyes!");
 display.display();
 Serial.println("OLED Ready");
 delay(1000);
}

void loop() {
 display.clearDisplay(); // Clear the previous frame first

 display.setTextSize(1);
 display.setTextColor(SSD1306_WHITE);
 display.setCursor(0, 0);
 display.println("Hello Keyes!");

 display.setTextSize(2);
 display.setCursor(0, 20);
 display.println("Count:");

 display.setTextSize(3);
 display.setCursor(0, 42);
 display.println(counter);

 display.display(); // Push the drawn content to the screen

 Serial.print("Count: ");
 Serial.println(counter);

 counter = (counter + 1) % 1000;
 delay(500);
}
