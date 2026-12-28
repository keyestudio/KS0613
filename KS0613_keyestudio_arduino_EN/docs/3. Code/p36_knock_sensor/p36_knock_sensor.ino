/*
 * File name: Knock Sensor
 * Function: Knock sensor counts knocks by external interrupt
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#include <util/atomic.h>

const int interruptA = 0; // Interrupt 0 is at digital pin 2
const int LED = 13; // Onboard LED
const unsigned long LED_ON_MS = 2000; // LED stays on for 2 s after each knock
const unsigned long DEBOUNCE_MS = 150; // Ignore bounce within 150 ms

volatile int knockCount = 0; // Changed inside the ISR, so mark it volatile
volatile unsigned long lastKnock = 0; // Time of the last accepted knock

void StateChanged() { // Runs when pin 2 goes from HIGH to LOW
 unsigned long now = millis();
 if (now - lastKnock >= DEBOUNCE_MS) { // One knock counts only once
  lastKnock = now;
  knockCount++;
 }
}

void setup() {
 pinMode(2, INPUT); // S pin outputs a digital level (idle HIGH, knock LOW)
 pinMode(LED, OUTPUT); // Set LED to output
 digitalWrite(LED, LOW);
 Serial.begin(115200); // Open serial at 115200 baud
 Serial.println("Knock Sensor Ready");
 attachInterrupt(interruptA, StateChanged, FALLING); // Trigger on falling edge
}

void loop() {
 static int shownCount = 0; // Last count already shown
 static unsigned long ledStart = 0; // Time when the LED was lit
 static bool ledOn = false; // Whether the LED is still in its 2 s window

 int count;
 ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
  count = knockCount;
 }

 if (count != shownCount) { // A new knock was captured
  shownCount = count;
  ledStart = millis();
  ledOn = true;
  digitalWrite(LED, HIGH); // LED is on
  Serial.print("Knock! No. ");
  Serial.print(count);
  Serial.println(" knocks");
 }

 if (ledOn && (millis() - ledStart >= LED_ON_MS)) {
  digitalWrite(LED, LOW); // LED gets dim after 2 s
  ledOn = false;
 }
}
