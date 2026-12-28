/*
 * File name: Rain Detector
 * Function: Steam sensor detects rain and triggers the buzzer
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#define STEAM_PIN A1
#define BUZZER_PIN 8

const int rainThreshold = 600; // Steam sensor threshold, adjust for the environment

void alarm() {
 digitalWrite(BUZZER_PIN, HIGH);
 delay(300);
 digitalWrite(BUZZER_PIN, LOW);
 delay(200);
}

void setup() {
 Serial.begin(115200);
 pinMode(STEAM_PIN, INPUT);
 pinMode(BUZZER_PIN, OUTPUT);
 digitalWrite(BUZZER_PIN, LOW);
}

void loop() {
 int steam = analogRead(STEAM_PIN);
 Serial.print("steam="); Serial.println(steam);

 // More water on the steam sensor gives a larger reading; above the threshold means rain
 if (steam > rainThreshold) {
 alarm();
 } else {
 digitalWrite(BUZZER_PIN, LOW);
 }
 delay(50);
}
