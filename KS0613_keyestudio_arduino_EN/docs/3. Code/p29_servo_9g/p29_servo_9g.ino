/*
 * File name: 9G Servo
 * Function: 9G servo sweeps from 0 to 180 degrees
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Servo.h>

Servo myServo; // Create a servo object named myServo
const int servoPin = 9; // Servo signal line connected to pin 9
int angle = 0; // Record the current angle

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 myServo.attach(servoPin); // Tell the library: the servo is on pin 9
}

void loop() {
 // Sweep slowly from 0 to 180 degrees
 for (angle = 0; angle <= 180; angle += 1) {
 myServo.write(angle);
 if (angle % 30 == 0) {
 Serial.println(angle); // Print every 30 degrees
 }
 delay(15); // Pause 15 ms per degree for a smooth motion
 }

 // Sweep slowly back from 180 to 0 degrees
 for (angle = 180; angle >= 0; angle -= 1) {
 myServo.write(angle);
 if (angle % 30 == 0) {
 Serial.println(angle); // Print every 30 degrees
 }
 delay(15);
 }
}
