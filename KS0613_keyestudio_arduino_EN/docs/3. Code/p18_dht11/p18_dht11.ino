/*
 * File name: DHT11 Sensor
 * Function: DHT11 shows temperature and humidity on serial
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 18 - Temperature and humidity sensor: show temperature and humidity on serial
const int dhtPin = 2; // Module S pin connected to board pin 2

bool readSensor(byte &humi, byte &temp) {
 byte data[5] = {0, 0, 0, 0, 0};
 unsigned long t;

 // 1. Pull the signal line LOW for 20 ms as the start signal
 pinMode(dhtPin, OUTPUT);
 digitalWrite(dhtPin, LOW);
 delay(20);
 pinMode(dhtPin, INPUT_PULLUP);

 // 2. Wait for the handshake response from the module
 t = micros();
 while (digitalRead(dhtPin) == HIGH) {
 if (micros() - t > 300) return false;
 }
 t = micros();
 while (digitalRead(dhtPin) == LOW) {
 if (micros() - t > 300) return false;
 }
 t = micros();
 while (digitalRead(dhtPin) == HIGH) {
 if (micros() - t > 300) return false;
 }

 // 3. Receive 40 bits one by one; the HIGH pulse width distinguishes 0 and 1
 for (int i = 0; i < 40; i++) {
 t = micros();
 while (digitalRead(dhtPin) == LOW) {
 if (micros() - t > 300) return false;
 }
 unsigned long highStart = micros();
 while (digitalRead(dhtPin) == HIGH) {
 if (micros() - highStart > 300) return false;
 }
 data[i / 8] <<= 1;
 if (micros() - highStart > 40) data[i / 8] |= 1;
 }

 // 4. Checksum: the low byte of the sum of the first four bytes should equal the fifth byte
 if ((byte)(data[0] + data[1] + data[2] + data[3]) != data[4]) return false;

 humi = data[0]; // data[1] is humidity decimal, usually 0
 temp = data[2]; // data[3] is temperature decimal, usually 0
 return true;
}

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 byte humi, temp;
 if (readSensor(humi, temp)) {
 Serial.print("Temp: ");
 Serial.print(temp);
 Serial.print(" C  Humidity: ");
 Serial.print(humi);
 Serial.println(" %RH");
 } else {
 Serial.println("Read failed, check wiring");
 }
 delay(2000); // At least 1 second between measurements
}
