/*
 * File name: Encoder Robotic Arm
 * Function: Encoder controls a servo robotic arm
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Display wiring: CLK to A5, DIO to A4

#include <Wire.h>
#include <TM1650.h>
#include <Servo.h>

#define ENC_A 2 // Encoder phase A (CLK), D2 = INT0 (hardware interrupt)
#define ENC_B 3 // Encoder phase B (DT), D3 = INT1

TM1650 display;
Servo armServo;

const int stepAngle = 30;           // Degrees per encoder step (30 deg: six steps cover 0-180)
const int MAX_POS = 180 / stepAngle; // Position is clamped here, not at display time

volatile int encoderPos = MAX_POS / 2; // Start in the middle (90 deg), modified in ISR
int lastPos = encoderPos;

const unsigned long STEP_DEBOUNCE_MS = 3; // Ignore contact bounce at the limits
volatile unsigned long lastStepMs = 0;
volatile unsigned long aHighSince = 0;    // Time when A last went HIGH
int lastEncState = -1;                    // Previous (A,B) state, Gray code

void showNum(int n) {
 char buf[5];
 sprintf(buf, "%04d", n);
 display.displayString(buf);
}

void encoderISR() {
 int a = digitalRead(ENC_A);
 int b = digitalRead(ENC_B);
 int state = (a << 1) | b;  // 00=0, 01=1, 11=3, 10=2
 if (state == lastEncState) return;

 // Valid quadrature steps only; reject glitches that jump two bits at once
 static const int nextState[4] = {1, 3, 0, 2};
 static const int prevState[4] = {2, 0, 3, 1};
 int old = lastEncState;
 lastEncState = state;
 if (old < 0) return;
 if (nextState[old] != state && prevState[old] != state) return;

 unsigned long now = millis();
 // A must stay HIGH for at least 3 ms; rejects bounce at the 0/180 limits
 if (((old & 2) == 0) && ((state & 2) != 0)) aHighSince = now;
 bool aFell = ((old & 2) != 0) && ((state & 2) == 0);
 if (!aFell) return;
 if (now - aHighSince < STEP_DEBOUNCE_MS) return;
 if (now - lastStepMs < STEP_DEBOUNCE_MS) return; // contact bounce -> ignore
 lastStepMs = now;

 int next = encoderPos + (b == LOW ? 1 : -1);
 next = constrain(next, 0, MAX_POS);  // 0/180: no accumulation, instant reverse
 encoderPos = next;
}

void setup() {
 Serial.begin(115200);
 pinMode(ENC_A, INPUT_PULLUP);
 pinMode(ENC_B, INPUT_PULLUP);
 lastEncState = (digitalRead(ENC_A) << 1) | digitalRead(ENC_B);
 attachInterrupt(digitalPinToInterrupt(ENC_A), encoderISR, CHANGE);
 attachInterrupt(digitalPinToInterrupt(ENC_B), encoderISR, CHANGE);

 Wire.begin();
 display.init();
 display.setBrightness(7);

 armServo.attach(9);
 armServo.write(90);
 showNum(90);
 Serial.println("Encoder Arm Ready");
}

void loop() {
 if (encoderPos != lastPos) {
 lastPos = encoderPos;
 int angle = constrain(encoderPos * stepAngle, 0, 180); // 0-180, safety clamp

 armServo.write(angle);
 showNum(angle);
 Serial.println(angle);
 }
 delay(10);
}
