/*
 * File name: Line Tracking Sensor
 * Function: Line tracking sensor
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // Line tracking sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 500; // Detection threshold, adjustable

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT);
 pinMode(sensorPin, INPUT);
}

void loop() {
 int sensorValue = analogRead(sensorPin); // Read a value from 0 to 1023

 Serial.print("sensor = ");
 Serial.println(sensorValue);

 digitalWrite(ledPin, sensorValue > threshold);

 delay(200); // Read every 200 ms
}
