/*
 * File name: Vibration Motor
 * Function: Vibration motor runs in pulses
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int vibrationPin = 9; // Vibration motor module S pin connected to pin 9

void setup() {
 pinMode(vibrationPin, OUTPUT); // Set pin 9 as output
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 digitalWrite(vibrationPin, HIGH); // Output HIGH, the motor starts vibrating
 Serial.println("Vibration ON");
 delay(500); // Vibrate for 500 ms

 digitalWrite(vibrationPin, LOW); // Output LOW, the motor stops
 Serial.println("Vibration OFF");
 delay(1000); // Stop for 1000 ms
}
