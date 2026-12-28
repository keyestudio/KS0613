# Project 48: Receiving Flame and Light Sensor Data via Bluetooth

## Overview

This project uses Bluetooth to communicate with an ESP32 PLUS development board connected to a flame sensor and a photoresistor module. The receiving end gets one line every 500ms: `F:flame value,L:light value`. Bluetooth device name: **ESP32_BT_SENSOR**.

## Required Components

**Do not plug in the USB cable yet**. Connect everything, check it against the table, and then power on.

| ![Development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![Flame sensor](../media/KS6020.jpg) | ![Photoresistor module](../media/KS6026.jpg) |
| :---: | :---: |
| Flame sensor ×1 | Photoresistor module ×1 |

**Component description**: The controller is an ESP32 PLUS development board; the flame sensor and photoresistor each use one analog input wire, for a total of 6 wires.

## How It Works

![Flame sensor pin diagram](../media/KS6020_pinout.png)

![Photoresistor Module Pin Diagram](../media/KS6026_pinout.png)

- **Flame sensor (analog output AO)**: The stronger the flame's infrared radiation, the lower the AO voltage and the smaller the converted `F`; when there is no flame, `F` is close to 1023.
- **Photoresistor module (analog output S)**: The stronger the light, the higher the output and the larger `L`; covering the photosensitive surface causes `L` to decrease.
- **Bluetooth**: Use a BLE UART app that supports Nordic UART Service (NUS); the development board sends `F:<flame>,L:<light>` every 500 ms.

This project uses Bluetooth to communicate with an ESP32 PLUS development board connected to a flame sensor and a photoresistor module. The receiving end gets one line every 500ms: `F:flame value,L:light value`. Bluetooth device name: **ESP32_BT_SENSOR**.

In the program, the flame sensor (GPIO35) and photoresistor (GPIO34) are read every 0.5 seconds, converted, and printed to the Shell; when a phone connects via BLE UART, the `F:flame,L:light` string is sent simultaneously.

Import ADC, Pin: read analog values; control pin levels.

`flame` (GPIO35) and `light` (GPIO34) are both set as analog inputs, and their measurement range is extended to approximately 0~3.3V.

Combine them into one line: `F:Flame,L:Light`; `print(msg, end="")` does not add an extra newline when outputting to the Shell.

The flame sensor detects flames using an infrared receiving tube. Its analog voltage changes when a flame is nearby; the direction of increase or decrease should be verified through actual measurements. Before use, record readings for both no-flame and flame conditions. The resistance of the photoresistor decreases when exposed to light, and the voltage after voltage division changes with the illumination. The ADC quantizes the two voltages to 0–4095. BLE UART sends text line by line; the newline setting on the phone must match the program, or multiple data entries may run together on one line. `ble_uart.py` automatically starts advertising again after disconnection; scan again on the phone for `ESP32_BT_SENSOR` to restore the connection. If the board still has an older driver version that does not start advertising again after disconnection, rerun the program or restart the development board to resume advertising.
## Wiring Instructions

Disconnect the power before wiring. The flame sensor and photoresistor must be connected to different analog pins; they cannot share the same wire.

| Component Pin | Main Control Board GPIO / Power | Description |
| --- | --- | --- |
| Flame sensor AO (analog output, blue wire in the diagram) | GPIO35 | Analog input; reading is high when there is no flame and decreases when a flame approaches; do not connect the board's D0 digital output |
| Flame sensor V | 3V3 on the POWER header | Connect to 3.3V as shown in the wiring diagram |
| Flame sensor G | GND | Common ground |
| Photoresistor module S | GPIO34 | ADC1 analog input |
| Photoresistor module V | V on the ANALOG header (3.3V) | Connect to 3.3V as shown in the wiring diagram |
| Photoresistor module G | GND | Common ground |

Common mistakes: Do not reverse V/G; do not connect the signal wire to the positive power terminal; always disconnect the power before wiring or changing wires.

![Wiring diagram](../media/p48_wiring.png)

The figure shows the wiring arrangement. When wiring, follow the labels printed on the modules and the wiring table in this document.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p48_flowchart.png)

**Flow summary**: After creating the BLE UART on boot it enters an infinite loop: every 500 ms it scales the flame and light ADC channels to 10-bit and 9-bit values, formats 'F:...,L:...' and prints it to Serial; only when a phone is connected over Bluetooth is the same text sent over BLE.

## Example Program

> Before running, upload `lib/ble_uart.py` to the root directory of the development board; if you don't know how to upload it, see [MicroPython Tutorial 1.8: Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

```python
# File name: ble_sensor_data
# Function: Phone BLE UART receives flame and photoresistor values
# Compiling IDE: MicroPython (ESP32)
# Upload lib/ble_uart.py to the board first
from machine import ADC, Pin
from ble_uart import BLEUART
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)
light = ADC(Pin(34))
light.atten(ADC.ATTN_11DB)

ble = BLEUART("ESP32_BT_SENSOR")
print("Bluetooth sensor ready. Pair as ESP32_BT_SENSOR")
print("Waiting for BLE UART connection...")

while True:
    f = flame.read() * 1023 // 4095
    l = light.read() * 512 // 8190
    msg = "F:%d,L:%d\n" % (f, l)
    print(msg, end="")
    if ble.connected():
        ble.send(msg)
    time.sleep_ms(500)
```

## Code Explanation





This program reads the flame sensor (GPIO35) and photoresistor (GPIO34) every 0.5 seconds, converts the readings, and prints them to the Shell. When a phone connects to BLE UART, it also sends the string F:Flame,L:Light.

**1. Initialize the two ADCs and BLE UART**

```python
from machine import ADC, Pin
from ble_uart import BLEUART
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)
light = ADC(Pin(34))
light.atten(ADC.ATTN_11DB)

ble = BLEUART("ESP32_BT_SENSOR")
print("Bluetooth sensor ready. Pair as ESP32_BT_SENSOR")
print("Waiting for BLE UART connection...")
```

*   Import ADC and Pin: read analog values and control pin levels.
*   Import the BLEUART library for BLE serial communication between the phone and the development board (upload lib/ble_uart.py first).
*   Import the time module for delays and timing.
*   Set `flame` (GPIO35) and `light` (GPIO34) as analog inputs and extend the range to approximately 0~3.3V.
*   Start the BLE UART service with the device name `ESP32_BT_SENSOR`; the serial console first prints the device name and a prompt to wait for a connection.

**2. Main loop: convert the readings and send or print them**

```python
while True:
    f = flame.read() * 1023 // 4095
    l = light.read() * 512 // 8190
    msg = "F:%d,L:%d\n" % (f, l)
    print(msg, end="")
    if ble.connected():
        ble.send(msg)
    time.sleep_ms(500)
```

*   Convert the flame reading from 0~4095 to 0~1023 to get `f`, and convert the light reading to 0~256 according to `raw × 512 ÷ 8190` to get `l`.
*   Combine them into one line, `F:flame,L:light`; `print(msg, end="")` does not add an extra newline when outputting to the Shell.
*   When the phone is connected over BLE, `ble.send(msg)` sends the same line of data to it; `time.sleep_ms(500)` controls sending once every 0.5 seconds.

## Phone App and Connection Steps (BLE UART)

Use **Serial Bluetooth Terminal** on the phone (an Android app; search for its name in your phone's app store to download it; its icon is a blue Bluetooth plug). This lesson's program uses **BLE UART (NUS)**, not classic Bluetooth SPP: on the Devices page, you must switch to the **Bluetooth LE** tab; if you remain on the **Bluetooth Classic** tab, an error `Connection failed: read failed, socket might closed or timeout` will appear. You can also use BLE tools that support NUS, such as nRF Connect; there is no need to pair in the phone's system settings beforehand.

1. Power on the ESP32 PLUS development board, turn on Bluetooth on your phone, then open Serial Bluetooth Terminal and confirm that the Shell first prints `Bluetooth sensor ready. Pair as ESP32_BT_SENSOR`.
2. Tap the **☰** menu button in the upper-left corner of the screen.

   ![Tap the menu button in the upper-left corner](../media/bt_app_01_open_menu.png)

3. In the pop-up side menu, tap **Devices**.

   ![Select Devices from the menu](../media/bt_app_02_devices.png)

4. On the Devices page, tap the **Bluetooth LE** tab, then **SCAN** in the upper-right corner, and then tap `ESP32_BT_SENSOR` in the list (the device name is sent in the advertising packet). The device with a green vertical bar and `(paired)` and MAC address `8C:AA:B5:3D:E2` shown below it is the connected device. If multiple boards run the same program, they will have the same name; distinguish them by MAC address. Try connecting to them one by one; the one that receives `F:...,L:...` data is your board. The app connects and subscribes to notifications automatically using the preset Nordic UART configuration; if using nRF Connect, you need to find the `6E400001-...` service manually and enable **Notify** for the TX characteristic `6E400003-...`.

   ![Select ESP32_BT_SENSOR in the Bluetooth LE list](../media/bt_app_03_device_list.png)

5. After the connection succeeds, return to the **Terminal** page. The terminal first displays `Connecting to ESP32_BT_SENSOR ...`, `Connected`, and then receives a line of `F:xxx,L:xxx` every 500 ms, indicating that the software and development board are communicating normally.

   ![Flame and light data received on the phone](../media/p48_app.png)

   *Figure: Serial Bluetooth Terminal screen (changes in readings when a lighter is brought close and when light is blocked)*

## Experiment Results
![Experiment results](../media/p48_result.gif)

*Figure: Actual behavior while the program is running (animated)*


1. After connecting to BLE UART and enabling Notify, the app displays `F:xxx,L:xxx`, refreshing every 500 ms (in the actual test, when there was no flame and the area was relatively bright, the phone showed `F:1023,L:180`, while the Shell showed `F:1023,L:62`, etc.).
2. Bring a lighter close to the flame sensor (be careful): `F` value becomes noticeably **smaller** (in actual tests, it dropped from 1023 to 0, 3, 6, 31, etc.); move it away and it returns to 1023. `F` The higher the value, the weaker the flame. Do not treat 1023 as the strongest flame.
3. Cover the photoresistor with your hand: `L` value **decreases** noticeably (in actual tests, it dropped from around 180 to 47–59, etc.); move your hand away and it rises again (for example, to 183 or 196).

![Thonny serial output](../media/p48_serial.png)

*Figure: Serial output measured in the Thonny Shell window*
## Common Problems and Safety Tips

**Problem: Cannot find or connect to ESP32_BT_SENSOR**
Cause: Serial Bluetooth Terminal is on the Bluetooth Classic tab (Classic uses SPP, and connecting to BLE will report `read failed, socket might closed or timeout`), or the board is not powered on or the program is not running
Solution: On the Devices page, switch to the **Bluetooth LE** tab and search again; confirm that the Shell has printed `Bluetooth sensor ready`.

**Problem: Connected, but the app does not receive data**
Cause: NUS TX characteristic notifications have not been subscribed to, or the app is not a BLE UART (NUS) type
Solution: Serial Bluetooth Terminal subscribes automatically; when using nRF Connect, enable Notify on `6E400003-...`.

**Issue: After disconnecting, scanning again cannot find ESP32_BT_SENSOR**
Reason: `ble_uart.py` on the development board is an old version and does not advertise again after disconnection (the new driver automatically advertises again in the disconnection callback).
Solution: Upload the latest version of `lib/ble_uart.py` again and rerun the main program; if you have not replaced the driver yet, rerun the program or restart the development board to resume advertising, then scan and connect.

**Issue: The value does not change**
Reason: The S pin is connected incorrectly, there is no common ground, or the power supply is incorrect.
Solution: Check S/V/G against the table. The flame sensor and photoresistor must be connected to different analog pins.

Safety note: Do not short the signal pin to the power supply while powered on; take care with fire when testing with a lighter, and do not hold the flame close to the sensor for a long time. Always disconnect the power before wiring or changing wires.
