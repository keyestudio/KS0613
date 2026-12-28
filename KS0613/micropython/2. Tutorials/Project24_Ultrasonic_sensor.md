# Project 24: Ultrasonic Sensor

## Overview

Reversing sensors and robot vacuum cleaners use ultrasonic waves to measure distance. In this project, connect Trig on the ultrasonic module to GPIO5, Echo to GPIO13, and the white LED module to GPIO2. The program measures and prints the distance every 0.2 seconds in the format `Distance: value cm -> ...`; when the distance is between 0 and 10 cm, it turns on the white LED module and prints `too close!`; at all other distances, it turns the LED off and prints `clear`.

## Required Components

Before you begin, tidy up your desk and arrange the following items in a row. The development board, jumper wires, and USB cable have been used many times in the previous lessons, so we will not introduce them again here. We will focus on the pins of the ultrasonic module, because it has four pins, one more than the modules used before.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×7 | Type-C USB cable ×1 |

| ![Ultrasonic Sensor](../media/MD0017.jpg) | ![White LED Module](../media/KS6001.jpg) |
| :---: | :---: |
| Ultrasonic sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The development board is the ESP32 PLUS development board; this project mainly uses the ultrasonic sensor. For extended operation, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Lesson 1 (module LED S connects to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

**Why use female-to-female jumper wires?** The ultrasonic module has male pins (pin headers), and the pins brought out from the ESP32 PLUS development board are also male, with female headers around them. Both ends need to be “female” to fit over them. When picking up the wires, count them to make sure there are 4.

## Get to Know the Components

Hold the  in your hand and take a look: two silver metal cylinders stand upright on the small board, like two little eyes. These two cylinders are the core of the module.

One is the **transmitter**, with a piece of piezoelectric ceramic attached inside. When a 40kHz electrical signal is applied, the ceramic vibrates rapidly at the same frequency, converting electricity into sound and sending it out.

The other is the **receiver**, which has a similar structure but works in reverse: sound waves strike the ceramic and make it vibrate and deform, causing the ceramic to generate a weak voltage and convert the sound back into electricity.

Four pins come out from the bottom of the module, labeled VCC, Trig, Echo, and GND. Remember this order; not a single wire must be connected incorrectly. Trig is the “starter pistol”: the module only starts sending waves when the development board sends it a short pulse. Echo is the “stopwatch”: from when the module sends the waves until it receives the echo, Echo stays at a high level.

![MD0017 Pinout Diagram](../media/MD0017_pinout.png)

The image above shows the module pin definitions. Identify the four pins on the module in your hand: VCC and GND are for power, while Trig and Echo are the two signal pins, one input and one output.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Trigger (Trig) + Echo (Echo) |
| Measurement range | 2 – 400 cm |
| Measurement accuracy | About 3 mm |
| Operating frequency | 40 kHz |
| Interface | 4P: VCC / Trig / Echo / GND |
## How It Works

The development board sets the Trig pin HIGH for at least 10 microseconds, like pulling a trigger.

The circuit inside the module immediately drives the transmitter to send out 8 consecutive 40kHz ultrasonic pulses.

At the exact same moment the waves are sent, the module pulls the Echo pin HIGH and starts timing.

Distance = time × 340 ÷ 2; divide by 2 because the sound wave makes a round trip. Soft, slanted surfaces scatter ultrasonic waves, resulting in larger readings.

Therefore, the time Echo stays HIGH is the total time the sound wave takes to travel back and forth.

![MD0017 Schematic](../media/MD0017-1.gif)

![MD0017 Schematic](../media/MD0017-2.gif)

The image above shows the full timing sequence, from triggering and sending the waves, through waiting for the echo, to Echo going LOW. Pay particular attention to the width of the HIGH level on the Echo line—it is what we actually need to measure.

The HC-SR04 is rated for a 5 V supply; if the board only outputs 3.3 V (such as a micro:bit), this is derated operation and distance measurements may be unstable. We recommend testing it before deciding whether to use an external 5 V supply.

Reversing sensors and robot vacuum cleaners use ultrasonic waves to measure distance. In this project, connect Trig on the ultrasonic module to GPIO5, Echo to GPIO13, and the white LED module to GPIO2. The program measures and prints the distance every 0.2 seconds in the format `Distance: value cm -> ...`; when the distance is between 0 and 10 cm, it turns on the white LED module and prints `too close!`; at all other distances, it turns the LED off and prints `clear`.

In the program, use the ultrasonic module (Trig GPIO5, Echo GPIO13) to measure distance: when the distance is between 0~10 cm, turn on the white LED module (GPIO2) and print too close!; otherwise, turn it off and print clear.

`TRIG_PIN, ECHO_PIN = 5, 13`: Connect Trig to GPIO5 as an output and Echo to GPIO13 as an input; `LED_PIN = 2` connects to the white LED module.
## Wiring Instructions

With the power off, connect the wires as shown in the table below: VCC to 5V, GND to GND, Trig to GPIO5, and Echo to GPIO13.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Ultrasonic sensor VCC | DIGITAL header pin 5V (V column) | Powers the module; the HC-SR04 uses 5V |
| Ultrasonic sensor GND | GND | A common ground is required so the signals have a shared reference point |
| Ultrasonic sensor Trig | GPIO5 | The development board outputs a trigger pulse to tell the module “you can shout now” |
| Ultrasonic sensor Echo | GPIO13 | Input to the development board; measures how long the signal stays HIGH |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Reversing VCC and GND will cause a short circuit and burn out the module; do not pull the wires too tight; leave the area within 0.5 meters in front of the sensor clear. (Read the letters, not the positions.)

![Wiring Diagram](../media/p24_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program uses the ultrasonic module (Trig GPIO5, Echo GPIO13) to measure distance: when the distance is between 0~10 cm, turn on the white LED module (GPIO2) and print too close!; otherwise, turn it off and print clear.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: ultrasonic
# Function: Measure distance; LED on when 0 < distance < 10 cm
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, time_pulse_us
import time

TRIG_PIN, ECHO_PIN = 5, 13
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)

def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)   # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000               # 0.0343cm/us / 2

print("Ultrasonic sensor ready!")
while True:
    cm = read_distance_cm()
    if 0 < cm < 10:
        led.value(1)
        print("Distance: {} cm -> too close!".format(cm))
    else:
        led.value(0)
        print("Distance: {} cm -> clear".format(cm))
    time.sleep_ms(200)
```

## Code Explanation





This program uses the ultrasonic module (Trig GPIO5, Echo GPIO13) to measure distance: when the distance is between 0~10 cm, turn on the white LED module (GPIO2) and print too close!; otherwise, turn it off and print clear.

**1. Initialize the ultrasonic pins and LED**

```python
from machine import Pin, time_pulse_us
import time

TRIG_PIN, ECHO_PIN = 5, 13
LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)
led = Pin(LED_PIN, Pin.OUT)
```

*   Import Pin and time_pulse_us: control the pin level; measure the pulse width.
*   Import the time module for delays and timing.
*   `TRIG_PIN, ECHO_PIN = 5, 13`: Connect Trig to GPIO5 as an output and Echo to GPIO13 as an input; `LED_PIN = 2` connects to the white LED module.
*   `trig` initial value is 0 (do not trigger it yet); `echo` reads the Echo HIGH level; `led` is set as an output.

**2. `read_distance_cm()`: Send a trigger pulse and convert the result to centimeters**

```python
def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)   # echo HIGH time, 30ms timeout
    if duration < 0:
        return 0
    return duration * 17 // 1000               # 0.0343cm/us / 2

print("Ultrasonic sensor ready!")
```

*   `read_distance_cm()` performs one complete distance measurement and returns the distance in centimeters.
*   First pull the pin LOW for 2 microseconds, then HIGH for 10 microseconds, and then LOW again to send the module a distance-measurement trigger pulse.
*   `time_pulse_us(echo, 1, 30000)` measures how long the Echo signal stays HIGH in microseconds, waiting up to 30 milliseconds; if it times out and returns a negative number, then `return 0`.
*   The speed of sound is about 0.0343 cm/µs; divide by 2 to get the one-way distance: `duration * 17 // 1000` converts it to centimeters.

**3. Main loop: turn on the light as a reminder when the distance is less than 10 cm**

```python
while True:
    cm = read_distance_cm()
    if 0 < cm < 10:
        led.value(1)
        print("Distance: {} cm -> too close!".format(cm))
    else:
        led.value(0)
        print("Distance: {} cm -> clear".format(cm))
    time.sleep_ms(200)
```

*   The main loop calls `read_distance_cm()`: `0 < cm < 10` indicates that an obstacle is very close, so `led.value(1)` turns on the light and prints `too close!`; otherwise, it turns off the light and prints `clear`.
*   `time.sleep_ms(200)`: Measure once every 0.2 seconds, allowing the ultrasonic module time to receive the echo.

## Experiment Results
After uploading successfully, open the **Shell** window at the bottom of Thonny (baud rate 115200). You will first see `Ultrasonic sensor ready!`, followed by the distance being printed line by line, for example `Distance: 35 cm -> clear` (in the actual photo, `7/9/4 cm -> too close!` up close and `11/13/16/35 cm -> clear` farther away):

1. **Hold your palm flat about 30 centimeters in front of the module** and slowly move it forward: the numbers gradually decrease, 28, 25, 20, 15…… The end of each line remains `-> clear`, and the white LED module on GPIO2 stays off.
2. **When your hand is less than 10 centimeters away**, the end of the line changes to `-> too close!` and the small light **turns on**; move your hand back so the distance exceeds 10 centimeters, and the light turns off again.
3. **Hold a piece of stiff cardboard still at a distance of 20 centimeters**. The number should stay around 20 (fluctuations of ±1–2 centimeters are normal); move it to 50 centimeters, and the number should jump to around 50.
4. There is a blind zone within about 2 centimeters in front of the module; if an object is too close, the measurement may actually be inaccurate. If no echo is detected, `Distance: 0 cm -> clear` will be displayed; this is normal.

![Thonny serial output](../media/p24_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: `Distance: 0 cm -> clear` keeps printing in the Shell, and it does not change even when you block the sensor with your hand**
Cause: The most common cause is that the Trig and Echo wires are reversed.
Solution: Disconnect the power, then check each wire against the wiring table.

**Problem: The numbers jump around, for example, alternating between 5cm and 300cm**
Cause: Poor contact in the jumper wires causes momentary fluctuations in the readings.
Solution: First, press each of the four jumper wires firmly into place.

**Problem: Running the program displays `ImportError: no module named machine`**
Cause: The firmware burned onto the development board is not MicroPython firmware.
Solution: First make sure the correct serial port is selected in the bottom-right corner of Thonny.

Safety tip: Always disconnect the power before connecting or removing wires. If you pull out jumper wires while the USB cable is plugged in, the wire ends can easily touch nearby pins and cause a short circuit.
