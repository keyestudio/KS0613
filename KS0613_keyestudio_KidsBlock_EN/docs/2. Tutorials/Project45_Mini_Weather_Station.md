# Project 45: Weather Presenter

## Overview

In this project, we’ll make our own “weather presenter”: connect a small board that senses temperature and humidity, a small screen, and a color-changing light to the ESP32 PLUS controller board, then run the program. The screen will display the current temperature and humidity in real time. Breathe warm air onto the sensor, and the numbers will go up; when the room is too hot and stuffy, the light will also turn red to remind you.

## Required Components

Don’t rush to plug in the Type-C USB cable. Connect all the jumper wires and check them against the table one by one. Only power on the controller board after confirming that everything is correct. When connecting or disconnecting jumper wires while powered, the wire ends can easily touch adjacent pins and damage the controller board.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Male-to-female jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Male-to-female jumper wires ×11 | Type-C USB cable ×1 |
| ![Temperature and humidity sensor module](../media/KS6033.jpg) | ![OLED display module](../media/MD0807.jpg) | ![RGB module](../media/KS6074.jpg) |
| Temperature and humidity sensor module ×1 | OLED display module ×1 | RGB module ×1 |

**Component notes**: The controller board is the ESP32 PLUS controller board; this project mainly uses the temperature and humidity sensor module, OLED display module, and RGB module. According to the wiring diagram, connect the temperature and humidity sensor V to 5V in the POWER area, and OLED VCC to 5V; the RGB module has no V/VCC power pin and only connects to GND and the R/G/B channels, which are driven directly by GPIO. No external power supply is needed. Before leaving the temperature and humidity sensor and OLED powered at 5V, first verify according to the wiring instructions that the signal voltage does not exceed 3.3V.

The three modules use the following numbers of wires: 3 for the temperature and humidity sensor, 4 for the OLED, and 4 for the RGB module, for a total of 11 wires.

The table below lists the key technical specifications of the three modules used in this project. Refer to it when wiring and writing the program.

| Parameter | Temperature and humidity sensor  | OLED display module  | RGB module  |
| --- | --- | --- | --- |
| Operating voltage | 3.3V ~ 5V; for this lesson, V connects to 5V in the POWER area | 3.3V ~ 5V; for this lesson, VCC connects to 5V (verify the I2C pull-up voltage first) | No separate power pin; driven directly by 3.3V GPIO (not powered by 5V) |
| Measurement / display range | Temperature 0 ~ 50℃, humidity 20 ~ 90%RH | 128×64 pixel monochrome dot matrix | Three independent brightness channels, which can be mixed to produce various colors |
| Accuracy | Temperature ±2℃, humidity ±5%RH | —— | —— |
| Interface type | Single-wire digital interface (1 signal wire) | I2C bus, default address 0x3C | Three-channel PWM-level input |
| Pin definitions | S = signal, V = power, G = ground | GND, VCC, SCL, SDA | Labels R, G, B, GND (some batches mark the ground pin “-”) |
| Sampling interval | At least 1 second between readings | Refresh rate controlled by the program | Can be refreshed at any time |

Note: Use the temperature and humidity sensor module pins according to the labels on the actual module: S / V / G; use the OLED module according to its labels: GND / VCC / SCL / SDA; and use the RGB module according to its labels: R / G / B / GND. Do not rearrange them.

## How It Works

The temperature and humidity sensor does the “measuring,” the OLED does the “displaying,” and the RGB light gives an indication of “how comfortable it feels.”

How the temperature and humidity sensor measures: The DHT11 contains two sensing elements—the component on the right is a capacitive humidity-sensitive element. When it absorbs moisture, the dielectric constant between its electrodes changes, causing its capacitance to change, which can be used to calculate humidity. The resistance of the NTC thermistor in the middle changes with temperature, allowing it to measure temperature.

The chip converts both values into digital signals and sends them to the ESP32 PLUS controller board over a single data wire using its own protocol.

![Temperature and humidity sensor operating principle](../media/KS6033.png)

![OLED light-emitting principle](../media/MD0807.gif)

How the RGB light indicates comfort: The three-color LED is controlled separately by three wires, R, G, and B. The program uses one independent LEDC channel for each of the three channels (R=GPIO17→channel 0, G=GPIO25→channel 1, B=GPIO26→channel 2). When on, that channel outputs 200; when off, it outputs 0: below 18℃, the blue light turns on (cold); from 18 to 28℃, the green light turns on (comfortable); above 28℃, the red light turns on (hot).

The DHT11 uses single-wire communication: the controller board pulls the line LOW for about 18 milliseconds to initiate a read. After the sensor responds, it sends 40 bits of data, including humidity, temperature, and a checksum. Discard and read again if the checksum does not match. The SSD1306 video memory is organized by pages; after writing the pixels, refresh the entire screen. Clear the screen before updating the text. The three RGB LEDC channels output fixed brightness levels according to the temperature range, changing color in sync with sampling. Plan the line spacing and font size for the 128×64 pixels to avoid exceeding the display boundaries; if a read fails, retain the previous frame and refresh only after a successful read.
## Wiring Instructions

With the power off, connect the wires according to the table: temperature and humidity sensor S to GPIO33, V to 5V in the POWER area; OLED SDA/SCL to GPIO21/22, VCC to the top 5V pin; RGB R/G/B to GPIO17/25/26, and connect GND to a common ground.

| Component Pin | Controller Board GPIO | Description |
| --- | --- | --- |
| Temperature and humidity sensor S | GPIO33 | Single-wire bus data pin; one wire both sends commands and receives data |
| Temperature and humidity sensor V | POWER area 5V | Connect to POWER area 5V (5V) as shown in the wiring diagram |
| Temperature and humidity sensor G | GND | Share a common ground; data cannot be read at all if not grounded |
| OLED VCC | Top 5V header pin | Connect to the top 5V header pin as shown in the wiring diagram |
| OLED GND | GND | Share a common ground |
| OLED SCL | GPIO22 | I2C clock line |
| OLED SDA | GPIO21 | I2C data line |
| RGB R | GPIO17 | Red channel; PWM adjusts brightness |
| RGB G | GPIO25 | Green channel |
| RGB B | GPIO26 | Blue channel |
| RGB GND | GND | Common ground for the three-color LED |

With 5V power, first measure the idle levels of the DHT11 data pin and OLED SDA/SCL to ensure they do not exceed 3.3V before connecting them to GPIO; otherwise, add a voltage divider or level shifter. RGB has no power pin.

![Wiring diagram](../media/p45_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the module silkscreen and the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p45_flowchart.png)

**Flow summary**: On start it initialises DHT11 (pin 33), the OLED (128x64 at 0x3C) and Serial and prints Weather Station Ready; each 1 s round of forever: sets PWM 17/25/26 brightness (red/green/blue) in three temperature bands (<18 blue, >28 red, else green), prints 'Temp: xx C | Humi: yy %' to Serial, clears the OLED, writes 'Weather:' at (0,0), 'Temp:' + value at (0,20), 'Humi:' + value at (0,40) and refreshes.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p45_program.png)

## Program explanation

![Program block sections](../media/p45_part01.png)

- Startup initialization: Initialize the DHT11 temperature and humidity sensor on GPIO33; initialize the 128×64 OLED (I2C address 0x78/0x3C); set the serial port to 115200 and print `Weather Station Ready`.

- **The RGB LED only needs the “PWM Output” block; do not add a “Set Pin Mode” block**. ESP32 uses `ledcAttachChannel` to bind the pin to an LEDC channel; if `pinMode(OUTPUT)` is called again, ESP32 Arduino 3.x will clear the LEDC bus that was just bound, and PWM will no longer be output, so the LED will not light at all. Therefore, in the graphical program, keep only DHT initialization, OLED initialization, and serial settings in setup.

![Program block sections](../media/p45_part02.png)

- First half of the temperature control in the main loop: When the DHT11 temperature is below 18℃, RGB outputs blue (17=0, 25=0, 26=200).

![Program block sections](../media/p45_part03.png)

- Second half of the temperature control in the main loop: Otherwise, check whether the temperature is above 28℃. If so, output red (17=200, 25=0, 26=0); otherwise, output green (17=0, 25=200, 26=0).

![Program block sections](../media/p45_part04.png)

- Serial output: Print `Temp:` without a line break, followed by the temperature, ` C | Humi:`, and the humidity; finally, print ` %` and start a new line.

![Program block sections](../media/p45_part05.png)

- OLED refresh: After clearing the screen, print `Weather:` at (0,0), print `Temp:` followed by the temperature at (0,20), and print `Humi:` followed by the humidity at (0,40), then refresh the screen; wait 1 second at the end.

- **The OLED cursor's Y coordinate is in pixels, not row numbers**. With font size 2, one line of text is about 16 pixels high, so the three lines should be placed at Y=0, 20, and 40, respectively; if you use 0, 1, and 2, all three lines will be squeezed into the first line, appearing as ghosting, blurry, and jumbled.

## Observed results

![Observed results](../media/p45_result.gif)

*Figure: Actual results while the program is running (animated image)*

After uploading successfully, you should see the following:

1. After power-on, the serial monitor prints `Weather Station Ready`, then the OLED clears the screen and displays the title `Weather:`.
2. After that, it refreshes every 1 second: the OLED displays `Weather:`, `Temp:temperature`, and `Humi:humidity` on three lines; the serial monitor simultaneously prints `Temp: temperature C | Humi: humidity %`.
3. When the room temperature is between 18 and 28℃, the RGB LED displays green (the G channel outputs 200); hold the sensor in your hand to warm it up, and it turns red above 28℃ (the R channel outputs 200); place it somewhere cool to lower the temperature, and it turns blue below 18℃ (the B channel outputs 200).
4. Breathe onto the sensor, and the humidity reading will rise noticeably.

The screen displays stable temperature and humidity readings, and the RGB LED changes to the corresponding color as the temperature changes.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p45_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting and safety tips


**Problem: No output in the serial monitor, or the readings are always 0**
Cause: The baud rate is incorrect, the wrong serial port is selected, or the module's S pin is not connected to the GPIO specified in the program.
Solution: Set the baud rate to 115200 and select the correct serial port; power off, then check the module wiring and common ground.

Safety tip: Always disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
