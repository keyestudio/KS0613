# Project 49: Bluetooth Control of a Servo and Vibration Motor

## Overview

This project uses Bluetooth to communicate with the ESP32 PLUS development board, a 9G servo, and a vibration motor module. The host computer sends single-character commands to control the 9G servo and vibration motor. Bluetooth device name: **ESP32_BT_CTRL**.

## Required Components

**Do not plug in the USB cable yet**. Connect everything and check it against the table before powering on.

| ![Development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×6 | Type-C USB cable ×1 |

| ![9G servo](../media/67800230.jpg) | ![Vibration motor module](../media/KS6044.jpg) |
| :---: | :---: |
| 9G servo ×1 | Vibration motor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS development board; the servo and vibration motor each use one signal wire, for a total of 6 wires; the servo requires a 5V power supply.

## How It Works

![9G servo pinout](../media/67800230_pinout.png)

![Vibration motor module pinout](../media/KS6044_pinout.png)

- **9G servo**: 50Hz PWM; 0°/90°/180° correspond to different pulse widths.
- **Vibration motor module**: Vibrates when the GPIO outputs a HIGH level and stops at a LOW level.
- **Bluetooth**: Install **Serial Bluetooth Terminal** on your phone and connect to the device named `ESP32_BT_CTRL`. Then, on the Terminal page, send single-character commands: `a`=0°, `b`=90°, `c`=180°, `d`=vibration on, `e`=vibration off, `s`=turn off vibration and return the servo to 90°.

The 9G servo consists of a control circuit, a potentiometer, and a motor. It converts the received 50Hz PWM pulse width into a target angle, compares it with the actual angle fed back by the potentiometer, and uses closed-loop control to hold the arm at that angle, so it does not release its position when no new command is sent.
The vibration motor module has an onboard driver transistor and flyback diode. When the S pin is at a HIGH level, it drives the eccentric wheel to rotate and produce vibration; at a LOW level, it stops. The GPIO provides only the control signal; the motor current is supplied by the 5V power source through the onboard driver.
Bluetooth uses classic Bluetooth serial (SPP). Each character sent by the app triggers a command branch; `s` only turns off vibration and returns the servo to 90°, and the servo continues to hold that angle.

The Bluetooth serial connection transparently transmits the phone's characters as bytes. The program executes the corresponding branch whenever it receives a character, so commands are short and responses are fast. The servo uses potentiometer-based closed-loop control to hold its angle; the operating current is supplied by the onboard driver, and the GPIO sends only the control signal.
## Wiring Instructions

Disconnect the power before wiring. The servo draws power from 5V, while its signal pin is still at 3.3V logic level; the vibration motor and the controller board must share a common ground.

| Component pin | Controller board GPIO / power | Description |
| --- | --- | --- |
| Servo orange wire (S) | GPIO13 | 50Hz PWM signal |
| Servo red wire (V) | V | 5V power supply (DIGITAL area V (5V)) |
| Servo brown wire (G) | GND | Common ground |
| Vibration motor S | GPIO25 | Digital/PWM output |
| Vibration motor V | V | 5V power supply (DIGITAL area V (5V)) |
| Vibration motor G | GND | Common ground |

Common mistake: Do not reverse V/G; do not connect the signal wire to the positive power terminal; always disconnect the power before wiring or changing connections.

![Wiring diagram](../media/p49_wiring.png)

The figure shows a wiring example. When wiring, follow the labels printed on the module and the wiring table in this document.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p49_flowchart.png)

**Flow summary**: setup() sets up the ESP32 PWM block (pin 25, CH 1, OUT 0) and the servo angle block (pin 13, CH 0, angle 90, time 0), starts Bluetooth ESP32_BT_CTRL; loop() checks every 20 ms whether Bluetooth received a character, prints it and looks up the action: a/b/c set servo angle 0/90/180, d/e switch vibration, s stops vibration and returns the servo to 90 deg.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p49_program.png)

## Program Explanation

![Program block sections](../media/p49_part01.png)

- Startup initialization: Serial at 115200; the “ESP32 PWM Output” block (select pin 25, CH 1, OUT=0) stops the vibration motor; the “Servo Angle” block (select pin 13, CH 0, angle=90, time=0) returns the servo to center; initialize the Bluetooth name `ESP32_BT_CTRL`, print `Bluetooth control ready. Pair as ESP32_BT_CTRL`, and declare the string variable `cmd`.

![Program block sections](../media/p49_part02.png)

- First half of the main loop: When “Bluetooth bytes available > 0” (Bluetooth data has been received), store the character read in `cmd`, and print `CMD:` followed by the command character to the serial monitor.

- `SerialBT.read()` reads the single-character command sent by the host computer and uses a long `if / else if` chain of branches.

![Program block sections](../media/p49_part03.png)

- Servo commands use the `ks_servo_angle` block: the fields `pin=13` and `CH=0`; enter 0, 90, and 180, respectively, in `angle`, then `time=0`; `a`→0°, `b`→90°, `c`→180°.

- Vibration commands use the `esp32SetPwmOutput` block: fields `pin=25` and `CH=1`; when `d`, `OUT=255`; when `e`, `OUT=0`. Here, `pin` is the GPIO number, while `CH` is the PWM channel number; the block does not include raw calls such as `ledcWrite(13, map(...))` or `analogWrite(25, ...)`. These are part of the underlying implementation; in SB3, simply select the pin, channel, and output value using the fields.

![Program blocks by section](../media/p49_part04.png)

- Vibration and stop commands: `d` → “ESP32 PWM output” block (pin=25, CH=1), OUT=255 vibrates; `e` → same block, OUT=0 stops vibration; `s` → GPIO25 outputs 0 to turn off vibration, while the “Servo angle” block (pin=13, CH=0, time=0) returns the servo to 90° and holds that angle; wait 0.02 seconds at the end of each loop.

## Observed results

![Experimental results](../media/p49_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

1. After connecting to `ESP32_BT_CTRL` with Serial Bluetooth Terminal, send `a/b/c` in the input box at the bottom; the servo turns to 0°/90°/180°, respectively.
2. Send `d` to start the vibration motor; send `e` to stop it.
3. Send `s` to turn off vibration and return the servo to 90°.

After powering on, the actual output in the serial monitor (baud rate 115200) is shown below:

![Serial output](../media/p49_serial.png)

*Figure: Serial output at power-on*

## Mobile App and Connection Steps (Serial Bluetooth Terminal)

On the phone, use **Serial Bluetooth Terminal** (an Android app; search for its name in your phone’s app store to download it; its icon is a blue Bluetooth plug). It is a classic Bluetooth serial (SPP) terminal, corresponding to the `SerialBT` in this project. When connecting, select the **Bluetooth Classic** tab; do not select Bluetooth LE, and there is no need to pair in advance in the phone’s system settings.

1. Power on the ESP32 PLUS development board, turn on Bluetooth on your phone, and open Serial Bluetooth Terminal.
2. Tap the **☰** menu button in the upper-left corner of the screen.

   ![Tap the menu button in the upper-left corner](../media/bt_app_01_open_menu.png)

3. Tap **Devices** in the pop-up side menu.

   ![Select Devices in the menu](../media/bt_app_02_devices.png)

4. On the Devices page, first tap the **Bluetooth Classic** tab in the red box at the top (do not switch to Bluetooth LE), then find `ESP32_BT_CTRL` in the list and select it. The item inside the red box below, with a **green vertical bar** on the left, is the connected device for this project, `ESP32_BT_CTRL` (`8C:AA:B5:3D:43:E2`). The item below and outside the box, `ESP32_BT_SENSOR` (`8C:8C:29:BF:A2:2E`, with a gray vertical bar), is the device name for Project 48; do not select it for this project.

   **Why do ESP32_BT_CTRL and ESP32_BT_SENSOR both appear in the list?** The Bluetooth name is determined by the “initialize Bluetooth name” block in the program: when Project 49’s program is uploaded, it is called `ESP32_BT_CTRL`; when Project 48’s program is uploaded, it is called `ESP32_BT_SENSOR`. The app lists all devices it has found and connected to in Devices, so both will appear; the hexadecimal number below each name is the chip’s unique MAC address. When multiple boards are uploaded with the same program and have identical names, this number is used to distinguish them. **For this project, select `ESP32_BT_CTRL`; the connection is successful when the vertical bar on the left turns green.**

   ![Confirm Bluetooth Classic, then select and connect to ESP32_BT_CTRL in the Devices list](../media/bt_app_03_device_list_ctrl.png)

5. After connecting successfully, return to the **Terminal** page. The terminal first displays `Connecting to ESP32_BT_CTRL ...` and `Connected`; you can now send commands in the input box.

6. Send commands: enter a single lowercase letter (such as `a`) in the input box at the bottom of Terminal, then tap **➤** in the lower-right corner to send it. The terminal echoes the character sent, while the development board performs the corresponding action. Send only one letter each time; do not add spaces or other characters (see “How it works” for the meanings of the letters).

Content received in the Serial Bluetooth Terminal on the phone:

![Mobile data](../media/p49_app.png)

*Figure: Serial Bluetooth Terminal—displays `Connecting to ESP32_BT_CTRL ...` and `Connected`, then sends commands such as a, b, c, d, d, s, a in sequence*

## Troubleshooting and safety tips

**Problem: Bluetooth is connected, but commands have no effect**
Cause: The command is not a single lowercase letter, or it contains a space/newline.
Solution: Enter only one lowercase letter a/b/c/d/e/s in the input box and tap ➤ to send; check whether the serial monitor prints `CMD:` followed by that letter.

**Problem: ESP32_BT_CTRL cannot be found in the app**
Cause: The board is not powered on or the program was not uploaded successfully; Bluetooth is off on the phone, or the Bluetooth Classic tab is not selected.
Solution: Confirm that the serial monitor prints `Bluetooth control ready`; tap “⋮” on the Devices page to refresh, then select the **Bluetooth Classic** tab and search again. Do not select Bluetooth LE.

**Problem: The servo jitters or does not rotate**
Cause: Insufficient power supply, incorrect signal pin, or no common ground.
Solution: Power the servo from 5V, connect the signal wire according to the table, and have all modules share a common ground.

Safety tip: Do not short the signal pin to the power supply after powering on; keep objects out of the servo’s range of motion; for extended operation, use an external power supply for the controller board.
