# Project 48: Bluetooth Receives Flame and Light Sensor Data

## Overview

This project uses Bluetooth to communicate with the ESP32 PLUS development board and the flame sensor and photoresistor module. The receiving end gets one line of `flame:flame value,light:light value` every 500ms. Bluetooth device name: **ESP32_BT_SENSOR**.

## Required Components

**Do not plug in the USB cable yet**. Connect everything and check it against the table before powering on.

| ![Development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![Flame sensor](../media/KS6020.jpg) | ![Photoresistor module](../media/KS6026.jpg) |
| :---: | :---: |
| Flame sensor ×1 | Photoresistor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS development board; one analog input wire is used for each of the flame and light sensors, for a total of 6 wires.

## How It Works

![Flame sensor pin diagram](../media/KS6020_pinout.png)

![Photoresistor module pin diagram](../media/KS6026_pinout.png)

- **Flame sensor (analog output AO)**: The output **decreases** as the infrared radiation from the detected flame increases. Two states were observed in actual tests: without a flame, the raw AO value is close to full scale, and the converted `flame` label is about 1023; when a lighter is brought close, `flame` decreases significantly (observed values: 576, 467, 17, 12, 0), and returns to 1023 when the lighter is moved away. Therefore, in the serial output, **the higher the value of `flame`, the weaker the flame**; 1023 means “no flame detected,” not that the flame is strongest.
- **Photoresistor module (analog output S)**: The stronger the light, the higher the output and the larger the converted `light` label; covering the photosensitive surface causes it to decrease. Two states were observed in actual tests: in brighter conditions, `light` is about 196–203; when covered, it drops to 73, 53, 56, and 61; when uncovered, it returns to 189. Therefore, **the higher the value of `light`, the brighter it is**.
- **Bluetooth**: Install **Serial Bluetooth Terminal** on your phone and connect to the device named `ESP32_BT_SENSOR`. The development board sends one line of `flame:<flame value>,light:<light value>` every 500 ms; view it on the app’s Terminal page. Remember the directions of the two labels correctly: **the higher the value of `flame`, the weaker the flame** (1023 means no flame; a lower value means a stronger flame), and **the higher the value of `light`, the brighter it is**.

The flame sensor is sensitive to the infrared radiation from flames, and its analog value varies with distance. Measure the readings in both flame-free and flame-present conditions; the resistance of the photoresistor decreases under light, so the voltage after voltage division increases with illumination. After the ADC quantizes the two voltages, they are packaged into text at regular intervals and sent to the phone for display via the Bluetooth serial connection. Confirm that Bluetooth is connected before packaging and sending.
## Wiring Instructions

Disconnect the power before wiring. The flame and light sensors must be connected to different analog pins; they cannot share the same wire.

| Component pin | Controller board GPIO / power | Notes |
| --- | --- | --- |
| Flame sensor AO (analog output, blue wire in the diagram) | GPIO35 | Analog input; reading is high when there is no flame (`flame`≈1023) and decreases when a flame approaches; do not connect the D0 digital output on the board |
| Flame sensor V | 3V3 pin on the POWER header | Connect to 3.3V as shown in the wiring diagram |
| Flame sensor G | GND | Share a common ground |
| Photoresistor module S | GPIO34 | Analog input; the brighter it is, the higher the reading (`light` increases) |
| Photoresistor module V | V pin (3.3V) on the ANALOG area header | Connect to 3.3V as shown in the wiring diagram |
| Photoresistor module G | GND | Share a common ground |

Common mistakes: Do not reverse V/G; do not connect signal wires to the positive power terminal; always disconnect the power before connecting or changing wires.

![Wiring diagram](../media/p48_wiring.png)

The figure shows the wiring arrangement. When wiring, follow the module markings and the wiring table in this text.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p48_flowchart.png)

**Flow summary**: setup() opens Serial and a Bluetooth serial named ESP32_BT_SENSOR; every 500 ms the main loop computes flame (pin 35) = raw×1023÷4095 (0–1023) and light (pin 34) = raw×512÷8190 (0–256 at raw 4095, an approximate 8-bit scale rather than 0–511), formats 'flame:<flame>,light:<light>' and sends it over Bluetooth to the phone.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p48_program.png)

## Program Explanation

![Program block sections](../media/p48_part01.png)

- Startup initialization: serial at 115200, initialize Bluetooth with the name `ESP32_BT_SENSOR`, and print `Bluetooth sensor ready. Pair as ESP32_BT_SENSOR` to the serial monitor.

- `SerialBT.begin(name)` enables the classic Bluetooth serial connection; `SerialBT.println()` sends one line of data every 500ms.

![Program block sections](../media/p48_part02.png)

- Main loop sampling and sending: every 500 ms, read `flame = analogRead(35) × 1023 ÷ 4095` (result 0–1023; **the higher the value, the weaker the flame**; 1023 means no flame) and `light = analogRead(34) × 512 ÷ 8190` (when the raw value is at its maximum of 4095, the result is **256**; the actual range is 0–256; **the higher the value, the brighter it is**). Use `join` to concatenate them in sequence into `flame:<flame>,light:<light>`, then send it to the phone using “Bluetooth send string.” Both variables are declared as `int`; division uses integer arithmetic and rounds down.

- Range and scaling notes: Both raw values are 0–4095 (12-bit ADC). After integer multiplication and division conversions in the blocks:
  - Flame: `raw × 1023 ÷ 4095`, raw=0 gives 0 and raw=4095 gives 1023, for a range of **0–1023**; because the direction is reversed, the stronger the flame, the lower `flame` is.
  - Photosensor: `raw × 512 ÷ 8190`, raw=0 gives 0, and at raw=4095 `4095×512÷8190 = 256`, for a range of **0–256** (the full scale is 256, an approximate 8-bit scale). This is **not 0–511 and is not scaled to 9 bits**; the coefficient is fixed in the original program. This lesson does not modify the program, and explains the actual output.
  - The photosensor conversion has coarser steps: the raw value must increase by about 16 for `light` to increase by 1 (for example, raw=15 still gives 0, while raw=16 gives 1), so `light` only displays coarse increments from 0 to 256 and cannot be used for fine-grained light measurement.

  `msg` is combined into `flame:<flame>,light:<light>` and then sent via Bluetooth every 500ms as one line—exactly matching the Bluetooth send block in the block program and `flame:1023,light:196` in the KidsBlock serial monitor screenshot (this line shows the state with no flame and a relatively bright environment).

## Observed results

![Experimental results](../media/p48_result.gif)

*Figure: Actual results while the program is running (animated image)*

1. Power on the development board. The KidsBlock serial monitor first prints `Bluetooth sensor ready. Pair as ESP32_BT_SENSOR`; after connecting to `ESP32_BT_SENSOR` with Serial Bluetooth Terminal, data lines such as `flame:1023,light:196` (actual readings taken with no flame and a relatively bright environment) keep arriving on the app's Terminal page.
2. **Flame state (note the direction of `flame`)**: When there is no flame, `flame` is close to the full scale of 1023. After bringing a lighter close to the flame sensor (use caution), the value clearly **decreases** (actual readings dropped to 12, 17, 576, 467, and 0, among others), and returns to 1023 when the lighter is moved away. The lower `flame` is, the stronger the detected flame infrared signal; do not treat 1023 as “maximum flame.”
3. **Light level (`light` direction)**: In bright light, `light` is around 170–200 (actual readings: 196, 171, 183, 202). When the photoresistor is covered by hand, `light` clearly **decreases** (actual readings: 53, 73, 56, 61), and returns to 189 when uncovered. The higher `light` is, the brighter it is.

After power-on, the actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial output](../media/p48_serial.png)

*Figure: Output in the KidsBlock serial monitor at power-on*

The KidsBlock serial monitor is used by default for viewing serial data. If you switch to another serial tool (such as the Arduino Serial Monitor or a serial assistant), use only one at a time; it cannot share the same USB port with the KidsBlock serial monitor, or the port will be occupied and no data will be received. The steps assume that you do not switch software.

## Mobile app and connection steps (Serial Bluetooth Terminal)

Use **Serial Bluetooth Terminal** on your phone (an Android app; search for its name in your phone's app store to download it. Its icon is a blue Bluetooth plug). It is a classic Bluetooth serial (SPP) terminal, corresponding to `SerialBT` in this project. When connecting, select the **Bluetooth Classic** tab; do not select Bluetooth LE, and there is no need to pair in the phone's system settings beforehand.

1. Power on the ESP32 PLUS development board, turn on Bluetooth on your phone, and open Serial Bluetooth Terminal.
2. Tap the **☰** menu button in the upper-left corner of the interface.

   ![Tap the menu button in the upper-left corner](../media/bt_app_01_open_menu.png)

3. Tap **Devices** in the side menu that appears.

   ![Select Devices in the menu](../media/bt_app_02_devices.png)

4. On the Devices page, first tap the **Bluetooth Classic** tab in the red box at the top (do not switch to Bluetooth LE), then find `ESP32_BT_SENSOR` in the list and select it. The device in the red box below is not yet connected (gray vertical bar on the left); after a successful connection, the bar on the left turns green, as shown in the next step.

   **Why are there two devices named ESP32_BT_SENSOR in the list?** Because everyone has uploaded the same program, the Bluetooth name set in the program is `ESP32_BT_SENSOR`; the `8C:8C:29:…` and `8C:AA:B5:…` shown below each entry are the chip's unique MAC addresses, so the two devices with the same name are actually two different boards (a nearby classmate's board will also appear if it is powered on). Try selecting them one at a time. The one whose left bar turns green and receives data is your board.

   ![Confirm Bluetooth Classic and select ESP32_BT_SENSOR in the Devices list](../media/bt_app_03_device_list.png)

5. After a successful connection, the bar on the left of the device in the Devices list turns green (the second item in the image below). Return to the **Terminal** page. The terminal first displays `Connecting to ESP32_BT_SENSOR ...` and `Connected`, then continuously receives `flame:...,light:...` data lines, indicating that the software and development board are communicating normally.

   ![The bar to the left of the device turns green after a successful connection](../media/bt_app_04_connected.png)

Content received in the Serial Bluetooth Terminal on the phone:

![Mobile data](../media/p48_app.png)

*Figure: Serial Bluetooth Terminal interface (changes in values when a lighter is brought near and when light is blocked)*

## Troubleshooting and safety tips

**Problem: ESP32_BT_SENSOR cannot be found in the app**
Cause: The board is not powered on or the program was not uploaded successfully; Bluetooth is not enabled on the phone, or the Bluetooth Classic tab is not selected.
Solution: Confirm that the KidsBlock serial monitor prints `Bluetooth sensor ready`; on the Devices page, tap “⋮” to refresh, then select the **Bluetooth Classic** tab to search again. Do not select Bluetooth LE.

**Problem: Connected, but no data is received**
Cause: The connection was not actually established (the vertical bar on the left of the device is not green), or the connection is to another board with the same name.
Solution: Confirm that the vertical bar on the left of `ESP32_BT_SENSOR` is green; if there are multiple devices with the same name, try connecting to them one by one.

**Problem: Values do not change**
Cause: The S pin is connected incorrectly, there is no common ground, or the power supply is incorrect.
Solution: Check the S/V/G connections against the table. The flame and light sensors must be connected to different analog pins.

Safety tip: After powering on, do not short the signal pins to the power supply; take care when testing with a lighter, and do not hold the flame near the sensor for a long time. Always disconnect the power before wiring or changing the wiring.
