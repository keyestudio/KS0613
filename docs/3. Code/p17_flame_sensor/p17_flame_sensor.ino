/*
 * File name: Flame Sensor
 * Function: Flame sensor turns the LED on when flame is detected
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int flamePin = A0; // Flame sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 400; // Threshold for detecting flame

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(flamePin, INPUT); // A0 as input to read the voltage
 pinMode(ledPin, OUTPUT); // Pin 13 as output to drive the LED
}

void loop() {
 int flameValue = analogRead(flamePin); // Read a value from 0 to 1023

 Serial.print("Flame: ");
 Serial.println(flameValue); // Print to the serial monitor

 digitalWrite(ledPin, flameValue < threshold);

 delay(100); // Measure every 0.1 s to avoid flooding the serial monitor
}
