/*
 * File name: Steam Sensor
 * Function: Steam sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int steamPin = A0; // Steam sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 500; // Trigger threshold, start with 500 and adjust later

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.println("Steam sensor is ready.");
}

void loop() {
 int rawValue = analogRead(steamPin); // Read the raw value from 0 to 1023
 float voltage = rawValue * 5.0 / 1023.0; // Convert to voltage

 Serial.print("raw = ");
 Serial.print(rawValue);
 Serial.print(" voltage = ");
 Serial.print(voltage, 2);
 Serial.print(" V -> ");

 if (rawValue > threshold) { // Above threshold means plenty of steam
 digitalWrite(ledPin, HIGH);
 Serial.println("STEAM DETECTED");
 } else {
 digitalWrite(ledPin, LOW);
 Serial.println("dry");
 }

 delay(500); // Read every half second for easy observation
}
