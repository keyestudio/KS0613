# Project 41: Joystick Magic Wand

## Overview

The joystick magic wand links a joystick, colorful lights, and a buzzer. In this project, the joystick's X-axis (GPIO35) and Y-axis (GPIO34) are used to detect directions. Four 6812 LEDs are connected to GPIO25, and a passive buzzer is connected to GPIO26: push right to light the red LED and play 523Hz, push left to light the green LED and play 659Hz, push up to light the blue LED and play 784Hz, and push down to light the yellow LED and play 1047Hz; release the stick and let it return to the center to turn off the lights and stop the sound.

## Required Components

First, clear your desk, leaving only the items needed for this project. The ESP32 PLUS development board, jumper wires, and Type-C USB cable have been used repeatedly in previous lessons. In this project, they serve as the “base,” and the focus is on combining three external modules: the joystick for “pushing,” the 6812 RGB module for “lighting up,” and the passive buzzer for “making sound.”

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×11 | Type-C USB cable ×1 |
| ![Joystick Module](../media/KS6050.jpg) | ![6812 RGB Module](../media/KS6009.jpg) | ![Passive Buzzer Module](../media/KS6011.jpg) |
| Joystick module ×1 | 6812 RGB module ×1 | Passive buzzer module ×1 |

**Component description**: The controller is an ESP32 PLUS development board. This project mainly uses the joystick module, 6812 RGB module, and passive buzzer module. For long-term operation, we recommend adding an external power supply and connecting it to the development board.

The key specifications of the three modules are summarized in the table below. Take two minutes to read it before wiring; it will save you a lot of trouble during debugging:

| Module | Operating voltage | Measurement/output range | Accuracy/resolution | Interface type | Pin definitions |
|---|---|---|---|---|---|
| Joystick module  | 3.3V (V must be connected to 3V3, not 5V) | When V is connected to 3V3, the X and Y axes each output an analog voltage of 0–3.3V; the button outputs a switching signal | Determined by the controller ADC; 12-bit for ESP32, 0–4095 | Analog + digital | G: ground, V: power, X: left/right axis, Y: up/down axis, SW: button |
| 6812 RGB module  | 5V (it can also light up at 3.3V, but will be dim) | 0–255 per channel, 16.77 million colors total | 24-bit color depth | Single-wire serial data, about 800kHz | G: ground, V: power, S: data input (DIN) |
| Passive buzzer module  | 3.3V–5V | Input square-wave frequency about 200–5000Hz | Frequency set by the program; error depends on program parameters | Digital square-wave input (PWM) | G: ground, V: power, S: signal |

The labels printed on the modules may be G/V/X/Y/SW, or they may be G/V/S/S/S. Match each connection to the labels on the actual module; do not plug them in according only to the order shown in this project.

## How It Works

![Joystick Module Schematic](../media/KS6050.gif)

![6812 RGB Module Principle](../media/KS6009.png)

The program reads the raw values of joystick X (GPIO35) and Y (GPIO34) (0~4095) every 100 milliseconds, and determines the direction using the “divide first, then compare” method—which is equivalent to comparing the raw values directly with the thresholds:

- `x // 40 > 65` (x > 2600): Push right → all 4 LEDs glow red + buzzer at 523 Hz
- `x // 30 < 50` (x < 1500): Push left → all glow green + 659 Hz
- `y // 40 > 65` (y > 2600): Push up → all glow blue + 784 Hz
- `y // 30 < 50` (y < 1500): Push down → all glow yellow + 1047 Hz
- In all other cases (joystick centered): all LEDs turn off and the buzzer stops

The buzzer outputs a square wave using PWM, with the duty cycle fixed at 512; each time the sound changes, first call `buzzer.freq(frequency)` and then `buzzer.duty(512)`. For silence, use `buzzer.duty(0)`. Only fill the first 4 LEDs (all 4 LEDs in the strip change color together); the data pin is GPIO25.

The joystick magic wand links a joystick, colorful lights, and a buzzer. In this project, the joystick's X-axis (GPIO35) and Y-axis (GPIO34) are used to detect directions. Four 6812 LEDs are connected to GPIO25, and a passive buzzer is connected to GPIO26: push right to light the red LED and play 523Hz, push left to light the green LED and play 659Hz, push up to light the blue LED and play 784Hz, and push down to light the yellow LED and play 1047Hz; release the stick and let it return to the center to turn off the lights and stop the sound.

Each of the four directions has a fixed color and tone; the sound stops when the joystick returns to center.

Import ADC, Pin, and PWM: read analog values; control pin levels; output PWM signals.

The joystick consists of two perpendicular potentiometers, and the center value varies due to tolerances. Using upper and lower limits to create a dead zone prevents false triggers when you let go; the 6812 LEDs and buzzer are refreshed together after each check. The LEDs are daisy-chained over a single data line; the display is latched after writing a complete frame.
## Wiring Instructions

Disconnect the power and wire the circuit according to the table below. Check that the connections are correct before powering on.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Joystick module G | GND | Common ground; the ground of all modules must be connected together |
| Joystick module V | 3V3 | When connected to 3V3, the idle reading is about 2048, within the center range of 1500–2600; do not connect it to 5V, or the idle reading will be about 3100 and cause constant false triggering (the POWER 3V3 pin) |
| Joystick module S (X axis) | GPIO35 | Input-only analog pin, part of ADC1, with stable readings; matches the program `adc_x.read()` |
| Joystick module S (Y axis) | GPIO34 | Same as above, ADC1 channel; matches the program `adc_y.read()` |
| Joystick module B (button) | GPIO36 | ADC1 input pin used for digital reading; no internal pull-up, and testing shows that an external pull-up resistor is required |
| 6812 RGB module G | GND | Common ground |
| 6812 RGB module V | V | Use V (5V) for power to match the signal level; this is the most reliable option (the DIGITAL V pin) |
| 6812 RGB module S | GPIO25 | Single-wire data; this pin number must exactly match pinLED in the program |
| Passive buzzer G | GND | Common ground |
| Passive buzzer V | V | Connect the passive buzzer to 5V power (the DIGITAL V pin) |
| Passive buzzer S | GPIO26 | The program uses `buzzer.freq()` to output a square wave on this pin |

> Connect joystick V to 3V3 (connecting it to 5V will cause false triggering), and connect the 6812 and buzzer V pins to 5V. Do not connect the signal pins to 5V.

![Wiring diagram](../media/p41_wiring.png)

The image shows a physical wiring example. When wiring, refer to the labels printed on the modules and the wiring table in this article. In the image, the red wire for the joystick module V is connected to the development board’s 3V3 header pin, while the 6812 and buzzer V pins are connected to 5V, consistent with the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p41_flowchart.png)

**Flow summary**: Every 100 ms the main loop reads the X/Y ADC channels and tests the four direction thresholds in order with if / elif: the matching direction turns the whole strip to its color and plays its tone; if none matches, the strip goes dark and the buzzer is muted.

## Example Program
This program reads joystick X (GPIO35) and Y (GPIO34): push right for a red light at 523Hz, left for a green light at 659Hz, up for a blue light at 784Hz, and down for a yellow light at 1047Hz (4 6812 LEDs connected to GPIO25, buzzer connected to GPIO26). When the joystick returns to center, the lights turn off and the sound stops.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: joystick_wand
# Function: Joystick direction changes the 6812 LED color and the buzzer pitch
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import ADC, Pin, PWM
import neopixel
import time

adc_x = ADC(Pin(35))
adc_y = ADC(Pin(34))
adc_x.atten(ADC.ATTN_11DB)
adc_y.atten(ADC.ATTN_11DB)

RGB_PIN = 25
BUZZER_PIN = 26
RGB_COUNT = 4

np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)


def show(color, freq):
    np.fill(color)
    np.write()
    buzzer.freq(freq)
    buzzer.duty(512)


print("joystick magic wand start")
while True:
    x = adc_x.read()            # 0~4095
    y = adc_y.read()            # 0~4095

    if x // 40 > 65:
        show((255, 0, 0), 523)          # right -> red
    elif x // 30 < 50:
        show((0, 255, 0), 659)          # left  -> green
    elif y // 40 > 65:
        show((0, 0, 255), 784)          # -> blue
    elif y // 30 < 50:
        show((255, 255, 0), 1047)       # -> yellow
    else:
        np.fill((0, 0, 0))
        np.write()
        buzzer.duty(0)
    time.sleep_ms(100)
```

## Code Explanation





This program reads joystick X (GPIO35) and Y (GPIO34): push right for a red light at 523Hz, left for a green light at 659Hz, up for a blue light at 784Hz, and down for a yellow light at 1047Hz (4 6812 LEDs connected to GPIO25, buzzer connected to GPIO26). When the joystick returns to center, the lights turn off and the sound stops.

**1. Initialize the joystick ADC, LEDs, and buzzer**

```python
from machine import ADC, Pin, PWM
import neopixel
import time

adc_x = ADC(Pin(35))
adc_y = ADC(Pin(34))
adc_x.atten(ADC.ATTN_11DB)
adc_y.atten(ADC.ATTN_11DB)

RGB_PIN = 25
BUZZER_PIN = 26
RGB_COUNT = 4

np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)
```

*   Import ADC, Pin, and PWM: read analog values; control pin levels; output PWM signals.
*   Import the neopixel module to drive the 6812 RGB LEDs
*   Import the time module for delays and timing.
*   `adc_x` and `adc_y` are connected to GPIO35 and 34, respectively; the two `atten()` channels extend the range to about 0~3.3V.
*   `RGB_PIN = 25` is connected to 4 6812 LEDs, and `BUZZER_PIN = 26` is connected to the buzzer; `buzzer.duty(0)` is initially silenced.
*   `np` is the LED object, and `buzzer` uses PWM to output tones.

**2. `show()`: Set the LED color and tone at the same time**

```python
def show(color, freq):
    np.fill(color)
    np.write()
    buzzer.freq(freq)
    buzzer.duty(512)


print("joystick magic wand start")
```

*   `show(color, freq)` completes color setting and `np.write()` refresh in one operation, while `buzzer.freq(freq)` and `duty(512)` produce sound.

**3. Main loop: Change the color and pitch according to the joystick direction**

```python
while True:
    x = adc_x.read()            # 0~4095
    y = adc_y.read()            # 0~4095

    if x // 40 > 65:
        show((255, 0, 0), 523)          # right -> red
    elif x // 30 < 50:
        show((0, 255, 0), 659)          # left  -> green
    elif y // 40 > 65:
        show((0, 0, 255), 784)          # -> blue
    elif y // 30 < 50:
        show((255, 255, 0), 1047)       # -> yellow
    else:
        np.fill((0, 0, 0))
        np.write()
        buzzer.duty(0)
    time.sleep_ms(100)
```

*   Read the raw values from the X and Y channels, 0~4095.
*   Push right: `x // 40 > 65` adjusts `show((255,0,0), 523)` for a red light and low tone; push left: `x // 30 < 50` for a green light at 659Hz; push up: `y // 40 > 65` for a blue light at 784Hz; push down: `y // 30 < 50` for a yellow light at 1047Hz.
*   When the joystick returns to center, `np.fill((0,0,0))` + `np.write()` turn off the LEDs, and `buzzer.duty(0)` stops the sound.
*   `time.sleep_ms(100)`: Read the joystick once every 0.1 seconds.

## Experiment Results
![Experiment Results](../media/p41_result.gif)

*Figure: Actual behavior while the program is running (animated)*

1. Joystick in the center: the LED is off, and the buzzer is silent;
2. Push **right**: the LED turns **red**, and the buzzer plays the low note “do” at 523 Hz;
3. Push **left**: The LED turns **green** and plays “mi” at 659 Hz;
4. Push **down**: The LED turns **blue** and plays “sol” at 784 Hz;
5. Push **up**: The LED turns **yellow** and plays a high “do” at 1047 Hz;
6. Release to return to the center: The light turns off and the sound stops.

Each of the four directions has a fixed color and tone, and the sound stops when the joystick returns to center. This project initializes and fills the 6812 module using 4 LEDs, with all 4 LEDs changing color together for each direction. Direction detection first divides the raw readings by 40 / 30, then compares them with 65 / 50 (equivalent to comparing them with 2600 / 1500).

![Thonny serial output](../media/p41_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The LEDs do not light up, or only a very dim point of light appears and the color looks whitish**
Cause: LEDs such as those in the 6812 are sensitive to both the supply voltage and data-line connections.
Solution: With the power off, check the connections again: V goes to the development board pin marked 5V, G goes to GND, and S goes to GPIO25.

**Problem: The joystick immediately reaches the maximum when moved, or the numbers jump around when it is still, and the buzzer occasionally beeps**
Cause: “Immediately reaches the maximum when moved” means the ADC range is not set correctly; “jumps around when still” is most likely because the joystick's V is connected to 5V instead of 3V3.
Solution: First confirm that both lines `adc_x.atten(ADC.ATTN_11DB)` and `adc_y.atten(ADC.ATTN_11DB)` are in the code, and that the joystick's V is connected to 3V3 and G to GND. When the module is still, the raw X/Y values should be around 2048.

**Problem: Can I connect 5V to the joystick's X or Y, or directly to GPIO34 or GPIO35?**
Reason: The ESP32 GPIO uses 3.3V logic.
Solution: Always wire it this way: “Module V to the development board’s power, module G to GND, and only S (signal) to GPIO.”

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
