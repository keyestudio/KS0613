# Project 48: Bluetooth Receives Flame and Light-Sensitive Data

## Overview

This project uses Bluetooth to communicate with the ESP32 PLUS development board: a flame sensor and a photoresistor module. The receiving end gets one line of `flame:flame value,light:light value` every 500ms. Bluetooth device name: **ESP32_BT_SENSOR**.

## Required Components

**Do not plug in the USB cable yet**. Connect everything and check it against the table before powering on.

| ![Development board](../docs/media/ESP32PLUS_board.png) | ![Jumper wires](../docs/media/10220007.jpg) | ![Type-C USB cable](../docs/media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![Flame sensor](../docs/media/KS6020.jpg) | ![Photoresistor module](../docs/media/KS6026.jpg) |
| :---: | :---: |
| Flame sensor ×1 | Photoresistor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS development board; the flame sensor and photoresistor each use one analog input wire, for a total of 6 wires.

## How It Works

![Flame sensor pin diagram](../docs/media/KS6020_pinout.png)

![Photoresistor module pin diagram](../docs/media/KS6026_pinout.png)

- **Flame sensor (analog output AO)**: The output **decreases** as the infrared radiation from a flame that it receives increases. In the two photographed states: when there is no flame, the raw AO value is close to full scale, and the converted `flame` label is about 1023; when a lighter is brought close, `flame` drops noticeably (photographed values: 576, 467, 17, 12, 0), and returns to 1023 after the lighter is moved away. Therefore, in the serial output, a **larger `flame` value means a weaker flame**; 1023 means “no flame detected,” not that the flame is strongest.
- **Photoresistor module (analog output S)**: The stronger the light, the higher the output and the larger the converted `light` label; covering the photosensitive surface makes it drop. In the two photographed states: when brighter, `light` is about 196–203; after covering it, the value drops to 73, 53, 56, and 61, then returns to 189 after uncovering it. So a **larger `light` value means brighter light**.
- **Bluetooth**: Install **Serial Bluetooth Terminal** on a phone and connect to the device named `ESP32_BT_SENSOR`. The development board sends one line of `flame:<flame value>,light:<light value>` every 500 ms; view it on the app’s Terminal page. Remember the directions of the two labels: **the larger `flame` is, the weaker the flame** (1023 means no flame; the smaller the value, the stronger the flame), and **the larger `light` is, the brighter the light**.

The flame sensor is sensitive to the infrared radiation from a flame, and its analog value changes with distance, so you should measure readings both with and without a flame. The resistance of a photoresistor decreases in light, and the voltage after voltage division increases with illumination. After the ADC quantizes the two voltages, they are packaged as text at regular intervals and sent to the phone over the Bluetooth serial connection for display. Confirm that Bluetooth is connected before packaging and sending.
## Wiring Instructions

Disconnect power before wiring. The flame and photoresistor sensors must be connected to different analog pins; they cannot share the same wire.

| Component pin | Controller board GPIO / power | Description |
| --- | --- | --- |
| Flame sensor AO (analog output, blue wire in the diagram) | GPIO35 | Analog input; reading is high when there is no flame (`flame`≈1023) and decreases when a flame approaches; do not connect the board’s D0 digital output |
| Flame sensor V | 3V3 pin on the POWER header | Connect to 3.3V as shown in the wiring diagram |
| Flame sensor G | GND | Share a common ground |
| Photoresistor module S | GPIO34 | Analog input; the brighter it is, the higher the reading (`light` is larger) |
| Photoresistor module V | V pin (3.3V) on the ANALOG area header | Connect to 3.3V as shown in the wiring diagram |
| Photoresistor module G | GND | Share a common ground |

Common mistakes: Do not reverse V/G; do not connect signal wires to the positive power terminal; always disconnect power before wiring or changing wires.

![Wiring diagram](../docs/media/p48_wiring.png)

The figure shows the wiring. When wiring, refer to the labels printed on the modules and the wiring table in this article.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../docs/media/p48_flowchart.png)

**Flow summary**: setup() opens Serial and a Bluetooth serial named ESP32_BT_SENSOR; every 500 ms the main loop computes flame (pin 35) = raw×1023÷4095 (0–1023) and light (pin 34) = raw×512÷8190 (0–256 at raw 4095, an approximate 8-bit scale rather than 0–511), formats 'flame:<flame>,light:<light>' and sends it over Bluetooth to the phone.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../docs/media/p48_program.png)

## Program Explanation

![Program block sections](../docs/media/p48_part01.png)

- Startup initialization: Set the serial baud rate to 115200, initialize Bluetooth with the name `ESP32_BT_SENSOR`, and print `Bluetooth sensor ready. Pair as ESP32_BT_SENSOR` to the serial monitor.

- `SerialBT.begin(name)` enables the Classic Bluetooth serial connection; `SerialBT.println()` sends one line of data every 500ms.

![Program block sections](../docs/media/p48_part02.png)

- Main loop sampling and sending: Every 500 ms, read `flame = analogRead(35) × 1023 ÷ 4095` (result 0–1023; **the larger the value, the weaker the flame**; 1023 means no flame) and `light = analogRead(34) × 512 ÷ 8190` (when the raw value is at its maximum of 4095, the result is **256**; the actual range is 0–256; **the larger the value, the brighter the light**). Use `join` to concatenate them in order into `flame:<flame>,light:<light>`, then send it to the phone with “Bluetooth send string.” Both variables are declared as `int`; division is performed using integer arithmetic and rounded down.

- Range and scaling notes: Both raw values are 0–4095 (12-bit ADC). After integer multiplication and division in the blocks:
  - Flame: `raw × 1023 ÷ 4095`, raw=0 gives 0, and raw=4095 gives 1023, for a range of **0–1023**; because the direction is reversed, the stronger the flame, the smaller `flame` is.
  - Photosensitive sensor: `raw × 512 ÷ 8190`, raw=0 gives 0, and when raw=4095, `4095×512÷8190 = 256`, for a range of **0–256** (the full scale is 256, an approximate 8-bit scale). This is **not 0–511 or 9-bit scaling**; the coefficient is fixed in the original program. This lesson does not modify the program, and explains the actual output.
  - The photosensitive sensor conversion has a coarse step: the raw value must increase by about 16 for `light` to increase by 1 (for example, raw=15 is still 0, while raw=16 gives 1). Therefore, `light` displays only coarse increments from 0 to 256 and cannot be used for fine light-intensity discrimination.

  `msg` are combined into `flame:<flame>,light:<light>` and sent as one line over Bluetooth every 500ms—exactly matching the Bluetooth send block in the block program and `flame:1023,light:196` in the KidsBlock serial monitor screenshot (the line shows the state with no flame in a relatively bright environment).

## Observed results

![Experimental results](../docs/media/p48_result.gif)

*Figure: Actual results while the program is running (animated image)*

1. Power on the development board. The KidsBlock serial monitor first prints `Bluetooth sensor ready. Pair as ESP32_BT_SENSOR`; after connecting `ESP32_BT_SENSOR` using Serial Bluetooth Terminal, the app's Terminal page will continuously receive data lines such as `flame:1023,light:196` (actual captured values with no flame and relatively bright ambient light).
2. **Flame status (note the direction of `flame`)**: When there is no flame, `flame` is close to the full-scale value of 1023. After bringing a lighter close to the flame sensor (use caution), this value **decreases significantly** (actual readings dropped to 12, 17, 576, 467, and 0, among others); after moving it away, the value returns to 1023. The smaller `flame` is, the stronger the flame's infrared signal detected; do not treat 1023 as “maximum flame.”
3. **Light level (direction of `light`)**: In relatively bright light, `light` is around 170–200 (actual readings: 196, 171, 183, 202); after covering the photoresistor with your hand, `light` **decreases significantly** (actual readings: 53, 73, 56, 61); after uncovering it, the reading returns to 189. The larger `light` is, the brighter it is.

After powering on, the actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial output](../docs/media/p48_serial.png)

*Figure: Output in the KidsBlock serial monitor when powered on*

The KidsBlock serial monitor is used by default to view serial output. If you switch to another serial tool (such as the Arduino Serial Monitor or a serial assistant), use only one at a time; it cannot share the same USB port with the KidsBlock serial monitor. Otherwise, the port will be occupied and no data will be received. The steps assume that you do not switch software.

## Phone app and connection steps (Serial Bluetooth Terminal)

Use **Serial Bluetooth Terminal** on your phone (an Android app that you can download by searching for its name in your phone's app store; its icon is a blue Bluetooth plug). It is a classic Bluetooth serial (SPP) terminal corresponding to `SerialBT` in this project, and does not need to be paired in the phone's system settings beforehand.

1. Power on the ESP32 PLUS development board, turn on Bluetooth on your phone, and then open Serial Bluetooth Terminal.
2. Tap the **☰** menu button in the upper-left corner of the screen.

   ![Tap the menu button in the upper-left corner](../docs/media/bt_app_01_open_menu.png)

3. Tap **Devices** in the side menu that appears.

   ![Select Devices in the menu](../docs/media/bt_app_02_devices.png)

4. On the Devices page, make sure the **Bluetooth Classic** tab is selected. Find `ESP32_BT_SENSOR` in the list and tap it. The device inside the red box is not yet connected (gray vertical bar on the left); after a successful connection, the vertical bar on the left turns green (see the image in the next step).

   **Why are there two devices in the list named ESP32_BT_SENSOR?** Because everyone uploads the same program, the Bluetooth name set in the program is `ESP32_BT_SENSOR` for all boards. The `8C:8C:29:…` and `8C:AA:B5:…` below each entry are the chip's unique MAC addresses, so the two entries with the same name are actually two different boards (a classmate's board will also appear if it is powered on). Tap each entry to try connecting; the one whose left vertical bar turns green and receives data is your board.

   ![Select ESP32_BT_SENSOR in the Devices list](../docs/media/bt_app_03_device_list.png)

5. After a successful connection, the vertical bar to the left of the device in the Devices list turns green (the second item in the image below). Return to the **Terminal** page. The terminal first displays `Connecting to ESP32_BT_SENSOR ...` and `Connected`, then continuously receives `flame:...,light:...` data lines, indicating that the app and development board are communicating normally.

   ![The vertical bar to the left of the device turns green after a successful connection](../docs/media/bt_app_04_connected.png)

Content received in the Serial Bluetooth Terminal on the phone:

![Phone data](../docs/media/p48_app.png)

*Figure: Serial Bluetooth Terminal screen (changes in the readings when a lighter is brought close and when the sensor is covered)*

## Troubleshooting and safety tips

**Issue: ESP32_BT_SENSOR cannot be found in the app**
Cause: The board is not powered on or the program was not uploaded successfully; Bluetooth is not enabled on the phone, or the Bluetooth Classic tab is not selected.
Solution: Confirm that the KidsBlock serial monitor prints `Bluetooth sensor ready`; on the Devices page, tap “⋮” to refresh, then select the **Bluetooth Classic** tab and search again.

**Issue: Connected but no data is received**
Cause: The connection was not actually established (the vertical bar on the left of the device is not green), or it connected to another board with the same name.
Solution: Confirm that the vertical bar on the left of `ESP32_BT_SENSOR` is green; if there are multiple devices with the same name, try connecting to them one by one.

**Issue: The value does not change**
Cause: The S pin is connected incorrectly, there is no common ground, or the power supply is incorrect.
Solution: Check the S/V/G pins against the table; the flame sensor and photosensitive sensor must be connected to different analog pins.

Safety tip: After powering on, do not short the signal pins to the power supply; take care when using a lighter for testing, and do not hold the flame close to the sensor for a long time; always disconnect the power before wiring or changing the wiring.
