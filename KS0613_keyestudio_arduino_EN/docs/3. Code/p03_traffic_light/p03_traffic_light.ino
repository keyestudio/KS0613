/*
 * File name: Traffic Light
 * Function: Red, yellow and green LEDs work as a traffic light
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int redPin = 11;
const int yellowPin = 12;
const int greenPin = 13;

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(redPin, OUTPUT);
 pinMode(yellowPin, OUTPUT);
 pinMode(greenPin, OUTPUT);
}

void loop() {
 digitalWrite(redPin, HIGH);
 Serial.println("Red ON");
 delay(2000);
 digitalWrite(redPin, LOW);

 digitalWrite(yellowPin, HIGH);
 Serial.println("Yellow ON");
 delay(1000);
 digitalWrite(yellowPin, LOW);

 digitalWrite(greenPin, HIGH);
 Serial.println("Green ON");
 delay(2000);
 digitalWrite(greenPin, LOW);
}
