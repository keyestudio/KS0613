/*
 * File name: Soil Moisture Sensor
 * Function: Soil moisture sensor with a dry warning LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // Soil moisture module S pin connected to A0
const int ledPin = 13; // Onboard LED
const int dryThreshold = 400; // Dry threshold, adjust according to measurement

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output to light the LED
}

void loop() {
 int moisture = analogRead(sensorPin); // Read the moisture, range 0-1023

 Serial.print("Soil moisture: ");
 Serial.println(moisture);

 digitalWrite(ledPin, moisture < dryThreshold);

 delay(1000); // Wait 1 second before the next measurement
}
