# Project 17: Flame Sensor

## Overview

Flames radiate infrared light in a specific wavelength band, to which the photodiode is sensitive. In this project, the analog value from the flame sensor is read and printed every 0.1 seconds; if it falls below the threshold, the light turns on as an alarm.

## Required components

| ![Controller board](../media/UNO_R3.jpg) | ![Jumper wires](../media/10220007.jpg) | ![USB Type-B cable](../media/12600028.jpg) | ![Flame sensor](../media/KS6020.jpg) |
| :---: | :---: | :---: | :---: |
| Controller board ×1 | Jumper wires ×3 | USB Type-B cable ×1 | Flame sensor ×1 |

**Component description**: The main controller board is the controller board (Arduino Uno); this project primarily uses a flame sensor. Supply power using the verified USB Type-B cable power supply setup; no additional external power supply is required. (Male-to-female jumper wires)

## Getting to know the component

![Pinout diagram](../media/KS6020_pinout.png)

- A / AO: Analog signal output; connect it to A0 on the Arduino Uno for this project.
- D / DO: Digital signal output; it is not connected in this project.
- VCC: Module power supply; connect it to 5V on the Arduino Uno for this project.
- GND: Module ground; connect it to GND on the Arduino Uno.

The flame sensor is especially sensitive to infrared light that is invisible to the human eye. When a flame burns, it emits a large amount of infrared light, which is the secret behind how it can “see fire.”

⚠️ Please remember: Do not reverse the VCC and GND connections. If connected in reverse, the module will not work and may overheat and be damaged in severe cases.

### Specifications

| Parameter | Value |
| --- | --- |
| Module model | Flame sensor |
| Operating voltage | DC 3.3–5 V |
| Operating current | 100 mA |
| Maximum power | 0.5 W |
| Control signal | Digital + analog |
| Detection distance | 2 – 40 cm |
| Sensitive wavelength range | 760 – 1100 nm infrared |
| Operating temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The detection distance can be adjusted using the onboard potentiometer; it is sensitive to lighter/candle flames but has a weak response to incandescent lamps. Avoid interference from direct sunlight.

## How it works

The flame sensor uses a photodiode (Photodiode).

Between the P-type and N-type semiconductors in the figure is a depletion region (Depletion Region). When infrared light emitted by a flame shines on it, photons excite electron-hole pairs, which form a current under the influence of the electric field.

The stronger the flame, the more intense the infrared light it emits, and the greater the current generated.

The module converts this current into a voltage change and outputs it through the signal pin.

It is sensitive to the infrared light from flames and can detect a fire source within a certain distance. Before use, disconnect the power, connect all the wires, and check that they are correct. Then upload the sketch and observe the Serial Monitor readings in both the no-flame and flame-present states to determine the threshold—you must not read the threshold first and then connect the wires.

![Schematic](../media/KS6020.gif)

Flames radiate infrared light in a specific wavelength band, to which the photodiode is sensitive. In this project, the analog value from the flame sensor is read and printed every 0.1 seconds; if it falls below the threshold, the light turns on as an alarm.

This is the “brain” of the whole program. `<` is the less-than sign, meaning: light the LED when the reading is less than 400. The second parameter of `digitalWrite()` accepts only 1 and 0: when the comparison `flameValue < threshold` is true, the result is `true` (that is, 1), equivalent to `HIGH`, which makes pin 13 output 5V and turns on the small onboard LED; when it is false, the result is `false` (0), equivalent to `LOW`, which outputs 0V and turns the LED off. `if` is not written here because the comparison itself results in either 1 or 0 and can be passed directly to `digitalWrite()`.
## Wiring instructions

Disconnect the power, then wire according to the table below. Check each wire carefully before turning the power back on.

| Component pin | Arduino Uno R3 pin | Description |
| --- | --- | --- |
| Flame sensor A / AO (analog signal) | **A0** | Analog input pin; the voltage read is converted to a number from 0-1023 |
| Flame sensor VCC (power) | **5V** | Powers the module; an incorrect connection will prevent it from working and may even damage it |
| Flame sensor GND (ground) | **GND** | Must share a common ground with the controller board; otherwise, the circuit will not work and the readings may jump around |
| Flame sensor D / DO (digital signal) | **Not connected** | This project reads only the analog value, so the digital output pin is left floating |

![Wiring diagram](../media/p17_wiring.png)

Wiring tip: Connect and check the three wires before powering on and reading the signal: A/AO→A0, VCC→5V, GND→GND; leave D/DO unconnected.

## Example sketch

What this program does: It reads the flame sensor once every 0.1 seconds and prints the reading to the Serial Monitor; at the same time, it checks whether the reading is below the threshold of 400. If it is below the threshold, the small onboard LED turns on; otherwise, it turns off.

```cpp
/*
 * File name: Flame Sensor
 * Function: Flame sensor turns the LED on when flame is detected
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int flamePin = A0; // Flame sensor signal pin connected to A0
const int ledPin = 13; // Onboard LED
const int threshold = 400; // Threshold for detecting flame

void setup() {
 Serial.begin(115200); // Open serial at 115200 baud
 pinMode(flamePin, INPUT); // A0 as input to read the voltage
 pinMode(ledPin, OUTPUT); // Pin 13 as output to drive the LED
}

void loop() {
 int flameValue = analogRead(flamePin); // Read a value from 0 to 1023

 Serial.print("Flame: ");
 Serial.println(flameValue); // Print to the serial monitor

 digitalWrite(ledPin, flameValue < threshold);

 delay(100); // Measure every 0.1 s to avoid flooding the serial monitor
}
```

## Code explanation

This program implements the core function of the flame sensor. Let’s look at it in sections:

**1. Three constants**

```cpp
const int flamePin = A0;
const int ledPin = 13;
const int threshold = 400;
```

**2. setup()**

```cpp
Serial.begin(115200);
pinMode(flamePin, INPUT);
pinMode(ledPin, OUTPUT);
```

*   The code in `setup()` runs only once after power is applied, and its purpose is to get everything ready. `Serial.begin(115200)` is like opening a “channel for speaking” on the controller board; 115200 is the speaking speed. When you open the Serial Monitor on the computer later, you must also select a speed of 115200. If the two sides do not match, you will see a lot of garbled text.

**3. Read once**

```cpp
int flameValue = analogRead(flamePin);
```

*   `analogRead()` measures the voltage at A0, translates it into an integer between 0 and 1023, and stores it in `flameValue`. Note the type `int`; it can hold integers from -32768 to 32767, which is more than enough for 0-1023.

**4. Print**

```cpp
Serial.print("Flame: ");
Serial.println(flameValue);
```

*   `Serial.print()` prints without starting a new line, while `Serial.println()` prints and then starts a new line. Together, these two lines display each row on the screen in a format like `Flame: 213`, with one reading per line, making it easy to read. If both use `print`, all the numbers will run together into one long string.

**5. Checking and lighting the LED**

```cpp
digitalWrite(ledPin, flameValue < threshold);
```

*   This is the “brain” of the whole program. `<` is the less-than sign, meaning: light the LED when the reading is less than 400. The second parameter of `digitalWrite()` accepts only 1 and 0: when the comparison `flameValue < threshold` is true, the result is `true` (that is, 1), equivalent to `HIGH`, which makes pin 13 output 5V and turns on the small onboard LED; when it is false, the result is `false` (0), equivalent to `LOW`, which outputs 0V and turns the LED off. `if` is not written here because the comparison itself results in either 1 or 0 and can be passed directly to `digitalWrite()`.

The flow of the entire decision-making process is shown below:

![Lighting judgment logic](../media/p17_logic.png)

**Adjustable parameter**: The reading from this module decreases as the flame gets stronger, so the higher the threshold, the more sensitive it is. Change `threshold` from 400 to 600, and the LED will light up with even a little infrared light, but false alarms are more likely; change it to 200, and the sensor will need to be closer to the flame for the LED to light up, reducing sensitivity. Once you see the actual readings in the Serial Monitor, you can find the most suitable value.

**6. delay(100)**

## Expected results

![Experimental result](../media/p17_result.gif)

*Figure: Actual results while the program is running (animated image)*

Plug in the USB cable, open the programming software, select the correct board and port, and click Upload. After the upload succeeds, open the **Serial Monitor** and set the baud rate in the lower-right corner to **115200**.

At this point, you should see:

1. The screen prints about 10 lines of content per second in the format `Flame: value`. Under ordinary indoor lighting, this value is generally fairly high, fluctuating between a few hundred and one thousand. It is normal for a small number to flash occasionally.
2. The small onboard LED **stays off**, indicating that the program considers things “safe.”
3. Now take a lighter (without lighting it; just bring it close), or point a TV remote at the module and press a button—the infrared light will make the value on the screen drop noticeably.
4. If you light the lighter, **slowly** move the flame to about 20 centimeters from the module. The value will drop rapidly. When it falls below 400, the small onboard LED lights up with a “pop,” while the screen continues printing very small numbers.
5. Move the lighter away and blow out the flame. The value quickly rises again, and the LED turns off accordingly. It lights up as something approaches and turns off as it moves away; the response is almost immediate. This is the sign that the experiment has succeeded.

> This example is for a module whose readings decrease as a flame approaches. If your module behaves the opposite way (the numbers increase as a flame approaches), its polarity design differs from that used in this project. You only need to change `flameValue < threshold` in the sketch to `flameValue > threshold` and adjust the threshold to a suitable value; nothing else needs to be changed. How to check: open the Serial Monitor, light a flame and bring it close to the module, and see whether the number after `Flame:` increases or decreases.

The actual output in the Serial Monitor (baud rate 115200) is shown below:

![Serial Monitor output](../media/p17_serial.png)

*Figure: Arduino IDE Serial Monitor output (Arduino Uno on COM port)*

## Troubleshooting and safety tips

**Problem: The Serial Monitor keeps displaying the same large number, and it does not change no matter how close the sensor gets to the flame**
Cause: The A / AO pin is not fully inserted.
Solution: Disconnect the power and reinsert the three wires.

**Problem: The small light stays on and will not turn off, or it stays off and does not respond no matter what you do**
Cause: The threshold of 400 does not match the actual reading range of your module. The reading from this module decreases as the flame gets stronger. Under normal conditions (no flame), the reading should be clearly above 400; when a flame is brought close, it should be below 400.
Solution: Open the Serial Monitor and check the reading first with no flame, then with a flame brought close. Set the threshold of 400 to a value somewhere between these two readings. If the reading is already below 400 under normal conditions, the light will stay on, so lower the threshold. If the reading is still above 400 when a flame is brought close, the light will not turn on, so raise the threshold.

**Problem: The Serial Monitor displays a bunch of garbled characters or question marks that are hard to understand**
Cause: The baud rate does not match.
Solution: Select 115200 in the monitor, then press the reset button.

Safety tip: Keep away from flammable materials when using an open flame, and extinguish it immediately after testing.
