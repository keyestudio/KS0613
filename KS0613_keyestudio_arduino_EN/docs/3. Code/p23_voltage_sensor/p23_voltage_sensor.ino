/*
 * File name: Voltage Sensor
 * Function: Voltage sensor reading
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int voltagePin = A0;
const int ledPin = 13;
const float dividerRatio = 5.0;
const float adcMax = 1023.0;
const float referenceVoltage = 5.0;

void setup() {
 Serial.begin(115200);
 pinMode(ledPin, OUTPUT);
}

void loop() {
 int raw = analogRead(voltagePin);

 float moduleVoltage = raw * referenceVoltage / adcMax;
 float measuredVoltage = moduleVoltage * dividerRatio;

 Serial.print("ADC = ");
 Serial.print(raw);
 Serial.print(" Module = ");
 Serial.print(moduleVoltage, 2);
 Serial.print(" V Measured = ");
 Serial.print(measuredVoltage, 2);
 Serial.println(" V");

 digitalWrite(ledPin, measuredVoltage < 4.5);

 delay(500);
}
