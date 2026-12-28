# Project 49: Bluetooth Control of a Servo and Vibration Motor

## Overview

This project uses Bluetooth to communicate with an ESP32 PLUS development board connected to a 9G servo and a vibration motor module. The host computer sends single-character commands to control the 9G servo and vibration motor. Bluetooth device name: **ESP32_BT_CTRL**.

## Required Components

**Do not plug in the USB cable yet**. Connect everything, check it against the table, and then power on.

| ![Development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![9G Servo](../media/67800230.jpg) | ![Vibration Motor Module](../media/KS6044.jpg) |
| :---: | :---: |
| 9G servo ×1 | Vibration motor module ×1 |

**Component Notes**: The controller is an ESP32 PLUS development board; the servo and vibration motor each use one signal wire, for a total of 6 wires; the servo requires a 5V power supply.

## How It Works

![9G Servo](../media/67800230.jpg)

![Vibration Motor Module Pinout](../media/KS6044_pinout.png)

- **9G servo**: 50Hz PWM; 0°/90°/180° correspond to different pulse widths.
- **Vibration motor module**: Vibrates when the GPIO output is HIGH; stops when the output is LOW.
- **Bluetooth**: The app sends single-character commands: `a`=0°, `b`=90°, `c`=180°, `d`=vibration on, `e`=vibration off, `s`=turn off vibration and return the servo to 90°.

This project uses Bluetooth to communicate with an ESP32 PLUS development board connected to a 9G servo and a vibration motor module. The host computer sends single-character commands to control the 9G servo and vibration motor. Bluetooth device name: **ESP32_BT_CTRL**.

In the program, BLE UART receives single-character commands from the phone: a/b/c set the 9G servo (GPIO13) to 0/90/180 degrees, d/e switch the vibration motor (GPIO25) on/off, and s resets both.

Import Pin, PWM: control pin levels; output PWM signals.

`servo`: GPIO13 outputs 50Hz PWM to drive the 9G servo; `vib`: GPIO25 outputs HIGH/LOW levels to control the vibration motor.

`set_angle(angle)` maps 0~180 degrees to a duty cycle of 25~128 (pulse width of 0.5~2.5ms).

BLE UART sends and receives byte streams using the Nordic UART Service. Each time the user presses a key on the phone, it sends one character, and the program executes the corresponding branch based on that character, without needing to parse complex frames. The 9G servo receives 50Hz PWM; a pulse width of approximately 0.5–2.5 milliseconds corresponds to 0–180 degrees. An internal potentiometer provides feedback to form a closed loop, so the servo continues to hold its angle after the command ends. The vibration motor produces vibrations by rotating an eccentric weight, and the onboard driver transistor handles the operating current. The reset command uses the same channel, making it easy to return to the home position with one tap. The duty cycle is calculated based on 50Hz and a 20-millisecond period: 0.5 milliseconds is approximately 2.5%, and 2.5 milliseconds is approximately 12.5%. If the angle exceeds 0–180 degrees, the servo will reach its mechanical stop and the current will increase, so the command range should be limited.
## Wiring Instructions

Disconnect the power before wiring. The servo is powered by 5V, while its signal pin uses a 3.3V level; the vibration motor and the development board must share a common ground.

| Component Pin | Main Control Board GPIO / Power | Description |
| --- | --- | --- |
| Servo orange wire (S) | GPIO13 | PWM 50Hz |
| Servo red wire (V) | V | 5V power supply (DIGITAL area V (5V)) |
| Servo brown wire (G) | GND | Common ground |
| Vibration motor S | GPIO25 | Digital output |
| Vibration motor V | V | 5V power supply (DIGITAL section V (5V)) |
| Vibration motor G | GND | Common ground |

Common mistakes: Do not reverse V/G; do not connect the signal wire to the positive power terminal; always disconnect the power before wiring or changing wires.

![Wiring diagram](../media/p49_wiring.png)

The figure shows the wiring arrangement. When wiring, follow the labels printed on the modules and the wiring table in this document.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p49_flowchart.png)

**Flow summary**: On boot it homes first (vibration off, servo 90 deg) and registers the BLE receive and disconnect callbacks; the main loop just idles 100 ms at a time, while the real actions come from on_receive looking up the single-character command: a/b/c set three servo angles, d/e switch vibration, s resets everything; on_disconnect turns vibration off when the last central disconnects, while the servo holds its last angle.

## Example Program

> Before running, upload `lib/ble_uart.py` to the root directory of the development board; if you don't know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

```python
# File name: ble_actuator_control
# Function: Phone BLE UART controls 9G servo and vibration motor
# Compiling IDE: MicroPython (ESP32)
# Upload lib/ble_uart.py to the board first
# Commands: a=0deg b=90deg c=180deg d=vibration ON e=vibration OFF s=stop all
from machine import Pin, PWM
from ble_uart import BLEUART
import time

servo = PWM(Pin(13), freq=50)
vib = Pin(25, Pin.OUT)

def set_angle(angle):
    servo.duty(25 + angle * 103 // 180)

def stop_all():
    vib.value(0)
    set_angle(90)

ble = BLEUART("ESP32_BT_CTRL")

def on_receive(data):
    cmd = data.decode().strip()
    print("CMD:", cmd)
    if cmd == "a":
        set_angle(0)
    elif cmd == "b":
        set_angle(90)
    elif cmd == "c":
        set_angle(180)
    elif cmd == "d":
        vib.value(1)
    elif cmd == "e":
        vib.value(0)
    elif cmd == "s":
        stop_all()

def on_disconnect():
    # Last central disconnected: vibration must not stay on; servo keeps its last angle
    vib.value(0)
    print("BLE disconnected: vibration off, servo holds last angle")

ble.on_receive(on_receive)
ble.on_disconnect(on_disconnect)
stop_all()
print("Waiting for BLE UART commands...")

while True:
    time.sleep_ms(100)
```

## Code Explanation





This program receives single-character commands from a phone via BLE UART: a/b/c set the 9G servo (GPIO13) to 0/90/180 degrees, d/e turn the vibration motor (GPIO25) on/off, and s resets both.

**1. Initialize 50Hz servo PWM and motor pin**

```python
from machine import Pin, PWM
from ble_uart import BLEUART
import time

servo = PWM(Pin(13), freq=50)
vib = Pin(25, Pin.OUT)
```

*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Import the BLEUART library for BLE serial communication between the phone and the development board (upload lib/ble_uart.py first).
*   Import the time module for delays and timing.
*   `servo`: GPIO13 outputs 50Hz PWM to drive the 9G servo; `vib`: GPIO25 outputs a HIGH/LOW level to control the vibration motor.

**2. `set_angle()`: Convert angle to servo duty cycle**

```python
def set_angle(angle):
    servo.duty(25 + angle * 103 // 180)
```

*   `set_angle(angle)` maps 0~180 degrees to a duty cycle of 25~128 (0.5~2.5ms pulse width).

**3. `stop_all()`: Reset the motor and servo, and start BLE UART**

```python
def stop_all():
    vib.value(0)
    set_angle(90)

ble = BLEUART("ESP32_BT_CTRL")
```

*   `stop_all()` turns off the vibration motor and returns the servo to the 90-degree center position.
*   Advertises the BLE UART service under the device name `ESP32_BT_CTRL`; `on_receive(data)` decodes received bytes and removes whitespace before dispatching them by single character: `a/b/c` sets 0/90/180 degrees, `d/e` turns vibration on/off, and `s` calls `stop_all()`.

**4. Receive callback: Control actuators using single-character commands**

```python
def on_receive(data):
    cmd = data.decode().strip()
    print("CMD:", cmd)
    if cmd == "a":
        set_angle(0)
    elif cmd == "b":
        set_angle(90)
    elif cmd == "c":
        set_angle(180)
    elif cmd == "d":
        vib.value(1)
    elif cmd == "e":
        vib.value(0)
    elif cmd == "s":
        stop_all()

def on_disconnect():
    # Last central disconnected: vibration must not stay on; servo keeps its last angle
    vib.value(0)
    print("BLE disconnected: vibration off, servo holds last angle")

ble.on_receive(on_receive)
ble.on_disconnect(on_disconnect)
stop_all()
print("Waiting for BLE UART commands...")
```

*   Registers receive and disconnect callbacks, first `stop_all()` returns the servo to its home position and prints a waiting message; the main loop only `time.sleep_ms(100)` keeps running, while commands are handled asynchronously by the callback.
*   When the last BLE connection is disconnected, `on_disconnect()` executes `vib.value(0)` to turn off the vibration motor, preventing it from vibrating continuously when unattended; the servo holds its last angle using its internal closed-loop control and is not forced back to center. After reconnecting, you can directly send `a/b/c` or `s` to adjust it.

**5. Main loop: Wait for commands**

```python
while True:
    time.sleep_ms(100)
```

## Experiment Results
![Experiment results](../media/p49_result.gif)

*Figure: Actual behavior while the program is running (animated)*


1. After connecting, tap `a/b/c` and the servo turns to 0°/90°/180° respectively.
2. Tap `d` to start the vibration motor, and tap `e` to stop it.
3. Tap `s` to turn off the vibration motor and return the servo to 90°.
4. The development board Shell prints `CMD: a`, `CMD: b`, `CMD: c`, `CMD: d`, and `CMD: s` at the same time.
5. After disconnecting the BLE connection, the vibration motor stops automatically and the Shell prints `BLE disconnected: vibration off, servo holds last angle`; the servo holds its last angle.

![Thonny serial output](../media/p49_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Phone App and Connection Steps (BLE UART)

On the phone, use **Serial Bluetooth Terminal** (an Android app; search for its name in your phone's app store to download it. Its icon is a blue Bluetooth plug). The program in this lesson uses **BLE UART (NUS)**, not classic Bluetooth SPP: on the Devices page, you must switch to the **Bluetooth LE** tab. If you stay on the **Bluetooth Classic** tab, the device won't be found or an error `Connection failed: read failed, socket might closed or timeout` will be reported. You can also use an NUS-compatible BLE tool such as nRF Connect; you do not need to pair in the phone's system settings beforehand.

1. Power on the ESP32 PLUS development board, turn on Bluetooth on your phone, and open Serial Bluetooth Terminal. Confirm that the Shell first prints `Waiting for BLE UART commands...`.
2. Tap the **☰** menu button in the upper-left corner of the screen.

   ![Tap the menu button in the upper-left corner](../media/bt_app_01_open_menu.png)

3. In the pop-up side menu, tap **Devices**.

   ![Select Devices from the menu](../media/bt_app_02_devices.png)

4. On the Devices page, tap the **Bluetooth LE** tab, then **SCAN** in the upper-right corner, and then tap `ESP32_BT_CTRL` in the list (the device name is sent in the advertising packet). The device shown with a green vertical bar and `(paired)` and MAC address `8C:8C:29:BF:A2:2E` below it is connected. The app lists all devices it has found: after flashing Project 49, the device is named `ESP32_BT_CTRL`; after flashing Project 48, it is named `ESP32_BT_SENSOR`. Distinguish them by name and MAC address; **for this project, make sure you select `ESP32_BT_CTRL`**. The app connects automatically using its preset Nordic UART configuration and writes commands to the RX characteristic. If using nRF Connect, you need to find the `6E400001-...` service manually and write a single lowercase command to the RX characteristic `6E400002-...` (this project only sends and does not receive, so there is no need to enable **Notify** on the TX characteristic `6E400003-...`).

   ![Select ESP32_BT_CTRL in the Bluetooth LE list](../media/bt_app_03_device_list_ctrl.png)

5. After a successful connection, return to the **Terminal** page. The terminal first displays `Connecting to ESP32_BT_CTRL ...` and `Connected`, and you can then send commands in the input box at the bottom.
6. Send commands: Enter a single lowercase letter in the input box at the bottom (for example, `a`), then tap **➤** in the lower-right corner to send it. The terminal echoes the character, while the development board performs the corresponding action and the Shell prints `CMD:` followed by the letter. The photo shows `a`, `b`, `c`, `d`, and `s` being sent in sequence. Send only one letter at a time (see “How It Works” for the meaning of each letter); the program uses `strip()` to remove leading and trailing whitespace, so spaces or line breaks automatically appended by the app do not affect recognition.

   ![Send control commands from the phone](../media/p49_app.png)

   *Figure: Serial Bluetooth Terminal screen—displays `Connecting to ESP32_BT_CTRL ...` and `Connected`, then sends commands such as a, b, c, d, and s in sequence*

## Common Problems and Safety Tips

**Problem: Bluetooth connects, but commands have no effect**
Cause: Not connected to `ESP32_BT_CTRL`, the command was not written to the NUS RX characteristic (`6E400002-...`), or the written command was not a single lowercase a/b/c/d/e/s.
Solution: Confirm that you are connected to `ESP32_BT_CTRL`; under the Bluetooth LE tab, write a single lowercase letter a/b/c/d/e/s to the RX characteristic `6E400002-...` (the program uses `strip()` to remove leading and trailing whitespace, so spaces/line breaks do not matter). When using nRF Connect, use Write rather than enabling Notify on TX. Check whether the Thonny Shell prints `CMD:` followed by the letter to determine whether the command arrived. If the log appears but there is still no action, check the wiring and power supply.

**Problem: Servo jitters or does not turn**
Cause: Insufficient power, incorrect signal pin, or no common ground
Solution: Power the servo from 5V, connect the signal wires as shown in the table, and ensure all modules share a common ground.

**Problem: The vibration motor does not spin**
Reason: The S pin is connected incorrectly, or V/G are reversed
Solution: Check that S→GPIO25, V→V in the DIGITAL area (5V), and G→GND.

Safety note: Do not short the signal pin to the power supply after powering on; keep foreign objects out of the servo's rotation range; for extended operation, an external power supply for the mainboard is recommended.
