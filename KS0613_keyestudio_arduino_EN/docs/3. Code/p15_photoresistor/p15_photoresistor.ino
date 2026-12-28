/*
 * File name: Photoresistor
 * Function: Photoresistor turns the LED on when reading is below 600
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int lightPin = A0; // Photoresistor module S pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 600; // Light threshold: LED on below 600, off above 600, adjustable

int lightValue = 0; // Store each reading

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(ledPin, OUTPUT); // Set pin 13 as output
 Serial.println("Light sensor ready!");
}

void loop() {
 lightValue = analogRead(lightPin); // Read a value from 0 to 1023

 Serial.print("Light value: ");
 Serial.println(lightValue);

 digitalWrite(ledPin, lightValue < threshold);

 delay(200); // Read every 0.2 s for a more stable display
}
