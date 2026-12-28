/*
 * File name: PIR Motion Sensor
 * Function: PIR motion sensor detects people
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int pirPin = 3; // PIR sensor signal pin connected to digital pin 3
const int ledPin = 13; // Onboard indicator LED

int lastState = LOW; // Previous detection result, used to detect the "just detected" moment

void setup() {
 pinMode(pirPin, INPUT);
 pinMode(ledPin, OUTPUT);

 Serial.begin(115200);
 Serial.println("PIR warming up, please wait 30s...");
 delay(30000); // Warm up for 30 seconds to let the sensor stabilize
 Serial.println("Ready! Wave your hand in front of the sensor.");
}

void loop() {
 int state = digitalRead(pirPin);

 if (state == HIGH) {
 digitalWrite(ledPin, HIGH);
 if (lastState == LOW) {
 Serial.println("Motion detected!");
 }
 lastState = HIGH;
 } else {
 digitalWrite(ledPin, LOW);
 if (lastState == HIGH) {
 Serial.println("Motion ended.");
 }
 lastState = LOW;
 }

 delay(100); // Check every 0.1 s, no need to refresh too fast
}
