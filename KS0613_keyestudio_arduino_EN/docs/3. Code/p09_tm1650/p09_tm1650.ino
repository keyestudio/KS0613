/*
 * File name: TM1650 4-Digit Display
 * Function: 4-digit display counts from 0000 to 9999
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Wiring: module CLK to A5, DIO to A4; V to 5V, G to GND
// Note: this library uses hardware I2C; CLK is A5, DIO is A4; do not use ordinary digital pins

#include <Wire.h>
#include <TM1650.h>

TM1650 display;  // 4-digit display

void setup() {
  Serial.begin(115200);         // Open serial at 115200 baud
  Wire.begin();                 // Start hardware I2C: A5=CLK, A4=DIO
  display.init();               // Clear the screen and turn the display on
  display.setBrightness(7);     // Brightness 0-7, 7 is the brightest
}

void loop() {
  for (int n = 0; n <= 9999; n++) {
    char buf[5];
    sprintf(buf, "%04d", n);    // Pad to 4 digits: 0000 to 9999
    display.displayString(buf);
    Serial.println(buf);        // Print the same count on serial
    delay(1000);
  }
}
