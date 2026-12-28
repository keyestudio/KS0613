/*
 * File name: Tilt Sensor
 * Function: Tilt sensor detects tilting
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int tiltPin = 2; // Tilt sensor S pin connected to digital pin 2
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(tiltPin, INPUT); // Set pin 2 as input to read the signal
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Tilt sensor ready");
}

void loop() {
 int state = digitalRead(tiltPin); // Read the current state

 if (state == LOW) { // The module outputs LOW when tilted
 digitalWrite(ledPin, HIGH);
 Serial.println("TILT! Tilted");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("Level - flat");
 }

 delay(200); // Wait 0.2 s before reading again to avoid flooding
}
