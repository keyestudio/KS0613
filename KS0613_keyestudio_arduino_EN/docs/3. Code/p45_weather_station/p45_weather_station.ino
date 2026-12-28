/*
 * File name: Weather Station
 * Function: Weather station shows data on OLED and RGB LED
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_ADDR 0x3C
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

// DHT11 data pin (module S connected to digital pin 2)
const int dhtPin = 2;

// Read temperature and humidity from DHT11 by single-wire protocol.
// Same driver as Project 18 so no third-party DHT library is needed.
bool readSensor(byte &humi, byte &temp) {
  byte data[5] = {0, 0, 0, 0, 0};
  unsigned long t;

  // 1. Start signal: pull the line LOW for 20 ms
  pinMode(dhtPin, OUTPUT);
  digitalWrite(dhtPin, LOW);
  delay(20);
  pinMode(dhtPin, INPUT_PULLUP);

  // 2. Wait for the sensor response (with timeout to avoid hanging)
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

  // 3. Receive 40 bits; the HIGH pulse width tells 0 from 1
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

  // 4. Checksum: low byte of the first four bytes equals the fifth byte
  if ((byte)(data[0] + data[1] + data[2] + data[3]) != data[4]) return false;

  humi = data[0];
  temp = data[2];
  return true;
}

// RGB module: three digital pins (R/G/B), HIGH = on.
// Pin 7 is not a PWM pin, so use digitalWrite, same as Project 02/03.
const int redPin = 7;
const int greenPin = 6;
const int bluePin = 5;

void setColor(int r, int g, int b) {
  digitalWrite(redPin, r ? HIGH : LOW);
  digitalWrite(greenPin, g ? HIGH : LOW);
  digitalWrite(bluePin, b ? HIGH : LOW);
}

void setup() {
  Serial.begin(115200);

  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);

  // Initialize I2C before the OLED (same as Project 10)
  Wire.begin();
  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
    Serial.println("OLED init failed");
    for (;;);
  }
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("Weather Starting...");
  display.display();
  delay(1500);
}

void loop() {
  byte humi, temp;
  if (!readSensor(humi, temp)) {
    Serial.println("Sensor error, check wiring");
    delay(2000);
    return;
  }

  Serial.print("T:");
  Serial.print(temp);
  Serial.print(" C  H:");
  Serial.print(humi);
  Serial.println(" %");

  // Comfort color by temperature: <18 blue, 18-28 green, >28 red
  if (temp < 18) {
    setColor(0, 0, 1);       // Cold: blue
  } else if (temp > 28) {
    setColor(1, 0, 0);       // Hot: red
  } else {
    setColor(0, 1, 0);       // Comfortable: green
  }

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("Weather Station");
  display.drawLine(0, 10, 127, 10, SSD1306_WHITE);
  display.setTextSize(2);
  display.setCursor(0, 20);
  display.print("T:"); display.print(temp); display.print("C");
  display.setCursor(0, 44);
  display.print("H:"); display.print(humi); display.print("%");
  display.display();

  delay(2000);  // DHT11 needs at least 1 s between readings
}
