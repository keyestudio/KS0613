/*
 * File name: Obstacle Avoidance Sensor
 * Function: Obstacle avoidance sensor
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = 2; // Obstacle sensor S pin connected to this digital pin
const int ledPin = 13; // Onboard LED

void setup() {
 pinMode(sensorPin, INPUT); // Pin 2 receives the module signal
 pinMode(ledPin, OUTPUT); // Pin 13 is used to light the onboard LED
 Serial.begin(115200); // Open serial to view readings on the computer
}

void loop() {
 int sensorState = digitalRead(sensorPin); // Read the current level

 Serial.print("S = ");
 Serial.println(sensorState); // Print the 0 or 1 reading

 if (sensorState == LOW) { // LOW means an obstacle is detected
 digitalWrite(ledPin, HIGH);
 Serial.println("Obstacle detected");
 } else { // HIGH means the path is clear
 digitalWrite(ledPin, LOW);
 }

 delay(200); // Pause 0.2 s before checking again
}
