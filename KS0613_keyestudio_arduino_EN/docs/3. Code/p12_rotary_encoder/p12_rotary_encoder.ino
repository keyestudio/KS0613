/*
 * File name: Rotary Encoder
 * Function: Encoder counts up and down, button resets to zero
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 12 - Rotary encoder module
const int pinCLK = 2; // CLK: phase A
const int pinDT = 3; // DT: phase B
const int pinSW = 4; // SW: button

int lastCLK; // Previous CLK state
int lastSW = HIGH; // Previous button state
long count = 0; // Counter

void setup() {
 Serial.begin(115200);
 pinMode(pinCLK, INPUT_PULLUP);
 pinMode(pinDT, INPUT_PULLUP);
 pinMode(pinSW, INPUT_PULLUP);

 lastCLK = digitalRead(pinCLK);
 Serial.println("Rotary Encoder Ready");
 Serial.print("Count = ");
 Serial.println(count);
}

void loop() {
 // Detect the moment CLK goes from HIGH to LOW, meaning one step has passed
 int clk = digitalRead(pinCLK);
 if (clk == LOW && lastCLK == HIGH) {
 if (digitalRead(pinDT) == HIGH) {
 count++; // Clockwise
 } else {
 count--; // Counterclockwise
 }
 Serial.print("Count = ");
 Serial.println(count);
 }
 lastCLK = clk;

 // Button: debounce, then reset to zero
 int sw = digitalRead(pinSW);
 if (sw == LOW && lastSW == HIGH) {
 delay(20);
 if (digitalRead(pinSW) == LOW) {
 count = 0;
 Serial.println("Reset -> Count = 0");
 }
 }
 lastSW = sw;
}
