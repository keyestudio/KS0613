/*
 * File name: Smart Fire-Fighting Fan
 * Function: Flame triggers the fan and a red warning
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

#define FLAME_PIN A0 // Flame sensor signal pin
#define MOTOR_IN_PLUS 9 // 130 motor IN+ pin (direction, held LOW)
#define MOTOR_IN_MINUS 10 // 130 motor IN- pin (PWM speed, HIGH = forward blow)
#define RGB_R 5 // RGB red pin
#define RGB_G 6 // RGB green pin
#define RGB_B 7 // RGB blue pin

const int flameThreshold = 500; // Flame detection threshold, adjust for the environment

void setColor(int r, int g, int b) {
 // The RGB module is common-cathode: HIGH turns the LED on
 digitalWrite(RGB_R, r ? HIGH : LOW);
 digitalWrite(RGB_G, g ? HIGH : LOW);
 digitalWrite(RGB_B, b ? HIGH : LOW);
}

void setup() {
 Serial.begin(115200);
 pinMode(FLAME_PIN, INPUT);
 pinMode(MOTOR_IN_PLUS, OUTPUT);
 pinMode(MOTOR_IN_MINUS, OUTPUT);
 digitalWrite(MOTOR_IN_PLUS, LOW); // direction: forward blow
 pinMode(RGB_R, OUTPUT);
 pinMode(RGB_G, OUTPUT);
 pinMode(RGB_B, OUTPUT);
 setColor(0, 1, 0); // Initial: green LED means safe
}

void loop() {
 int flame = analogRead(FLAME_PIN);
 Serial.println(flame);

 if (flame < flameThreshold) {
 // Flame detected: full-speed fan to put out the fire, red LED warning
 analogWrite(MOTOR_IN_MINUS, 255);
 setColor(1, 0, 0);
 delay(200);
 } else {
 // No flame: motor stops, green LED means safe
 analogWrite(MOTOR_IN_MINUS, 0);
 setColor(0, 1, 0);
 }
 delay(50);
}
