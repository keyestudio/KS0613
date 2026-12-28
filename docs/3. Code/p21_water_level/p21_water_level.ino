/*
 * File name: Water Level Sensor
 * Function: Water level sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int waterPin = A0; // Water level sensor signal pin
const int ledPin = 13; // Onboard LED
const int dryThreshold = 300; // Dry threshold, adjust according to measurement

void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
 Serial.println("Water Level Sensor Ready");
}

void loop() {
 int level = analogRead(waterPin); // Read the water level voltage, 0-1023

 Serial.print("Water level: ");
 Serial.println(level);

 if (level < dryThreshold) {
 digitalWrite(ledPin, HIGH);
 Serial.println("Low water! Please add water.");
 } else {
 digitalWrite(ledPin, LOW);
 }

 delay(500);
}
