/*
 * File name: Rotary Potentiometer
 * Function: Potentiometer reading controls the onboard LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int potPin = A0; // Potentiometer signal connected to A0
const int ledPin = 13; // Onboard LED connected to pin 13

void setup() {
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Potentiometer Ready!");
}

void loop() {
 int value = analogRead(potPin); // Read a value from 0 to 1023
 int percent = map(value, 0, 1023, 0, 100); // Convert to a percentage from 0 to 100

 Serial.print("ADC = ");
 Serial.print(value);
 Serial.print(" Percent = ");
 Serial.print(percent);
 Serial.println("%");

 digitalWrite(ledPin, value > 512);

 delay(200); // Update every 200 ms
}
