/*
 * File name: RGB LED
 * Function: RGB LED mixes colors by PWM
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int redPin = 11;
const int greenPin = 10;
const int bluePin = 9;

// Three brightness values from 0 to 255
void setColor(int r, int g, int b) {
  analogWrite(redPin, r);
  analogWrite(greenPin, g);
  analogWrite(bluePin, b);
}

void setup() {
  Serial.begin(115200); // Open serial at 115200 baud
  pinMode(redPin, OUTPUT);
  pinMode(greenPin, OUTPUT);
  pinMode(bluePin, OUTPUT);
}

void loop() {
  setColor(255, 0, 0);      // Red
  Serial.println("Red");
  delay(1000);
  setColor(0, 255, 0);      // Green
  Serial.println("Green");
  delay(1000);
  setColor(0, 0, 255);      // Blue
  Serial.println("Blue");
  delay(1000);
  setColor(255, 255, 0);    // Yellow: red + green
  Serial.println("Yellow");
  delay(1000);
  setColor(255, 0, 255);    // Purple: red + blue
  Serial.println("Purple");
  delay(1000);
  setColor(0, 255, 255);    // Cyan: green + blue
  Serial.println("Cyan");
  delay(1000);
  setColor(255, 255, 255);  // White: all three colors on
  Serial.println("White");
  delay(1000);
}
