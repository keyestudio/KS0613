/*
 * File name: 130 Motor
 * Function: 130 motor speed control by PWM
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int inPlusPin = 10;
const int inMinusPin = 9;

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(inPlusPin, OUTPUT);
 pinMode(inMinusPin, OUTPUT);
 digitalWrite(inMinusPin, LOW); // Forward direction
}

void loop() {
 analogWrite(inPlusPin, 100); // Low speed
 Serial.println("Low speed: 100");
 delay(2000);

 analogWrite(inPlusPin, 180); // Medium speed
 Serial.println("Medium speed: 180");
 delay(2000);

 analogWrite(inPlusPin, 255); // Full speed
 Serial.println("Full speed: 255");
 delay(2000);

 analogWrite(inPlusPin, 0); // Stop
 Serial.println("Stop");
 delay(2000);
}
