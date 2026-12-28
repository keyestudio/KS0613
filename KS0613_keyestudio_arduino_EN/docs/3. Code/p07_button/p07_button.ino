/*
 * File name: Button
 * Function: Hold the button to light the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 07 - Button module: hold the button to light the onboard LED, release to turn it off
const int buttonPin = 2; // Button module S pin connected to D2
const int ledPin = 13; // Onboard LED connected to D13

int lastState = HIGH; // Remember the previous button state

void setup() {
 pinMode(buttonPin, INPUT); // The module has a pull-up resistor, so normal input is fine
 pinMode(ledPin, OUTPUT); // Set the onboard LED as output
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 int buttonState = digitalRead(buttonPin); // Read the current button state

 digitalWrite(ledPin, buttonState == LOW); // LOW = pressed -> LED on

 if (buttonState != lastState) { // Print only on state change to avoid flooding
 if (buttonState == LOW) {
 Serial.println("Button pressed - LED ON");
 } else {
 Serial.println("Button released - LED OFF");
 }
 lastState = buttonState;
 }
}
