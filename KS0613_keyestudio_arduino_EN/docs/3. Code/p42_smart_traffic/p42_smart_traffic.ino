/*
 * File name: Smart Traffic Light
 * Function: Smart traffic light with a countdown display
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>

#define LED_RED 11
#define LED_YELLOW 12
#define LED_GREEN 13
#define BUTTON 4

TM1650 display;

const int duration[3] = {5, 5, 2}; // Seconds for red, green and yellow
int state = 0; // Current light: 0 red, 1 green, 2 yellow
int remaining = 5; // Remaining seconds
unsigned long lastTick = 0;

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

void showState() {
 // Turn all LEDs off first, then light the current one
 digitalWrite(LED_RED, LOW);
 digitalWrite(LED_YELLOW, LOW);
 digitalWrite(LED_GREEN, LOW);
 if (state == 0) {
 digitalWrite(LED_RED, HIGH);
 Serial.println("RED");
 } else if (state == 1) {
 digitalWrite(LED_GREEN, HIGH);
 Serial.println("GREEN");
 } else {
 digitalWrite(LED_YELLOW, HIGH);
 Serial.println("YELLOW");
 }
 showNum(remaining);
}

void nextState() {
 state = (state + 1) % 3; // Cycle between 0, 1, 2
 remaining = duration[state];
 showState();
}

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(LED_RED, OUTPUT);
 pinMode(LED_YELLOW, OUTPUT);
 pinMode(LED_GREEN, OUTPUT);
 pinMode(BUTTON, INPUT_PULLUP);

 Wire.begin();
 display.init();
 display.setBrightness(7);

 remaining = duration[0];
 showState();
}

void loop() {
 // Count down once per second
 if (millis() - lastTick >= 1000) {
 lastTick += 1000;
 remaining--;
 if (remaining <= 0) {
 nextState();
 } else {
 showNum(remaining);
 Serial.println(remaining);
 }
 }

 // Manual switch by button
 if (digitalRead(BUTTON) == LOW) {
 nextState();
 delay(300); // Simple debounce to avoid one press jumping multiple steps
 }
}
