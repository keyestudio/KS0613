/*
 * File name: Joystick
 * Function: Read joystick X/Y position and button state
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int xPin = A0; // X axis connected to A0
const int yPin = A1; // Y axis connected to A1
const int buttonPin = 2; // Button connected to pin 2
const int ledPin = 13; // Onboard LED

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(buttonPin, INPUT); // Normal input: LOW when released, HIGH when pressed
 pinMode(ledPin, OUTPUT);
 Serial.println("Joystick Ready!");
}

void loop() {
 int xValue = analogRead(xPin); // Read the horizontal position: 0-1023
 int yValue = analogRead(yPin); // Read the vertical position: 0-1023
 int buttonState = digitalRead(buttonPin);

 Serial.print("X: ");
 Serial.print(xValue);
 Serial.print(" Y: ");
 Serial.print(yValue);
 Serial.print("  Button: ");
 if (buttonState == HIGH) {
 Serial.println("PRESSED");
 digitalWrite(ledPin, HIGH);
 } else {
 Serial.println("RELEASED");
 digitalWrite(ledPin, LOW);
 }

 delay(200); // Print every 0.2 s to avoid flooding the monitor
}
