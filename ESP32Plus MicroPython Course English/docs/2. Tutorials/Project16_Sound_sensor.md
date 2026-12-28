# Project 16: Sound Sensor

## Overview

The hallway light comes on when you clap because of a sound sensor. In this project, connect the sound sensor to GPIO35 and the white LED module to GPIO2: the program reads once every 0.1 seconds, converts the value to 0~1023, and prints `Sound value: value -> LED ON/OFF`; when the converted value is greater than 70, the white LED module lights up, and when it is quiet, it turns off.

## Required Components

First, neatly arrange the items needed for this project on your desk. The components in this project have only 3 pins, and connecting even one incorrectly means you won't get readings, so check the labels carefully before you begin.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Sound sensor module](../media/KS6027.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Sound sensor module ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is an ESP32 PLUS development board; this project mainly uses a sound sensor module. For extended operation, we recommend adding an external power supply and connecting it to the development board. This project also uses the white LED module from Lesson 1 (connect the module LED's S pin to GPIO2). (Either male-to-female or female-to-female jumper wires can be used.)

One more reminder: connect the module's V pin to 3V3 in the development board's POWER area, as shown in the wiring diagram; connect the signal pin S to GPIO35. The ESP32 GPIO can only withstand 3.3V, so do not connect 5V to S.

## Get to Know the Components

In previous lessons, we have already used modules such as LEDs, buzzers, buttons, and joysticks, and we are also familiar with the development board, jumper wires, and USB cable. There is only one truly new face in this project: the **sound sensor module**.

![KS6027 pin diagram](../media/KS6027_pinout.png)

When you hold it in your hand, you'll see that it's a very small board with a little silver cylindrical component on it—that is the microphone (the electret microphone itself), with a few circuit components beside it. Three pins extend from the edge of the board, with letters printed next to them:

- **S** — Signal output; the audio signal comes out here;
- **V** — Positive power supply; connect to 3V3 in the development board's POWER area;
- **G** — Power ground; connect to GND on the development board.

Some batches of the module may also have a D pin printed on them. We don't need it in this project, so just leave it unconnected. Of the three pins, only S carries a “signal”; the other two simply supply power.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Analog |

The output is a sound-intensity envelope (an analog value), not a decibel value. Transient sounds such as claps cause noticeable reading changes, so take multiple samples and use the peak.
## How It Works

That's the fundamental reason it “can measure” sound—there's no mysterious black magic involved.

![KS6027 schematic](../media/KS6027.gif)

The diagram above illustrates how the module works internally: sound waves move the diaphragm, and the change in distance between the diaphragm and the backplate is converted into a slight voltage fluctuation, which is then amplified and sent to the S pin.

So the module also has a first-stage amplifier circuit to amplify this small signal to a level the development board can recognize.

The ESP32 has a component called an ADC (analog-to-digital converter). It has 12-bit precision and converts voltages between 0 ~ 3.3V into 4096 levels, numbered 0 to 4095.

Here's an important point that must be made clear: the ESP32 ADC's default range is only about 0 ~ 1V. Anything above 1V “hits the ceiling,” and the reading stays stuck near the maximum value.

So we must call a setting function in the program to expand the range to 0 ~ 3.3V. This function is `atten()` (attenuation setting).

After reading the raw value `raw`, the program converts it to `value = raw * 1023 // 4095` (0~1023). When `value > 70`, it determines that the “sound is loud enough,” lights the white LED module connected to GPIO2, and prints `Sound value: xx -> LED ON`; otherwise, it turns the LED off and prints `-> LED OFF`. It measures every 100 milliseconds.

The hallway light comes on when you clap because of a sound sensor. In this project, connect the sound sensor to GPIO35 and the white LED module to GPIO2: the program reads once every 0.1 seconds, converts the value to 0~1023, and prints `Sound value: value -> LED ON/OFF`; when the converted value is greater than 70, the white LED module lights up, and when it is quiet, it turns off.

Import Pin, ADC: controls pin levels; reads analog values.
## Wiring Instructions

With the power off, wire the components according to the table below: connect S to GPIO35 (ADC1 input only), V to 3V3 in the POWER area, and G to GND.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Sound sensor S | GPIO35 | Analog signal input; reads voltage changes caused by sound |
| Sound sensor V | 3V3 in the POWER area | Connect to 3V3 (3.3V) in the POWER area as shown in the wiring diagram; this matches the GPIO voltage level |
| Sound Sensor G | GND | Must share a common ground to provide a voltage reference zero point |
| White LED module S | GPIO2 | Signal pin of the module’s LED |
| White LED module V | 3V3 | Module’s positive power connection; connect to the V column in the io2 row of the ANALOG section (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the development board |

⚠️ Never connect V and G the wrong way around; S can only be connected to a signal pin, not to 5V or 3V3; push the jumper wires all the way in.

![Wiring diagram](../media/p16_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Example Program
This program reads the sound sensor (GPIO35): when the converted value is greater than 70, it turns on the white LED module (GPIO2); otherwise, it turns it off, and prints the reading and LED status.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: sound_sensor
# Function: Read sound value; LED on when value > 70
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC
import time

sound = ADC(Pin(35))
sound.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Sound sensor ready!")
while True:
    raw = sound.read()
    value = raw * 1023 // 4095
    if value > 70:
        led.value(1)
        print("Sound value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Sound value: {} -> LED OFF".format(value))
    time.sleep_ms(100)
```

## Code Explanation





This program reads the sound sensor (GPIO35): when the converted value is greater than 70, it turns on the white LED module (GPIO2); otherwise, it turns it off, and prints the reading and LED status.

**1. Initialize the sound ADC and LED**

```python
from machine import Pin, ADC
import time

sound = ADC(Pin(35))
sound.atten(ADC.ATTN_11DB)

LED_PIN = 2  # course 1 white LED module (module LED), S -> GPIO2
led = Pin(LED_PIN, Pin.OUT)

print("Sound sensor ready!")
```

*   Import Pin and ADC: control pin levels and read analog values.
*   Import the time module for delays and timing.
*   `sound`: GPIO35 is connected to the sound sensor, and the ADC range is extended to approximately 0~3.3V.
*   `LED_PIN = 2`: The white LED module is connected to GPIO2; `led` is set as an output.

**2. Main loop: control the LED using a threshold of 70**

```python
while True:
    raw = sound.read()
    value = raw * 1023 // 4095
    if value > 70:
        led.value(1)
        print("Sound value: {} -> LED ON".format(value))
    else:
        led.value(0)
        print("Sound value: {} -> LED OFF".format(value))
    time.sleep_ms(100)
```

*   `raw = sound.read()` reads the raw value from 0~4095, then `value = raw * 1023 // 4095` converts it to 0~1023.
*   `value > 70` indicates that the sound is loud: `led.value(1)` turns on and prints `LED ON`; otherwise, `led.value(0)` turns it off and prints `LED OFF`.
*   `time.sleep_ms(100)`: Samples once every 0.1 seconds to respond promptly to clapping or speech.

## Experiment Results
![Experiment results](../media/p16_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload is complete, open the **Shell** window at the bottom of Thonny. Then, you should see a screen like this:

When it is quiet, the serial output scrolls line by line with content like `Sound value: number -> LED OFF`. The value does not exceed 70, and the white LED module connected to GPIO2 remains off.

Clap your hands toward the small hole in the module, or say a sentence. The reading will rise noticeably. When the value exceeds 70, the end of the same line changes to `-> LED ON`, and the white LED module connected to GPIO2 lights up briefly, then turns off again as the value falls. When you clap repeatedly, the little light will flash along with the sound.

The exact values will vary depending on how quiet your room is, how hard you clap, and how far the module is from your mouth. This is normal; they do not need to match the numbers in the project example exactly. Under normal conditions, the serial output can print values steadily, the values increase noticeably when you clap, and the little light turns on and off along with the sound.

If the little light stays on and does not turn off, the threshold is set too low. Increase the 70 in `value > 70` in the condition; if it does not light when you clap, first check whether the serial values change—the values changing but the light not turning on indicates a threshold issue, while the values not changing indicates a wiring issue.

![Thonny serial output](../media/p16_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: The value is always 0, or stays stuck at 4095**
Cause: In the first case, the jumper wire on the S pin is usually not inserted properly or is plugged into the wrong row.
Solution: Check the S, V, and G pins against the wiring table again.

**Problem: The value jumps around wildly, rising and falling even when things are quiet, and going above 3000**
Cause: GND is not connected properly.
Solution: First, unplug and reinsert the wire on the G pin.

**Problem: The program runs, but nothing is printed in the output window**
Cause: The code is running on the computer instead of on the development board.
Solution: Make sure the editor is connected to the ESP32 PLUS and shows that it is connected.

Safety notice: Always unplug the USB cable to disconnect power before wiring or changing wires; do not reverse V and G, and do not connect the signal wire to the positive power terminal.
