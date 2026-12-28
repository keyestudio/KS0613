/*
 * File name: Hall Sensor
 * Function: Hall sensor detects a magnetic field
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int hallPin = 3; // Hall module S pin connected to this digital pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(hallPin, INPUT); // The S pin reads the state
 pinMode(ledPin, OUTPUT); // The onboard LED is used as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Hall sensor ready");
}

void loop() {
 int hallState = digitalRead(hallPin); // Read the current level

 if (hallState == LOW) { // Most modules output LOW when a magnetic field is present
 digitalWrite(ledPin, HIGH); // Turn the onboard LED on
 Serial.println("Magnet detected");
 } else {
 digitalWrite(ledPin, LOW); // No magnetic field: LED off
 Serial.println("No magnet");
 }

 delay(200); // Check every 200 ms to avoid flooding the monitor
}
