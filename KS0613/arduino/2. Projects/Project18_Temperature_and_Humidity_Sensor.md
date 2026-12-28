# Project 18: Temperature and Humidity Sensor

## Overview

Temperature and humidity are two separate measurements; with analog sensors, you have to read them twice and convert each one separately. The DHT11 handles both at once. In this project, the temperature and humidity are read and printed every 2 seconds, with a message displayed if a read fails.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Temperature and humidity sensor](../media/KS6033.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Temperature and humidity sensor ×1 |

**Component description**: The controller board is an Arduino Uno; this project mainly uses the temperature and humidity sensor. Power it using the verified USB Type-B cable power supply method; no additional external power supply is needed. (Male-to-female jumper wires)

## Getting to know the component

We have already become familiar with the controller board, jumper wires, and USB cable in the previous projects. The only truly new component in this project is the **temperature and humidity sensor module**.

![Pinout diagram](../media/KS6033_pinout.png)

The image above shows the module's pin definitions. - S (Signal): This is the module's “mouth.” It “speaks” the temperature and humidity data it measures to the controller board, one bit at a time, through this wire. - V (Voltage): Supplies power to the module. - G (Ground): The circuit's “return path.” Current enters through V and exits through G, forming a complete loop. If you connect V but not G, the module will not respond.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Temperature and humidity sensor (DHT11) |
| Operating voltage | DC 5 V |
| Control signal | Digital (single-wire bus) |
| Temperature measurement range | 0 – 50 ℃, accuracy ±2 ℃ |
| Humidity measurement range | 20 – 90 %RH, accuracy ±5 %RH |
| Sampling period | ≥ 1 s (the DHT11 can be read at most once per second) |

The DHT11 actually supports 3.3–5.5 V and can be driven directly by a 3.3 V board; single-wire bus timing is sensitive to delays, and the interval between two reads must be ≥1 s, otherwise a failure value is returned.

## How it works

The temperature and humidity module uses a DHT11: on the left is the humidity sensing component, and on the right is the NTC temperature sensor.

The humidity-sensing component has a moisture-absorbing substrate between its electrodes. Its resistance changes as it absorbs moisture, allowing humidity to be measured; the thermistor's resistance changes with temperature, allowing temperature to be measured.

A microcontroller inside the module converts the measured analog values into digital signals and sends them through a single data wire using the single-wire bus protocol.

The controller board reads 40 bits of data according to the timing sequence. The first 8 bits are the humidity integer; the subsequent data consists of the humidity decimal, temperature integer, temperature decimal, and checksum, in that order.

![Schematic](../media/KS6033.png)

Temperature and humidity are two separate measurements; with analog sensors, you have to read them twice and convert each one separately. The DHT11 handles both at once. In this project, the temperature and humidity are read and printed every 2 seconds, with a message displayed if a read fails.

The single-wire bus timing is initiated by the controller board: first pull the line LOW for at least 18 milliseconds, then HIGH. The DHT11 then responds with 80 microseconds of LOW logic level and 80 microseconds of HIGH logic level, after which it outputs 40 bits of data one bit at a time. Each bit starts with 50 microseconds of LOW logic level; a HIGH logic level lasting 26～28 microseconds represents 0, and one lasting 70 microseconds represents 1. The last 8 bits are the checksum, which is the sum of the first four bytes. A checksum mismatch indicates that this read was disrupted, so it should be discarded and retried. The interval between reads should not be less than 1 second; otherwise, the sensor's internal conversion may not finish in time.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| S pin of the temperature and humidity sensor (DHT11) | Controller board digital pin **2** | Data line; the 40-bit temperature and humidity data is sent to the controller board through this line |
| V pin of the temperature and humidity sensor (DHT11) | Controller board **5V** | Supplies power to the module; connecting it to 3.3V by mistake may prevent readings |
| G pin of the temperature and humidity sensor (DHT11) | Controller board **GND** | Ground wire; it must be connected, or the circuit will not be complete |

![Wiring diagram](../media/p18_wiring.png)

## Example sketch

This sketch does something simple: it reads the temperature and humidity sensor (DHT11) module every 2 seconds and prints the temperature and humidity through the serial port. If a reading fails (for example, if a wire is connected incorrectly or transmission is disrupted), it prints a message to make troubleshooting easier.

```cpp
/*
 * File name: DHT11 Sensor
 * Function: DHT11 shows temperature and humidity on serial
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

// Project 18 - Temperature and humidity sensor: show temperature and humidity on serial
const int dhtPin = 2; // Module S pin connected to board pin 2

bool readSensor(byte &humi, byte &temp) {
 byte data[5] = {0, 0, 0, 0, 0};
 unsigned long t;

 // 1. Pull the signal line LOW for 20 ms as the start signal
 pinMode(dhtPin, OUTPUT);
 digitalWrite(dhtPin, LOW);
 delay(20);
 pinMode(dhtPin, INPUT_PULLUP);

 // 2. Wait for the handshake response from the module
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

 // 3. Receive 40 bits one by one; the HIGH pulse width distinguishes 0 and 1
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

 // 4. Checksum: the low byte of the sum of the first four bytes should equal the fifth byte
 if ((byte)(data[0] + data[1] + data[2] + data[3]) != data[4]) return false;

 humi = data[0]; // data[1] is humidity decimal, usually 0
 temp = data[2]; // data[3] is temperature decimal, usually 0
 return true;
}

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
}

void loop() {
 byte humi, temp;
 if (readSensor(humi, temp)) {
 Serial.print("Temp: ");
 Serial.print(temp);
 Serial.print(" C  Humidity: ");
 Serial.print(humi);
 Serial.println(" %RH");
 } else {
 Serial.println("Read failed, check wiring");
 }
 delay(2000); // At least 1 second between measurements
}
```

## Code explanation

The sketch packages “read the DHT11 once” into a function, while the main loop only needs to call it and print the results.

**Pin constant**

```cpp
const int dhtPin = 2;
```

The pin number only needs to be written once; change it here when changing the wiring.

**Reading function `readSensor()`**

```cpp
bool readSensor(byte &humi, byte &temp)
```

The `&` in the parentheses is a reference: changes made to `humi` and `temp` inside the function are written directly back to the main function, so there is no need to pass data using a return value. The return value is `bool`, indicating whether this reading succeeded or failed.

**1. Start measurement**

```cpp
pinMode(dhtPin, OUTPUT);
digitalWrite(dhtPin, LOW);
delay(20);
pinMode(dhtPin, INPUT_PULLUP);
```

First, pull the line LOW and hold it for 20 milliseconds to tell the module, “The host is about to start measuring” (the module will not respond if this is shorter than 18 milliseconds); then switch back to input mode and enable the internal pull-up so the line stays at a HIGH logic level while idle.

**2. Wait for a response**

```cpp
t = micros();
while (digitalRead(dhtPin) == HIGH) {
 if (micros() - t > 300) return false;
}
```

When the module responds, it pulls the line LOW; if there is still no change after 300 microseconds, return `false` to prevent the sketch from getting stuck if the line is connected incorrectly. The next two sections, `while`, wait for the 80-microsecond handshake levels; the logic is the same.

**3. Receive the 40-bit data one bit at a time**

```cpp
for (int i = 0; i < 40; i++) {
 ...
 data[i / 8] <<= 1;
 if (micros() - highStart > 40) data[i / 8] |= 1;
}
```

`i / 8` is integer division; the first 8 bits go into `data[0]`, filling 5 bytes in sequence; `<<= 1` shifts left to make room for the lowest bit, and a HIGH level lasting longer than 40 microseconds (between the 28 microseconds for 0 and the 70 microseconds for 1) is recorded as 1.

**4. Checksum**

```cpp
if ((byte)(data[0] + data[1] + data[2] + data[3]) != data[4]) return false;
```

The lowest 8 bits of the sum of the first 4 bytes should equal the 5th byte; otherwise, it is considered a transmission error, and `false` is returned so the main program can print a failure message.

**5. Print**

```cpp
Serial.print("Temp: ");
Serial.print(temp);
```

`print()` does not add a line break, while `println()` does; together, the sections form one line. `delay(2000)` is the waiting interval before the sketch starts the next measurement, ensuring that the interval between readings is longer than the 1 second required by the DHT11; otherwise, the sketch may read old data or fail outright. This is only the reading interval and does not mean that temperature and humidity will physically change within 2 seconds: after breathing on the sensor, holding it in your hand, or moving it near a window, you often need to observe several consecutive lines of readings before you can see the trend stabilize.

## Expected results

After uploading the sketch, open the Serial Monitor (in the upper-right corner of the Arduino software, the magnifying glass icon), and change the baud rate in the lower-right corner to **115200**. Also, **important**: be sure to press the reset button on the controller board or upload the sketch again **after** opening the monitor; otherwise, you may see nothing but garbled text—because the controller board has already started sending data, and the monitor joined halfway through and cannot synchronize.

If everything is working normally, a line of temperature and humidity readings will appear every 2 seconds, in the format `Temp: <integer> C  Humidity: <integer> %RH`. The numbers depend on the environment at the time. **The values and number of steps listed below are only example results under one set of conditions**, not a fixed sequence of readings:

1. At startup, the example is `Temp: 20 C  Humidity: 70 %RH`, after which the humidity fluctuates slightly between 69%, 68%, and 67%, which is normal environmental fluctuation; your starting point and range of fluctuation will differ.
2. **Breathe onto it**: Bring your mouth to within a few centimeters of the module (do not touch it or blow directly onto the sensing area), and gently breathe onto it. In the example record, humidity gradually rises from 67% to 79%, 92%, and 95%, while temperature rises from 20℃ to 21℃, 22℃, 25℃, and 26℃. This is only an example under specific conditions: room temperature, the distance and duration of breathing onto it, airflow, and the module’s position all affect the amount and time of the rise. It may take several consecutive lines or longer to see a noticeable increase; after you stop, the readings will gradually fall, and the time they take to return to normal also varies with the environment.
3. **Hold the module between your fingers**: Gently bring two fingers near the sensing area on the front of the module, allowing your body heat to transfer to it. The temperature reading will gradually climb as heat is conducted; under the example conditions, an increase of 1～2 ℃ can be seen after several readings. The specific increase and waiting time depend on your hand temperature, contact position, and the sensor’s response speed. After you release it, the reading will likewise take time to gradually fall.
4. **Place it by a window**: Move the entire device near a window or an air conditioner outlet and leave it there for a while. You will see the temperature and humidity change with the environment; the rate of change depends on airflow and temperature difference, so there is no need to expect a change within just one or two minutes.

When observing, look for a **stable trend across several consecutive lines**, rather than expecting a particular line to jump immediately to a specific number. Avoid touching the sensing area directly with your fingers or blowing directly onto it for a prolonged time, to prevent inaccurate readings or moisture getting onto the module. It is sufficient for complete lines in the format `Temp: <integer> C  Humidity: <integer> %RH` to appear steadily on the screen and for the numbers to change slightly with the environment; there is no fixed acceptance value for the specific readings.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p18_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor is full of unreadable garbled text, like “ ” or strange symbols**
Cause: The baud rate does not match.
Solution: Confirm that Serial.begin(115200) is set.

**Problem: The screen keeps printing `Read failed, check wiring` repeatedly**
Cause: The controller board has not completed the handshake with the module.
Solution: Disconnect the power and reconnect the three wires.

**Problem: It works sometimes and fails sometimes, or the temperature and humidity readings are obviously incorrect**
Cause: The most common cause is reading too frequently.
Solution: Restore delay(2000) to 2000 or greater.

Safety tip: Disconnect the power before wiring to prevent short circuits; connect V only to 5V; keep the module dry and breathe onto it from a few centimeters away.
