/*
 * File name: White LED
 * Function: LED blinks every 1 second
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int ledPin = 13;

void setup() {
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 digitalWrite(ledPin, HIGH);
 Serial.println("LED ON");
 delay(1000);
 digitalWrite(ledPin, LOW);
 Serial.println("LED OFF");
 delay(1000);
}
