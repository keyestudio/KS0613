# Project 17: Flame Sensor

## Overview

The flame sensor detects the infrared light emitted by a flame. In this project, connect the flame sensor to GPIO35 and the white LED module to GPIO2: the program reads the sensor every 0.1 seconds, converts the reading to a value from 0 to 1023, and prints `Flame: value -> LED ON/OFF`; when the converted value is less than 400, it outputs a HIGH level to turn on the module LED; otherwise, it outputs a LOW level to turn it off.

## Required Components

First, arrange the items you will need for this project neatly on your desk. The flame sensor module has only 3 pins, and if even one is plugged in incorrectly, it will not give a reading, so check the silkscreen next to the pins carefully before you begin. The development board, jumper wires, and USB cable have all been used in earlier lessons, so they will not be introduced again here.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Flame sensor module](../media/KS6020.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Flame sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller is an ESP32 PLUS development board; this project mainly uses a flame sensor module. For long-term operation, we recommend adding an external power supply and connecting it to the controller; the white LED module from Lesson 1 is also used (connect the module LED's S pin to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

## Get to Know the Components

![KS6020 pin diagram](../media/KS6020_pinout.png)

The diagram shows the front of the module and the positions of its three pins. The black, light-bulb-shaped component at the very front of the module is the infrared receiver. It has a small raised lens on top that is specially designed to “focus” infrared light into it. The silkscreen next to it is marked with the letters S, V, and G. Be sure to look closely at them in the light: S is the signal, V is the power, and G is the ground. There is usually a small screw on the back of the module (for adjusting sensitivity). We will not adjust it in this project; just leave it at the factory setting.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Module model | Flame sensor |
| Operating voltage | DC 3.3–5 V |
| Operating Current | 100 mA |
| Maximum Power | 0.5 W |
| Control Signal | Digital + Analog |
| Detection Distance | 2 – 40 cm |
| Sensitive Wavelength Range | 760 – 1100 nm infrared |
| Operating Temperature | −10 ℃ ~ +50 ℃ |
| Module dimensions | 32 × 24 mm |

The detection distance can be adjusted using the potentiometer on the board; it is sensitive to lighter/candle flames and less sensitive to incandescent lamps. Avoid interference from direct sunlight.

Source of parameters: Cross-checked against Keyestudio’s official English module documentation (Parameters / Specifications table) and BOM production documentation.

## How It Works

![KS6020 schematic](../media/KS6020.gif)

This schematic shows several of the most important parts inside the module: an infrared receiving diode connected in series with a resistor, with the point in between serving as our S pin.

Inside this component is a special PN junction (a two-layer structure made of semiconductor material). When infrared light shines on it, photons “knock” electrons out of the material, producing a very small current. This phenomenon is called the photoelectric effect.

When this current flows through the resistor on the module, it becomes a voltage.

Flame is close and large → strong infrared light → high current → low voltage at the S pin → the program reads a small number;

Flame moves away → weak infrared light → low current → high voltage at the S pin → the program reads a large number.

The S pin outputs a continuously changing voltage. The ESP32 cannot understand voltage directly; inside it is a component called an ADC (analog-to-digital converter), which is designed to “translate” voltage into numbers.

After the program reads the raw value, it converts it to `value = raw * 1023 // 4095`. When `value < 400`, it determines that there is a flame: it outputs **HIGH** at GPIO2 `led.value(1)` to light the white LED module and prints `Flame: xx -> LED ON`; otherwise, it outputs LOW `led.value(0)` to turn it off and prints `-> LED OFF`. It measures once every 100 milliseconds.

The flame sensor can detect the infrared light emitted by a flame.

In the program implementation, read the flame sensor (GPIO35): when the converted value is less than 400, light the white LED module (GPIO2, lit by a HIGH level); otherwise, turn it off, and print the reading and the LED status.
## Wiring Instructions

The overall idea is simple: the module’s S pin sends voltage to the development board, while the V and G pins provide power and the return path. We choose GPIO35 as the analog input pin because it belongs to the ESP32’s ADC1 channel, can only be used for input, will not be mistakenly set as an output, and will not conflict with onboard functions, making it very suitable for analog measurements.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Flame sensor A0 | GPIO35 | Analog signal output, read in the program using `flame.read()` |
| Flame sensor D0 | Not connected (left floating) | Digital comparator output; not used in this lesson |
| Flame sensor V | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| Flame sensor G | GND | A common ground is required; otherwise, there is no voltage reference point and the readings will jump around |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

Note: As shown in the wiring diagram, connect V to 3V3 in the POWER section and G to GND, and connect S directly to GPIO. Do not connect to 5V.

After connecting everything, check it once more against the wiring table and diagram above. Only connect the USB cable and power it on after confirming that everything is correct.

![Wiring diagram](../media/p17_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the flame sensor (GPIO35): when the converted value is less than 400, it turns on the white LED module (GPIO2, lights up when HIGH); otherwise, it turns it off, and prints the reading and LED status.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: flame_sensor
# Function: Read flame value; LED on (active high) when value < 400
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Flame sensor ready!")
while True:
    raw = flame.read()
    value = raw * 1023 // 4095
    if value < 400:
        led.value(1)                 # active high: HIGH lights the LED
        print("Flame: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Flame: {} -> LED OFF".format(value))
    time.sleep_ms(100)
```

## Code Explanation





This program reads the flame sensor (GPIO35): when the converted value is less than 400, it turns on the white LED module (GPIO2, lights up when HIGH); otherwise, it turns it off, and prints the reading and LED status.

**1. Initialize the flame ADC and LED**

```python
from machine import Pin, ADC
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Flame sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `flame`: GPIO35 is connected to the flame sensor, and the ADC range is extended to approximately 0~3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: Control the LED using the threshold of 400 (lights up when HIGH)**

```python
while True:
    raw = flame.read()
    value = raw * 1023 // 4095
    if value < 400:
        led.value(1)                 # active high: HIGH lights the LED
        print("Flame: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Flame: {} -> LED OFF".format(value))
    time.sleep_ms(100)
```

*   `raw = flame.read()` reads the raw value from 0~4095, then `value = raw * 1023 // 4095` converts it to 0~1023.
*   `value < 400` indicates strong infrared light (flame detected): `led.value(1)` outputs HIGH to light the LED and prints `LED ON`; otherwise, `led.value(0)` turns it off and prints `LED OFF`.
*   `time.sleep_ms(100)`: Check once every 0.1 seconds.

## Experiment Results
![Experiment results](../media/p17_result.gif)

*Figure: Actual behavior while the program is running (animated)*

Connect the USB cable, open the programming software, select the correct development board and port, and click Upload. After the upload succeeds, open the **Shell** window at the bottom of Thonny.

At this point, you should see:

1. About 10 lines of output appear on the screen every second, in the format `Flame: value -> LED ON/OFF`. Under normal indoor lighting (with no flame), this value is usually fairly high, typically above 400 (the actual measured value with no flame is `Flame: 1023 -> LED OFF`). Occasional small fluctuations are normal.
2. The white LED module connected to GPIO2 **remains off** (the program outputs a LOW level at this point), indicating that the program considers the situation “safe.”
3. Now take a lighter (do not light it yet; just bring it close), or point a TV remote at the module and press a button—the infrared light shines on it, and the value on the screen will drop noticeably.
4. If you light the lighter, **slowly** move the flame to about 20 centimeters from the module. The value will drop quickly. When the converted value is less than 400, the program outputs a HIGH level to GPIO2, and the white LED module connected to GPIO2 lights up with a “snap.” The screen continues printing smaller numbers.
5. Move the lighter away and blow out the flame. The value quickly rises above 400, and the small light goes out. It lights up when something gets close and goes out when it moves away. The response is almost immediate—this is the sign that the experiment was successful.

> The sensitivity and reading range may vary between module batches: if the value is below 400 even without a flame, causing the small light to stay on, reduce the 400 in `value < 400` in the condition; if the light does not turn on when you bring the flame close, increase the 400.

![Thonny serial output](../media/p17_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The number is always 0 or barely changes, and the lighter has no effect**
Cause: This is usually a wiring issue—the S, V, and G wires are plugged in the wrong order.
Solution: Refer to the wiring table and reconnect the three wires one by one.

**Problem: The number stays at 4095 and the voltage will not drop below 3.3V**
Cause: Attenuation has not been set (the `atten` line was omitted).
Solution: Check whether `flame.atten(ADC.ATTN_11DB)` is present in the code.

**Problem: The lighter is clearly lit, but the number drops only a little**
Cause: The lighter flame is small.
Solution: Move the flame to 20 ~ 30 centimeters from the module, directly in front of the black receiver, and try again.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
