/*
 * File name: IR Receiver
 * Function: IR receiver detects remote control signals
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int irPin = 2; // IR receiver S pin connected to digital pin 2
const int ledPin = 13; // Onboard LED

int lastState = HIGH; // Previous level
unsigned long changeCount = 0; // Number of level changes within 0.5 s
unsigned long lastReport = 0; // Time of the last report

void setup() {
 pinMode(irPin, INPUT); // Set the signal pin as input
 pinMode(ledPin, OUTPUT); // Set the onboard LED as output
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("IR Receiver Ready");
}

void loop() {
 int state = digitalRead(irPin); // Read the current level

 if (state != lastState) { // Level differs from last time, meaning one transition
 changeCount++;
 lastState = state;
 }

 if (millis() - lastReport >= 500) { // Count once every 0.5 s
 lastReport = millis();

 Serial.print("Level changes in 0.5s: ");
 Serial.println(changeCount);

 digitalWrite(ledPin, changeCount > 3); // More than 3 changes means an IR signal was received

 changeCount = 0; // Reset to zero for the next 0.5 s
 }
}
