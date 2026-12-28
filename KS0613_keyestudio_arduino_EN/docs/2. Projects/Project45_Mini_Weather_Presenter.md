# Project 45: Mini weather presenter

## Overview

This project goes through all four steps—collecting, displaying, judging, and giving feedback: the DHT11 measures temperature and humidity every 2 seconds, the OLED displays the readings, and the RGB light illuminates in different colors according to the temperature range—green for 18～28℃, blue below 18℃, and red above 28℃. Take a glance at the light’s color and the numbers on the screen to help decide what to wear today.

## Required components

All the components required for this project are included in the kit; no additional items are needed.

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×11 | USB Type-B cable ×1 |
| ![Temperature and humidity sensor](../media/KS6033.jpg) | ![OLED display module](../media/MD0807.jpg) | ![RGB module](../media/KS6074.jpg) |
| Temperature and humidity sensor ×1 | OLED display module ×1 | RGB module ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses a temperature and humidity sensor, an OLED display module, and an RGB module. Power it using the verified USB Type-B cable power supply setup; no additional external power supply is needed. (Male-to-female jumper wires)

> Quick reminder: The temperature and humidity module uses a digital interface (one data wire), the OLED uses I2C (two wires), and the RGB uses three color wires. All three interface types are different, making this a perfect opportunity to practice.

## How it works

The temperature and humidity sensor is responsible for “measuring,” the OLED for “displaying,” and the RGB light for “indicating whether it feels comfortable.”

How does the temperature and humidity sensor measure? The DHT11 contains two sensitive elements—the component on the right is a capacitive humidity-sensitive element. When it absorbs moisture, the dielectric constant between its electrodes changes, causing its capacitance to change, which can then be converted into humidity. The resistance of the NTC thermistor in the middle changes with temperature, and is used to measure temperature.

The chip converts the two measurements into digital signals and sends them to the controller board over a single data wire using its own protocol.

![Temperature and humidity sensor principle](../media/KS6033.png)

![OLED light-emitting principle](../media/MD0807.gif)

How does the RGB light indicate comfort? The three-color LED is controlled separately by three wires, R, G, and B, according to the program settings: below 18℃, the blue light turns on (cold); from 18～28℃, the green light turns on (comfortable); above 28℃, the red light turns on (hot).

This project goes through all four steps—collecting, displaying, judging, and giving feedback: the DHT11 measures temperature and humidity every 2 seconds, the OLED displays the readings, and the RGB light illuminates in different colors according to the temperature range—green for 18～28℃, blue below 18℃, and red above 28℃. Take a glance at the light’s color and the numbers on the screen to help decide what to wear today.

Use a string of `if / else if / else` to divide the temperature into three ranges, with one color corresponding to each range. You can adjust the two thresholds, 18℃ and 28℃, according to how the temperature feels to you—students in the south may already find 28℃ very hot, so lowering the threshold to 26 would be more suitable.
## Wiring instructions

Before wiring, unplug the USB Type-B cable from the controller board. **Wire with the power off**.

**Temperature and humidity sensor wiring** (pin labels S / V / G):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S | Digital pin 2 | Data wire |
| V | 5V | Module power supply |
| G | GND | Ground |

**OLED display module wiring** (pin labels GND / VCC / SCL / SDA):

| Component pin | Arduino Uno R3 pin |
| --- | --- |
| GND | GND |
| VCC | 5V |
| SCL | A5 (labeled SCL on the board) |
| SDA | A4 (labeled SDA on the board) |

**RGB module wiring** (pin labels B / G / R / GND, four-wire connection, with no separate V power pin):

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| R | Digital pin 7 | Controls red |
| G | Digital pin 6 | Controls green (not ground) |
| B | Digital pin 5 | Controls blue |
| GND | GND | Common ground; must share a ground with the controller board |

After checking each wire against the table above and confirming that everything is correct, connect USB power.

![Wiring diagram](../media/p45_wiring.png)

The image shows the actual wiring: the four RGB wires are black wire GND→GND, R→7, G→6, and B→5; check the module labels against the actual orientation (after rotation, the labels in the image read GND / R / G / B).

**Wiring notes:** The four RGB pins are B / G / R / GND. G is the green-channel signal, and GND is common ground; there is no separate V power pin. OLED SDA→A4 and SCL→A5; do not swap them.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p45_flowchart.png)

**Flow summary**: On start it initialises RGB and the OLED (halts if init fails); then every 2 s it loops: read the DHT11 first - a failed read prints an error, delays and skips the round; a successful read picks the LED color by temperature band and refreshes temperature and humidity on the OLED.

## Example sketch

This sketch does the following: reads the temperature and humidity every 2 seconds and displays them on the OLED; it also determines the comfort level based on the temperature—below 18℃, the blue light turns on (cold); from 18～28℃, the green light turns on (comfortable); above 28℃, the red light turns on (hot).

Before writing the code, install the libraries: search for and install `Adafruit SSD1306`, `Adafruit GFX Library` (and `Adafruit BusIO` if prompted) in Library Manager. `Wire` is included with the Arduino AVR core and does not need to be installed separately. Temperature and humidity are read directly using the single-wire code in the sketch, so you do not need to install a DHT library. For verified versions, authors, and the unified installation entry point, see 《3.2 Required Libraries》。

```cpp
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
```

## Code explanation

This sketch implements the core functions of the Mini weather presenter. Let's look at it in sections:

**1. Devices with three types of interfaces**

```cpp
Adafruit_SSD1306 display(...); // OLED: I2C
byte humi, temp;
readSensor(humi, temp);        // temperature/humidity: single-wire bus, read by the sketch using its own protocol
```

*   The OLED uses I2C (the Wire library), the temperature and humidity module communicates over a single data wire using its own protocol (the reading function is written directly, without an additional library), and the RGB module uses ordinary digital pins. Using all three interfaces in one project is an excellent comprehensive exercise. The OLED uses the `Adafruit_SSD1306` library, while the temperature and humidity module and RGB module are controlled directly by the program.

**2. Comfort level judgment**

```cpp
if (temp < 18) {
 setColor(0, 0, 1); // Blue: cold
} else if (temp > 28) {
 setColor(1, 0, 0); // Red: hot
} else {
 setColor(0, 1, 0); // Green: comfortable
}
```

*   Use a `if / else if / else` to divide the temperature into three ranges, each corresponding to one color. The two thresholds, 18℃ and 28℃, can be adjusted to suit how you feel—the 28℃ threshold may already feel very hot to students in southern regions, so lowering it to 26 would be more suitable.

**3. OLED display**

```cpp
display.clearDisplay();
...draw content...
display.display();
```

*   This is the standard routine for using an OLED: first clear the memory canvas, then draw the content, and finally `display.display()` push the canvas to the screen. If you forget the last step, the screen will remain on the old image. The DHT11 only provides integer temperature and humidity values, so the display shows integers.

## Expected results

![Experimental result](../media/p45_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the upload succeeds, you should see the following sequence:

1. The screen first displays "Weather Starting..." for about 1.5 seconds.
2. It then displays the `Weather Station` title and separator line, with `T:21C` and `H:66%` in large text on the two lines below, updating every 2 seconds; the Serial Monitor simultaneously prints lines such as `T:21 C  H:66 %`.
3. When the room temperature is between 18～28℃, the RGB module displays green. Hold the sensor in your hand to warm it up; above 28℃, it turns red. Put it in a cool place to lower the temperature; below 18℃, it turns blue. In the screenshot, the temperature gradually rises from 21℃ to 29℃; after passing 28℃, the light turns red, while the humidity rises from 66% to 95%.
4. Breathe onto the sensor; the humidity reading rises noticeably (in the screenshot, from 66% to 81% and then 95%).

The screen shows stable temperature and humidity readings, and the RGB module displays the corresponding color as the temperature changes.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p45_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: OLED screen is blank**
Cause: Power supply or SDA/SCL connections are incorrect.
Solution: Confirm VCC→5V, GND→GND, SDA→A4, SCL→A5.

**Problem: Temperature and humidity readings are always 0 or show Sensor error**
Cause: The temperature and humidity module's S pin is not connected to pin 2, or readings are taken too quickly.
Solution: Confirm S→2, V→5V, G→GND.

**Problem: RGB colors are always wrong**
Cause: The R/G/B wiring is mixed up.
Solution: Check R→7, G→6, B→5.

Safety tip: Disconnect the power before wiring; do not reverse the temperature and humidity module's V/G connections; do not swap the OLED's SDA/SCL connections.
