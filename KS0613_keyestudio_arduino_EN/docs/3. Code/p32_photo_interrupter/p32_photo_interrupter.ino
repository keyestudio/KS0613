/*
 * File name: Photo Interrupter
 * Function: Photo interrupter detects objects
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = 2; // Photo interrupter S pin connected to D2
const int ledPin = 13; // Onboard indicator LED

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(sensorPin, INPUT); // The S pin as input to read the level
 pinMode(ledPin, OUTPUT); // Pin 13 as output to drive the LED
}

void loop() {
 int state = digitalRead(sensorPin); // Read back the current level: HIGH or LOW

 if (state == HIGH) {
 Serial.println("Clear - HIGH");
 digitalWrite(ledPin, LOW); // Slot clear: LED off
 } else {
 Serial.println("Blocked - LOW");
 digitalWrite(ledPin, HIGH); // Object blocking: LED on
 }

 delay(200); // Read every 200 ms for easy observation
}
