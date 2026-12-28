/*
 * File name: Relay
 * Function: Relay toggles every 2 seconds
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int relayPin = 3; // Relay signal pin connected to digital pin 3
const int relayOn = HIGH; // Level that activates the relay (if active-low, change to LOW)
const int relayOff = LOW; // Level that releases the relay (if active-low, change to HIGH)

void setup() {
 pinMode(relayPin, OUTPUT); // Set pin 3 as output
 digitalWrite(relayPin, relayOff); // Keep the relay off at power-on
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Relay ready");
}

void loop() {
 digitalWrite(relayPin, relayOn); // Activate
 Serial.println("Relay ON");
 delay(2000); // Keep for 2 seconds

 digitalWrite(relayPin, relayOff); // Release
 Serial.println("Relay OFF");
 delay(2000); // Keep for 2 seconds
}
