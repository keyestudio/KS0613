# Project 38: Clap Music Box

## Overview

The clap music box links sound detection, a buzzer, and colorful lights. In this project, a sound sensor (GPIO35) detects claps, a passive buzzer (GPIO25) produces sound, and 4 6812 LEDs (GPIO26) display colors: when the raw sound value divided by 10 is greater than 70, it is recognized as a clap (with no repeated triggers within 0.5 seconds). The program prints `clap ! play music`, plays four notes in sequence at 523, 659, 784, and 1047Hz, and changes the 4 LEDs to red, green, blue, and yellow in sequence at the same time.

## Required Components

First, tidy up your workspace and leave out only the items needed for this project. You have used the ESP32 PLUS development board, jumper wires, and Type-C USB cable repeatedly in previous lessons, so we won’t go over them again here. The new combination in this project is three modules that “listen, sing, and light up”: the sound sensor listens, the passive buzzer sings, and the 6812 RGB module lights up.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×9 | Type-C USB cable ×1 |
| ![Sound Sensor](../media/KS6027.jpg) | ![Passive Buzzer Module](../media/KS6011.jpg) | ![6812 RGB Module](../media/KS6009.jpg) |
| Sound Sensor ×1 | Passive Buzzer Module ×1 | 6812 RGB Module ×1 |

**Component Description**: The development board is an ESP32 PLUS development board. This project mainly uses a sound sensor, a passive buzzer module, and a 6812 RGB module. For long-term operation, we recommend adding an external power supply and connecting it to the development board. (Male-to-female or female-to-female jumper wires are both fine.)

The technical specifications of the three modules are summarized below. Take two minutes to read through them before wiring; it will make troubleshooting much easier if you run into problems later:

| Component | Operating Voltage | Measurement Range / Output Characteristics | Accuracy / Resolution | Interface Type | Pin Definition |
|---|---|---|---|---|---|
| Sound sensor | 3.3V～5V (connect to V) | Detects the intensity of environmental sounds and outputs an analog voltage that fluctuates with the sound; when silent, it is approximately half the supply voltage | Sampled by the development board’s 12-bit ADC, 0～4095, approximately 0.8mV per step | Analog output | S signal / V power / G ground |
| Passive buzzer module | 3.3V～5V | Produces sound when a square wave is applied; can cover frequencies from several hundred hertz to several thousand hertz | Pitch is determined by the square-wave frequency; the error depends on the value specified in the program | Digital (PWM square wave) | S signal / V power / G ground |
| 6812 RGB module | 3.3V～5V | One LED, 24-bit color (8 bits each for red, green, and blue, 0～255) | 256 brightness levels per channel | Single-wire data | S data / V power / G ground |

To clarify the matter of “libraries”: this project uses MicroPython. The `neopixel` module required for the 6812 LEDs is already built into the ESP32 MicroPython firmware, so **you do not need to install any libraries on your computer**. Just use `import neopixel` directly in your program. If you get a “neopixel not found” message when running the program, it means the firmware on the board is relatively old. Use Thonny to transfer this file, `neopixel.py`, to the development board. You only need to transfer it once, and it will work from then on.

## How It Works

![Sound Sensor Principle](../media/KS6027.gif)

![Passive Buzzer Principle](../media/KS6011.gif)

![6812 RGB Module Principle](../media/KS6009.png)

The sound sensor converts the sound of a clap into a voltage, and the ESP32 reads the raw value (0~4095) using its ADC. The program takes a reading every 30 milliseconds. The trigger condition is `raw // 10 > 70` (that is, a reading greater than 700 counts as a sound), and more than 500 milliseconds must have passed since the previous trigger (`time.ticks_diff(now, last_clap) > 500`), to prevent one clap from triggering several times in a row.

After triggering, the program prints `clap ! play music`, then plays four notes in sequence. Each time it changes notes, it fills the entire strip of 4 6812 LEDs with one color:

- Red + 523 Hz
- Green + 659 Hz
- Blue + 784 Hz
- Yellow (red + green) + 1047 Hz

Each note sounds for 150 milliseconds, followed by 150 milliseconds of silence. The passive buzzer outputs a square wave via PWM (the frequency determines the pitch; the duty cycle is fixed at 512). At the end of each note, the duty cycle is reset to 0 to stop the sound. After the melody finishes, the lights stay yellow while waiting for the next clap. Set the LED brightness to `BRIGHTNESS = 60` (the same as the course program's brightness of 60), and fill all four colors at this brightness.

The clap music box links sound detection, a buzzer, and colorful lights. In this project, a sound sensor (GPIO35) detects claps, a passive buzzer (GPIO25) produces sound, and 4 6812 LEDs (GPIO26) display colors: when the raw sound value divided by 10 is greater than 70, it is recognized as a clap (with no repeated triggers within 0.5 seconds). The program prints `clap ! play music`, plays four notes in sequence at 523, 659, 784, and 1047Hz, and changes the 4 LEDs to red, green, blue, and yellow in sequence at the same time.

`sound` reads the analog value; `buzzer` uses PWM and mutes first; `np` fills with black and `write()` turns off the lights.

`NOTES` stores four pairs of “(color, frequency)”: red 523, green 659, blue 784, yellow 1047 Hz.
## Wiring Instructions

The overall idea is simple: connect the sound sensor's V to 5V in the POWER section, and connect the buzzer and light module's V to V in the DIGITAL section (5V). Connect all G pins to GND. Only the S pins are different: connect the sound sensor's S to GPIO35, which can read analog values; connect the buzzer's S to GPIO25; and connect the light module's S to GPIO26.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Sound sensor S | GPIO35 | Analog input pin. ESP32 GPIO35 can only be used as an input, not an output, so it is just right for connecting the signal |
| Sound sensor V | 5V in the POWER section | Connect to 5V (5V) in the POWER section as shown in the wiring diagram |
| Sound sensor G | GND | A common ground is required; otherwise, the readings will jump around |
| Passive buzzer S | GPIO25 | Outputs a square wave; the program uses `buzzer.freq()` to change the frequency |
| Passive buzzer V | V | Power supply (V pin in the DIGITAL section) |
| Passive buzzer G | GND | Common ground |
| 6812 RGB module S | GPIO26 | Single-wire data pin; one wire transmits the color data |
| 6812 RGB module V | V | Power supply (V pin in the DIGITAL section) |
| 6812 RGB module G | GND | Common ground |

⚠️ Three things to note: First, GPIO34 is an input-only pin. Never connect the buzzer or light's data pin to it, or they will not make a sound or light up no matter how you write the program. Second, the sound sensor module usually has a small blue potentiometer for adjusting sensitivity. Don't turn it yet; just leave it in the middle position. Third, after connecting the wires, gently tug each one by hand to make sure it is firmly inserted and none are loose. Then connect the USB cable to power the board.

![Wiring diagram](../media/p38_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p38_flowchart.png)

**Flow summary**: After initialising the peripherals it enters an infinite loop: every 30 ms it reads the sound ADC; when 'raw // 10 > 70 (i.e. > 700)' AND 'more than 500 ms since the last clap' both hold, it records the time and walks the four (color, frequency) pairs, lighting the LED and sounding the buzzer 150 ms on / 150 ms off per beat.

## Example Program
This program detects claps (sound sensor GPIO35): when you clap, it prints clap ! play music, the buzzer (GPIO25) plays 4 notes, and the 4 6812 LEDs (GPIO26) turn red, green, blue, and yellow in sequence. It does not trigger again within 0.5 seconds.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: clap_music_box
# Function: A clap plays a four-note tune and flashes the 6812 RGB LEDs
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC, PWM
import neopixel
import time

SOUND_PIN = 35
BUZZER_PIN = 25
RGB_PIN = 26
RGB_COUNT = 4
BRIGHTNESS = 60            # same as KidsBlock brightness 60 (0~255)

sound = ADC(Pin(SOUND_PIN))
sound.atten(ADC.ATTN_11DB)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)
np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
np.fill((0, 0, 0))
np.write()

NOTES = (
    ((BRIGHTNESS, 0, 0), 523),
    ((0, BRIGHTNESS, 0), 659),
    ((0, 0, BRIGHTNESS), 784),
    ((BRIGHTNESS, BRIGHTNESS, 0), 1047),
)

last_clap = time.ticks_ms()
print("clap down hand try !")
while True:
    raw = sound.read()
    now = time.ticks_ms()
    if raw // 10 > 70 and time.ticks_diff(now, last_clap) > 500:
        last_clap = now
        print("clap ! play music")
        for color, freq in NOTES:
            np.fill(color)
            np.write()
            buzzer.freq(freq)
            buzzer.duty(512)
            time.sleep_ms(150)
            buzzer.duty(0)              # 150ms sound + 150ms rest, same as KidsBlock
            time.sleep_ms(150)
        buzzer.duty(0)
    time.sleep_ms(30)
```

## Code Explanation





This program detects claps (sound sensor GPIO35): when you clap, the buzzer (GPIO25) plays 4 notes, and the 4 6812 LEDs (GPIO26) turn red, green, blue, and yellow in sequence. It does not trigger again within 0.5 seconds.

**1. Import the Modules and Initialize the Sound Sensor, Buzzer, and LEDs**

```python
from machine import Pin, ADC, PWM
import neopixel
import time

SOUND_PIN = 35
BUZZER_PIN = 25
RGB_PIN = 26
RGB_COUNT = 4
BRIGHTNESS = 60            # same as KidsBlock brightness 60 (0~255)

sound = ADC(Pin(SOUND_PIN))
sound.atten(ADC.ATTN_11DB)
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty(0)
np = neopixel.NeoPixel(Pin(RGB_PIN), RGB_COUNT)
np.fill((0, 0, 0))
np.write()
```

*   `SOUND_PIN/BUZZER_PIN/RGB_PIN = 35/25/26` connects the sound sensor, buzzer, and LEDs; `RGB_COUNT = 4`, `BRIGHTNESS = 60` limit the brightness.
*   `sound` reads the analog value; `buzzer` uses PWM and mutes the buzzer first; `np` fills with black and `write()` turns off the LEDs.

**2. Note-and-Color Table and Clap Timing Start Point**

```python
NOTES = (
    ((BRIGHTNESS, 0, 0), 523),
    ((0, BRIGHTNESS, 0), 659),
    ((0, 0, BRIGHTNESS), 784),
    ((BRIGHTNESS, BRIGHTNESS, 0), 1047),
)

last_clap = time.ticks_ms()
print("clap down hand try !")
```

*   `NOTES` stores four pairs of “(color, frequency)”: red 523, green 659, blue 784, yellow 1047Hz.
*   `last_clap` records the time of the last clap, working with a 500ms interval to prevent repeated triggering.

**3. Main Loop: Clap to Trigger a Four-Note Melody and Colorful Lights**

```python
while True:
    raw = sound.read()
    now = time.ticks_ms()
    if raw // 10 > 70 and time.ticks_diff(now, last_clap) > 500:
        last_clap = now
        print("clap ! play music")
        for color, freq in NOTES:
            np.fill(color)
            np.write()
            buzzer.freq(freq)
            buzzer.duty(512)
            time.sleep_ms(150)
            buzzer.duty(0)              # 150ms sound + 150ms rest, same as KidsBlock
            time.sleep_ms(150)
        buzzer.duty(0)
    time.sleep_ms(30)
```

*   Read the sound value `raw` and time `now` every 30ms.
*   Only treat it as a clap if `raw // 10 > 70` and more than 500ms have elapsed since the previous clap; print `clap ! play music`.
*   Iterate through `NOTES`: fill the LEDs with the corresponding color and refresh them; the buzzer sounds according to `freq` for 150ms, then stays silent for 150ms; stop the sound when the melody is finished.
*   `time.sleep_ms(30)`: sample once every 30ms.

## Experiment Results
![Experiment Results](../media/p38_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. When it is quiet, the LEDs are off (the LEDs are not filled when power is first turned on; they turn red/green/blue/yellow only after a clap), and the buzzer does not sound.
2. At startup, `clap down hand try !` is printed first; clap once toward the sound sensor, and the serial port prints one line of `clap ! play music`.
3. At the same time, the buzzer plays four notes that gradually rise in pitch (523, 659, 784, 1047 Hz), and the LEDs change to red, green, blue, and yellow in sequence with each note.
4. When the melody finishes, the buzzer stops sounding and the LEDs remain yellow, waiting for the next clap (when triggered again, it starts from red; repeated claps within 0.5 seconds will not trigger it again).

Clap once → a melody plays + the LEDs light up in sequence. This coordinated behavior should happen reliably. If clapping does not trigger a response, first open the serial monitor and check whether the readings change—if they do not, there is a sensor or wiring problem; if they change but nothing happens, the threshold is set too high.

> The clap prompt `clap ! play music` is printed in the Shell at the bottom of Thonny to confirm that triggering succeeded.

![Thonny Serial Output](../media/p38_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: Clapping gets no response at all, and the serial port does not print `clap ! play music`**
Cause: First, the threshold `raw // 10 > 70` is higher than the actual sound peak; second, the interval between two claps is less than 0.5 seconds, so they are treated as one clap.
Solution: Move closer to the sensor and clap firmly, leaving more than half a second between claps; if there is still no response, first check that the sound sensor's S pin is connected to GPIO35.

**Problem: The buzzer does not sound; you can only hear a very faint “click,” or the sound is hoarse and intermittent**
Cause: The most common issue is confusing “passive” and “active” buzzers—if the buzzer connected is an active buzzer.
Solution: First, make sure you are using the passive buzzer module for this project.

**Problem: The 6812 LEDs do not light up, only show white light, or the module becomes noticeably hot after power is turned on**
Cause: If the LEDs do not light up, the data wire is most likely plugged into the wrong pin.
Solution: **Always unplug the USB cable before changing any wiring.**

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
