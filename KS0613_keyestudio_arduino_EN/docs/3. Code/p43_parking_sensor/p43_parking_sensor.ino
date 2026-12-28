/*
 * File name: Parking Sensor
 * Function: Parking sensor with display and vibration
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>

#define TRIG_PIN 10
#define ECHO_PIN 9
#define MOTOR_PIN 6

TM1650 display;

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

long readDistance() {
 // Trigger one distance measurement
 digitalWrite(TRIG_PIN, LOW);
 delayMicroseconds(2);
 digitalWrite(TRIG_PIN, HIGH);
 delayMicroseconds(10);
 digitalWrite(TRIG_PIN, LOW);

 // Read the echo duration and convert it to centimeters
 long duration = pulseIn(ECHO_PIN, HIGH, 30000);
 long cm = duration * 0.034 / 2;
 return cm;
}

void setup() {
 Serial.begin(115200);
 pinMode(TRIG_PIN, OUTPUT);
 pinMode(ECHO_PIN, INPUT);
 pinMode(MOTOR_PIN, OUTPUT);

 Wire.begin();
 display.init();
 display.setBrightness(7);
}

void loop() {
 long cm = readDistance();
 Serial.println(cm);
 showNum(cm);

 if (cm > 0 && cm < 30) {
 // Closer means stronger vibration: weak at 30 cm, strongest at 0 cm
 int strength = map(cm, 30, 0, 60, 255);
 analogWrite(MOTOR_PIN, strength);
 } else {
 analogWrite(MOTOR_PIN, 0);
 }
 delay(300);
}
