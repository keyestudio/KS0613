/*
 * File name: Reed Switch
 * Function: Reed switch detects a magnet
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int reedPin = 2; // Reed switch module S pin connected to pin 2
const int ledPin = 13; // Onboard LED

int lastState = -1; // Previous state; -1 means not read yet

void setup() {
 pinMode(reedPin, INPUT); // Set pin 2 as input to read the module signal
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Reed switch ready. Bring a magnet close!");
}

void loop() {
 int state = digitalRead(reedPin); // Read the current level: HIGH or LOW

 if (state != lastState) { // Only handle state changes
 lastState = state;

 if (state == LOW) {
 digitalWrite(ledPin, HIGH);
 Serial.println("Magnet detected -> LED ON");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("No magnet -> LED OFF");
 }
 }
}
