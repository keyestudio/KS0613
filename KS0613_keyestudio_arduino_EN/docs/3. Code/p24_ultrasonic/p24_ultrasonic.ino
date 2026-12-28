/*
 * File name: Ultrasonic Sensor
 * Function: Ultrasonic distance measurement
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int trigPin = 10; // Trigger pin
const int echoPin = 9; // Echo pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(trigPin, OUTPUT);
 pinMode(echoPin, INPUT);
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200);
}

// Measure distance once, return centimeters; return -1 if no echo
long readDistanceCm() {
 digitalWrite(trigPin, LOW);
 delayMicroseconds(2);
 digitalWrite(trigPin, HIGH);
 delayMicroseconds(10); // Give the module a 10 microsecond trigger pulse
 digitalWrite(trigPin, LOW);

 unsigned long duration = pulseIn(echoPin, HIGH, 30000UL);
 if (duration == 0) {
 return -1; // Timeout, no echo
 }
 return duration * 17 / 1000;
}

void loop() {
 long distance = readDistanceCm();

 if (distance < 0) {
 Serial.println("No echo detected");
 digitalWrite(ledPin, LOW);
 } else {
 Serial.print("Distance: ");
 Serial.print(distance);
 Serial.println(" cm");

 digitalWrite(ledPin, distance < 10); // Too close: light the LED as a warning
 }

 delay(200);
}
