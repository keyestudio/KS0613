/*
 * File name: Active Buzzer
 * Function: Active buzzer beeps three times
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int buzzerPin = 8; // Buzzer S pin connected to pin 8

void setup() {
  Serial.begin(115200);         // Open serial port at 115200 bps
  pinMode(buzzerPin, OUTPUT);   // Set pin 8 as output
  digitalWrite(buzzerPin, LOW); // Keep quiet at power-on
  Serial.println("Active Buzzer Ready");
}

void loop() {
  for (int i = 0; i < 3; i++) { // Repeat three times
    Serial.print("Beep ");
    Serial.println(i + 1);
    digitalWrite(buzzerPin, HIGH); // Sound on
    delay(300);
    digitalWrite(buzzerPin, LOW); // Sound off
    delay(300);
  }
  Serial.println("Pause 2s");
  delay(2000); // Pause two seconds after three beeps
}
