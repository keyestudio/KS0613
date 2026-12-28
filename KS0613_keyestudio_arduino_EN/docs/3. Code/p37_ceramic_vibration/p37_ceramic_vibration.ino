/*
 * File name: Ceramic Vibration Sensor
 * Function: Ceramic vibration sensor counts vibrations
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int vibrationPin = 2; // Vibration module signal pin
const int ledPin = 13; // Onboard LED

int lastState = HIGH; // Previous level
int count = 0; // Total number of vibrations
unsigned long lastTrigger = 0; // Time of the last trigger

void setup() {
 pinMode(vibrationPin, INPUT);
 pinMode(ledPin, OUTPUT);
 Serial.begin(115200);
 Serial.println("Vibration sensor ready!");
}

void loop() {
 int state = digitalRead(vibrationPin);

 // Level goes from HIGH to LOW, meaning one vibration is detected
 if (state == LOW && lastState == HIGH) {
 if (millis() - lastTrigger > 150) { // Debounce: no re-count within 150 ms
 count++;
 digitalWrite(ledPin, HIGH);
 lastTrigger = millis();
 Serial.print("Vibration detected! count = ");
 Serial.println(count);
 }
 }

 // Turn the LED off automatically 200 ms after trigger
 if (millis() - lastTrigger > 200) {
 digitalWrite(ledPin, LOW);
 }

 lastState = state;
 delay(5);
}
