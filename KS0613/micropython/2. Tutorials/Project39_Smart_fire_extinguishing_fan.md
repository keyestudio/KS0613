# Project 39: Smart Fire-Extinguishing Fan

## Overview

A smart fire-extinguishing fan in the kitchen can automatically detect flames and blow them out. This project uses a flame sensor (GPIO35) to detect flames, a 130 motor module (IN+ connected to GPIO13 and kept LOW to set the direction; IN- connected to GPIO14 and outputting PWM to control the speed) to drive the fan, and an RGB module (R/G/B connected to GPIO17/25/26) to display the status: when the raw flame reading is below 500, the fan runs at full speed and the RGB turns red to give an alarm; otherwise, the fan stops and the RGB glows dim green in standby. The serial port simultaneously prints the flame reading, voltage, and status text.

## Required Components

Before you start, clear your desk and leave out only the items needed for this project. The ESP32 PLUS development board, these modules, jumper wires, and the Type-C USB cable have all been used in previous lessons. This project **combines them into a small system that can make decisions and act on its own**, so the components will not be introduced one by one; we will go straight to the wiring and programming.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×11 | Type-C USB cable ×1 |
| ![Flame Sensor Module](../media/KS6020.jpg) | ![130 Motor Module](../media/KS6038.jpg) | ![RGB Module](../media/KS6074.jpg) |
| Flame sensor module ×1 | 130 motor module ×1 | RGB module ×1 |

**Component Description**: The development board is an ESP32 PLUS development board. This project mainly uses a flame sensor module, a 130 motor module, and an RGB module. For extended operation, we recommend adding an external power supply and connecting it to the development board.

To make it easy to see at a glance which wires connect to power and which connect to signals, here is a quick reference for the interfaces of the three modules (use the silkscreen markings on your actual modules as the reference):

| Module | Power | Signal / Interface Type | Pin Labels |
|---|---|---|---|
| Flame sensor | V | Analog voltage output; the closer the flame, the more noticeably the voltage changes (sensitive to 760–1100nm infrared) | S / V / G |
| 130 motor module | 3.3V (or the board's 5V header) | H-bridge: IN- for PWM speed control, IN+ for setting direction, 490Hz | IN+ / IN- / V / G |
| RGB module | No separate power pin required | Three PWM channels separately control red, green, and blue brightness | R / G / B / common terminal |

> A flame sensor is a “semi-quantitative” device: it does not tell you “what the temperature is”; it only tells you whether infrared light is present and whether it is strong or weak. So this project uses “threshold-based” detection rather than treating the readings directly as temperature.

## How It Works

![Flame sensor principle](../media/KS6020.gif)

![130 motor module principle](../media/KS6038.gif)

The program reads the raw flame sensor value every 50 milliseconds and prints `Flame: value voltage: x.xx`.

The condition is `raw < 500`: a reading below 500 indicates a flame, so the program immediately enters alarm mode—the 130 motor fan runs at full speed (PWM 255), the RGB module's red light turns on at full brightness (R=255, G=0, B=0), `detect flame -> fan ON, Red LED alarm` is printed, and the program waits for 200 milliseconds.

A reading greater than or equal to 500 indicates that it is safe: the fan stops (PWM 0), the RGB green light waits at a brightness of PWM 60, and `safe -> fan stop, Green LED standby` is printed.

All three PWM channels and the fan use 490 Hz, with 0~255 converted to duty. The 130 motor has a built-in H-bridge: IN+ (GPIO13) is held low to set the forward direction, and IN- (GPIO14) uses PWM for speed control. When the duty cycle is 0, both pins are low and the fan stops.

A smart fire-extinguishing fan in the kitchen can automatically detect flames and blow them out. This project uses a flame sensor (GPIO35) to detect flames, a 130 motor module (IN+ connected to GPIO13 and kept LOW to set the direction; IN- connected to GPIO14 and outputting PWM to control the speed) to drive the fan, and an RGB module (R/G/B connected to GPIO17/25/26) to display the status: when the raw flame reading is below 500, the fan runs at full speed and the RGB turns red to give an alarm; otherwise, the fan stops and the RGB glows dim green in standby. The serial port simultaneously prints the flame reading, voltage, and status text.

Flame detected → red light + fan running; no flame → green light + fan stopped. This switching is stable. If it keeps triggering, the threshold is probably set too high or ambient light is interfering; if it never triggers, raise the threshold a little.

> The flame readings and fan status are printed in the Shell at the bottom of Thonny, where you can compare them with the RGB light color.

In the program, the flame sensor (GPIO35) is read: when the reading is below 500, the fan (GPIO13) runs at full speed and the RGB light (17/25/26) signals an alarm in red; otherwise, the fan stops and the green light glows dimly in standby. The readings, voltage, and status are printed to the serial port.
## Wiring Instructions

After disconnecting the power, connect the wires according to the table below. Connect all module grounds together, connect the flame sensor's analog output to GPIO35, and connect the motor and RGB module to PWM pins.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| Flame sensor V | POWER section 5V | Connect to 5V in the POWER section as shown in the wiring diagram (5V) |
| Flame sensor G | GND | Common ground; the circuit will not work without a ground connection |
| Flame sensor A | GPIO35 | This is an analog pin that can only be used as an input, making it suitable for an output-type sensor |
| Flame sensor D | Not connected | We need specific values to determine distance; the digital pin has only two states, “present/absent,” which is not enough |
| RGB module GND | GND | Common ground |
| RGB module R | GPIO17 | Red brightness, PWM output |
| RGB module G | GPIO25 | Green brightness, PWM output |
| RGB module B | GPIO26 | Blue brightness, PWM output |
| 130 motor module IN+ | GPIO13 | Direction pin; keep it low (to blow air forward) |
| 130 motor module IN- | GPIO14 | Speed control signal, PWM output |
| 130 motor module V | V | The motor draws a high starting current; connect it to 5V for enough power (the V pin in the DIGITAL section) |
| 130 motor module G | GND | Common ground |

⚠️ Do not connect 5V to a GPIO pin; do not reverse the RGB R/G/B connections. Connect the motor's V pin to 5V. If the board restarts as soon as the fan starts, reduce the speed first.

![Wiring diagram](../media/p39_wiring.png)

The image shows an example of the actual wiring. When wiring, follow the labels printed on the module and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p39_flowchart.png)

**Flow summary**: After init the fan is stopped and the green LED stays at duty 60 in standby; every 50 ms the main loop reads the flame ADC: raw below 500 means fire -> fan at full duty, red LED full on and held 200 ms; otherwise everything returns to safe standby.

## Example Program
This program reads the flame sensor (GPIO35): when the reading is below 500, the fan (GPIO13) runs at full speed and the RGB light (17/25/26) turns red to signal an alarm; otherwise, the fan stops and the green light glows dimly in standby. The flame reading, voltage, and status are printed to the serial port.

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: fire_fan
# Function: Flame triggers the fan and a red warning
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, ADC, PWM
import time

FLAME_PIN = 35
FAN_IN_PLUS = 13
FAN_IN_MINUS = 14
R_PIN, G_PIN, B_PIN = 17, 25, 26
PWM_FREQ = 490

flame = ADC(Pin(FLAME_PIN))
flame.atten(ADC.ATTN_11DB)
fan_dir = Pin(FAN_IN_PLUS, Pin.OUT, value=0)   # IN+ low = forward blow
fan = PWM(Pin(FAN_IN_MINUS), freq=PWM_FREQ, duty=0)
red = PWM(Pin(R_PIN), freq=PWM_FREQ, duty=0)
green = PWM(Pin(G_PIN), freq=PWM_FREQ, duty=0)
blue = PWM(Pin(B_PIN), freq=PWM_FREQ, duty=0)


def pwm8(pin, value):                    # 0~255 -> 0~1023 duty
    pin.duty(value * 1023 // 255)


pwm8(fan, 0)
pwm8(red, 0)
pwm8(green, 60)                          # standby green
pwm8(blue, 0)
print("smart fire-extinguish fan start")
while True:
    raw = flame.read()
    print("Flame: {} voltage: {:.2f}".format(raw, raw * 3.3 / 4095))
    if raw < 500:
        print("detect flame -> fan ON, Red LED alarm")
        pwm8(fan, 255)
        pwm8(red, 255)
        pwm8(green, 0)
        pwm8(blue, 0)
        time.sleep_ms(200)
    else:
        print("safe -> fan stop, Green LED standby")
        pwm8(fan, 0)
        pwm8(red, 0)
        pwm8(green, 60)
        pwm8(blue, 0)
    time.sleep_ms(50)
```

## Code Explanation





This program reads the flame sensor (GPIO35): when the reading is below 500, the fan (GPIO13) runs at full speed and the RGB light (17/25/26) signals an alarm in red; otherwise, the fan stops and the green light glows dimly in standby. The reading, voltage, and status are printed to the serial port.

**1. Initialize the flame ADC, fan, and RGB light**

```python
from machine import Pin, ADC, PWM
import time

FLAME_PIN = 35
FAN_IN_PLUS = 13
FAN_IN_MINUS = 14
R_PIN, G_PIN, B_PIN = 17, 25, 26
PWM_FREQ = 490

flame = ADC(Pin(FLAME_PIN))
flame.atten(ADC.ATTN_11DB)
fan_dir = Pin(FAN_IN_PLUS, Pin.OUT, value=0)   # IN+ low = forward blow
fan = PWM(Pin(FAN_IN_MINUS), freq=PWM_FREQ, duty=0)
red = PWM(Pin(R_PIN), freq=PWM_FREQ, duty=0)
green = PWM(Pin(G_PIN), freq=PWM_FREQ, duty=0)
blue = PWM(Pin(B_PIN), freq=PWM_FREQ, duty=0)
```

*   `FLAME_PIN = 35` connects to the flame sensor; `FAN_IN_PLUS/MINUS = 13/14` controls the fan; `R/G/B_PIN = 17/25/26` connects to the RGB light; `PWM_FREQ = 490`.
*   `flame` reads the analog value; `fan_dir` (GPIO13) is pulled LOW to set the forward fan direction, and `fan` (GPIO14) and the three RGB channels use 490Hz PWM output to control the speed.

**2. `pwm8()`: Convert 0–255 to a PWM duty cycle**

```python
def pwm8(pin, value):                    # 0~255 -> 0~1023 duty
    pin.duty(value * 1023 // 255)


pwm8(fan, 0)
pwm8(red, 0)
pwm8(green, 60)                          # standby green
pwm8(blue, 0)
print("smart fire-extinguish fan start")
```

*   `pwm8()` Converts 0~255 to a 0~1023 duty cycle to control the fan and lights uniformly.
*   First turn off the fan and red and blue lights, leave the green light dimly lit at 60 for standby, and print a startup prompt.

**3. Main loop: Turn on the fan and sound the red-light alarm when a flame is detected**

```python
while True:
    raw = flame.read()
    print("Flame: {} voltage: {:.2f}".format(raw, raw * 3.3 / 4095))
    if raw < 500:
        print("detect flame -> fan ON, Red LED alarm")
        pwm8(fan, 255)
        pwm8(red, 255)
        pwm8(green, 0)
        pwm8(blue, 0)
        time.sleep_ms(200)
    else:
        print("safe -> fan stop, Green LED standby")
        pwm8(fan, 0)
        pwm8(red, 0)
        pwm8(green, 60)
        pwm8(blue, 0)
    time.sleep_ms(50)
```

*   Read the flame value `raw`, convert it to a voltage `raw * 3.3 / 4095`, and print both.
*   `raw < 500` indicates a flame: run the fan at full speed and set the red light to 255 as an alarm; turn off the other lights and wait 200ms.
*   When there is no flame, `pwm8(fan, 0)` sets both pins LOW, stopping the fan; turn off the red light and set the green light to 60 for standby.
*   `time.sleep_ms(50)`: Delay 50ms at the end of each loop.

## Experiment Results
![Experimental results](../media/p39_result.gif)

*Figure: Actual behavior while the program is running (animated)*

After the upload succeeds, you should see the following sequence:

1. Under normal conditions, the RGB LED displays green and the motor does not rotate. The serial monitor prints `Flame: 4095 voltage: 3.30` and `safe -> fan stop, Green LED standby` (the raw value is close to 4095 when there is no flame).
2. Bring a lighter flame close to the sensor. The reading drops below 500 (actual photos `Flame: 0 voltage: 0.00`, `Flame: 16 voltage: 0.01`).
3. The serial monitor prints `detect flame -> fan ON, Red LED alarm`, the RGB LED immediately turns red, and the motor starts with a “whir” and blows air.
4. Move the flame away. The reading rises to 500 or above, restoring `safe -> fan stop, Green LED standby`. The RGB LED turns green again and the motor stops.

Flame detected → red light + fan running; no flame → green light + fan stopped. This switching is stable. If it keeps triggering, the threshold is probably set too high or ambient light is interfering; if it never triggers, raise the threshold a little.

> The flame readings and fan status are printed in the Shell at the bottom of Thonny, where you can compare them with the RGB light color.

![Thonny serial output](../media/p39_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips
**Problem: The fan keeps running, or it does not run even when a flame is held right next to the sensor.**
Cause: The module's reading direction is opposite to what the program assumes, or ambient light interference keeps the reading below 500.
Solution: First, look only at the `Flame: value` printed in the serial monitor—the ambient reading should be above 600 under normal conditions and drop below 500 when a flame is nearby. If your module works in the opposite direction, change `raw < 500` to `raw > 500` (and adjust the threshold accordingly).

**Problem: The light turns on after USB is plugged in, but when the fan starts, the development board restarts, the serial connection drops, or the light becomes noticeably dimmer.**
Cause: The 130 motor draws a relatively large current when it starts.
Solution: Disconnect the motor first.

**Problem: The RGB LED has the wrong color—the red light comes on when the green light should, or all the lights stay on as soon as power is connected.**
Cause: The R, G, and B signal wires are connected in the wrong order, or the module is not common-cathode.
Solution: Disconnect the power first and check R→GPIO17, G→GPIO25, B→GPIO26. The program in this project is written for a common-cathode RGB module (HIGH turns the light on; writing 0 turns it off).

Safety note: Disconnect the power before wiring. Do not reverse the power and ground connections.
