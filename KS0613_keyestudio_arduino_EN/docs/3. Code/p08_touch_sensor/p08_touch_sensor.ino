/*
 * File name: Capacitive Touch Sensor
 * Function: Touch sensor controls the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int touchPin = 3; // Touch module S connected to pin 3
const int ledPin = 13; // Onboard LED

int lastState = LOW; // Remember the previous state

void setup() {
 pinMode(touchPin, INPUT); // Pin 3 is used to read the signal
 pinMode(ledPin, OUTPUT); // Pin 13 is used to light the LED
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 int state = digitalRead(touchPin); // Read the current touch module state

 digitalWrite(ledPin, state == HIGH); // Touched: LED on

 if (state != lastState) { // Print only on state change to avoid flooding
 if (state == HIGH) {
 Serial.println("Touched!");
 } else {
 Serial.println("Released");
 }
 lastState = state;
 }

 delay(20); // A short delay for more stable readings
}
