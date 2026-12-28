/*
 * File name: LM35 Temperature Sensor
 * Function: LM35 measures temperature
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int sensorPin = A0; // LM35 S pin connected to A0
const int sampleCount = 10; // Read 10 times per round and average, for a stable value

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("LM35 temperature sensor ready");
}

void loop() {
 long sum = 0;

 // Sample 10 times in a row and add up the readings
 for (int i = 0; i < sampleCount; i++) {
 sum += analogRead(sensorPin);
 delay(10);
 }

 float averageValue = sum / (float)sampleCount; // Averaged raw reading (0-1023)
 float voltage = averageValue * 5.0 / 1024.0; // Convert to voltage (V)
 float celsius = voltage * 100.0; // 10 mV/C, so 100 C per volt

 Serial.print("ADC: ");
 Serial.print(averageValue, 0);
 Serial.print(" Voltage: ");
 Serial.print(voltage, 3);
 Serial.print(" V Temperature: ");
 Serial.print(celsius, 1);
 Serial.println(" C");

 delay(1000); // Refresh once per second
}
