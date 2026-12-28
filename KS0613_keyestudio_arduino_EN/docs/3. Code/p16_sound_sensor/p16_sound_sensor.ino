/*
 * File name: Sound Sensor
 * Function: Sound sensor turns the LED on above a threshold
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int soundPin = A0; // Sound sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 60; // Sound threshold, adjust according to the serial reading

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 pinMode(soundPin, INPUT); // Set A0 as input
}

void loop() {
 int soundValue = analogRead(soundPin); // Read the current sound level

 Serial.print("Sound value: ");
 Serial.print(soundValue);

 if (soundValue > threshold) {
 digitalWrite(ledPin, HIGH); // Above threshold: turn the LED on
 Serial.println(" -> LED ON");
 } else {
 digitalWrite(ledPin, LOW); // Below threshold: turn the LED off
 Serial.println(" -> LED OFF");
 }

 delay(100); // Read every 0.1 s for easy observation
}
