# Project 46: WiFi Light and Distance Meter

## Overview

This project connects two modules to the ESP32 PLUS: the photoresistor S connects to GPIO35 (analog input), and the ultrasonic sensor Trig connects to GPIO5 and Echo to GPIO13. After the controller board connects to WiFi, it uses “Web Editor PRO” to set up a real-time web dashboard on port 80. The IP address obtained by the controller board each time it connects to the network is printed in the serial monitor (measured in this lesson: `192.168.31.201`). The serial monitor prints the ready message and IP address only once at startup, and produces no further output afterward; light level and distance are displayed on the webpage.

## Required components

**Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected and have been checked against the table before powering on; plugging or unplugging wires while powered can easily touch adjacent pins. The photoresistor module is ready to use immediately and requires no warm-up.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Female-to-female jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×9 | Type-C USB cable ×1 |

| ![Photoresistor module](../media/KS6026.jpg) | ![Ultrasonic sensor module](../media/MD0017.jpg) |
| :---: | :---: |
| Photoresistor module ×1 | Ultrasonic sensor module ×1 |

**Additional resistors required**: None (Echo connects directly to GPIO13; this was tested and works with this kit, so no voltage divider is needed).

**Component notes**: The controller board is an ESP32 PLUS; this project uses a photoresistor module and an ultrasonic sensor module. WiFi is built into the controller board, so no additional module is needed. The two modules use 7 wires in total: 3 for the photoresistor and 4 for the ultrasonic sensor. For extended operation, it is recommended to add an external power supply.

## How it works

The system does three things: **measure** (photoresistor and ultrasonic sensor), **connect** (to the internet via WiFi), and **display** (web dashboard).

- **Photoresistor module**: The small round disc with a zigzag pattern in the middle is a photoresistor (GL5528 type); the stronger the light, the lower its resistance. The module connects the photoresistor and a fixed resistor in series to form a voltage divider, and outputs an analog voltage from the S pin that varies with the light level. This signal is sent to the ESP32 ADC (GPIO35, ADC1). Scale the raw reading using “raw value × 512 ÷ 8190”; the result ranges from 0 to 256. This value has no real-world illuminance unit and cannot be used directly as illuminance or a brightness percentage.
- **Ultrasonic sensor**: After Trig (GPIO5) receives a 10-microsecond HIGH level, it emits a burst of 40 kHz ultrasonic waves. The waves bounce off an obstacle, and the duration of the HIGH level output by Echo is the time taken by the sound to travel “out + back.” Distance = HIGH-level duration × 0.0343 ÷ 2 (cm). The Echo pin of the HC-SR04 in this kit can connect directly to GPIO13: distance measurement works in tests with this kit, so 1 kΩ + 1.5 kΩ voltage divider resistors are not needed (consistent with Projects 24 and 43).
- **WiFi and webpage**: “Web Editor PRO” generates `AsyncWebServer server(80)` and an ESPDash dashboard, and uses WebSocket to push card data to the browser in real time. To connect to the network, use the built-in “Connect to WiFi” block (`WiFi.begin(ssid, password)` + wait for connection). Select **Smart school for ESP32** as the development board; its “Connect to WiFi” block does not additionally generate `server(80)`, so it does not conflict with the web extension.

![Photoresistor module pinout](../media/KS6026_pinout.png)

![Ultrasonic sensor pinout](../media/MD0017_pinout.png)

![Ultrasonic sensor schematic](../media/MD0017-1.gif)

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal wires to the positive power terminal. The ultrasonic sensor Echo connects directly to GPIO13 (tested and confirmed to work with this kit); Gnd and the controller board share a common ground.
## Wiring instructions

With the power off, connect the wires according to the table below. Check each wire individually and make sure all connections are correct before powering on.

| Component pin | Controller board GPIO / power | Description |
| --- | --- | --- |
| Photoresistor module S | GPIO35 | Analog input (ADC1); outputs a voltage that varies with the light level. Reading ×512÷8190 gives the light value |
| Photoresistor module V | 5V in the POWER area | Connect to 5V in the POWER area (5V) as shown in the wiring diagram, matching the module's 5V power supply |
| Photoresistor module G | GND | Share a common ground; readings will be erratic if not grounded |
| Ultrasonic sensor VCC | V (DIGITAL area, 5V) | Connect to V (5V) in the DIGITAL area as shown in the wiring diagram |
| Ultrasonic sensor GND | GND | Must share a common ground with the controller board |
| Ultrasonic sensor Trig | GPIO5 | The controller board outputs a 3.3V trigger pulse |
| Ultrasonic sensor Echo | GPIO13 | Direct connection; measures the echo pulse width. Tested and confirmed to work with this kit, so no voltage divider is needed |

![Wiring diagram](../media/p46_wiring.png)

Connect power first, then signal: connect the photoresistor V to 5V in the POWER area, ultrasonic sensor VCC to V (5V) in the DIGITAL area, and GND to GND.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p46_flowchart.png)

**Flow summary**: On start it connects to WiFi, sets the web page login keyestudio / 123456, starts Serial, prints WiFi Light Distance Ready and the IP, and sets pin 5 as output / pin 13 as input; the official SB3 (`p46_wifi_light_distance.sb3`) waits 1 s at the end of each forever loop (the draft `KidsBlock作品.sb3` has 0.5 s and is not used), so the actual web refresh period is approximately 1 s plus sensor read time. Each loop pushes two live values to web widgets: 'light intensity' (ID 2) = analogRead(35) x 512 / 8190, and 'Distance ahead(cm)' (ID 1) = ultrasonic(Trig 5, Echo 13) in cm.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p46_program.png)

## Program explanation

![Program blocks, segmented](../media/p46_part01.png)

- First half of startup initialization: Connect to WiFi (SSID and password are placeholders `YOUR_WIFI_SSID` / `YOUR_WIFI_PASSWORD`), and set the webpage access username `keyestudio` and password `123456`.

- `setup()` does three things: **Connect to WiFi**—the “Connect WiFi” block generates `WiFi.begin(ssid, password);` and waits for the connection; **Start the webpage**—the webpage blocks automatically generate `AsyncWebServer server(80); ESPDash dashboard(server); server.begin();`, and the permissions block generates `dashboard.setAuthentication("keyestudio", "123456");`; **Initialize the pins**—set GPIO5 as output and GPIO13 as input (the photoresistor uses analog input, so there is no need to set the pin mode).

![Program blocks, section ](../media/p46_part02.png)

- Second half of startup initialization: set the serial baud rate to 115200, print `WiFi Light Distance Ready`, print `Read WiFi IP`, set GPIO5 as output, and GPIO13 as input.

![Program blocks, section ](../media/p46_part03.png)

- Main loop (refer to the official file `p46_wifi_light_distance.sb3`): The “Wait 1 second” block (`b023`, `DURATION = 1`) is placed at the end of the loop, so the webpage refresh period is a little over 1 second (approximate, including the time for ADC readings and HC-SR04 distance measurement), not exactly 1 Hz. Update the values on two webpage cards each iteration—fill `analogRead(35) × 512 ÷ 8190` into `light intensity` (ID 2, leave the unit blank); fill in the centimeter reading measured by the HC-SR04 (Trig 5, Echo 13) for `Distance ahead(cm)` (ID 1, unit cm).

## Webpage access steps (phone / computer)

1. **Note the IP printed in the serial output**: Connect the power and upload the program, then open the serial monitor (baud rate 115200). Wait for the controller board to connect to WiFi. First, you will see `WiFi Light Distance Ready`; **the next line is the IP assigned to the controller board this time** (for example, `192.168.31.201`). Write it down. The IP assigned to each board may differ each time it connects to the network; use the IP printed this time.
2. **Connect the phone or computer to the same local network**:
   - Using a router: Connect the phone/computer to the same WiFi as the controller board (the 2.4G network specified by `YOUR_WIFI_SSID` in the “Connect WiFi” block);
   - Using a phone hotspot: Set the phone hotspot to 2.4GHz and connect the controller board to it. The phone/computer used to open the webpage must also connect to this hotspot (the same hotspot name and password).
3. **Enter the IP in a browser**: Open a browser and enter the IP you wrote down directly in the address bar at the top (for example, `192.168.31.201`). Do not add `http://`, a port number, or a slash. Click “Go/Enter” in the address bar.
4. **Log in**: When the login dialog appears, enter the username `keyestudio` and password `123456` to view the webpage dashboard (`light intensity` and `Distance ahead(cm)`, the two value cards).
5. **If the page will not open, check**: Whether the IP entered exactly matches the one printed in the serial output this time; whether the phone/computer used to open the browser is on the same WiFi or hotspot as the controller board; whether the router has “AP isolation/Guest network” enabled (if so, try using a phone hotspot); and whether the controller board has a stable power supply.

## Observed results

![Experimental results](../media/p46_result.gif)

*Figure: Actual observed results while the program is running (animated image)*

1. After powering on, the serial output first prints `WiFi Light Distance Ready`, and the next line is the IP assigned to the controller board (measured in this lesson as `192.168.31.201`; use the IP printed this time in practice). Write down this IP.
2. Connect the phone or computer to the **same local network** (the same WiFi or phone hotspot). Enter this IP directly in the browser’s address bar (for example, `192.168.31.201`; do not add a port). When the login dialog appears, enter the username `keyestudio` and password `123456` to see the two value cards, `light intensity` and `Distance ahead(cm)`.
3. Shine a flashlight on the photoresistor: the light level increases noticeably (it can reach over 200). Cover the disk with your hand: the light level decreases noticeably.
4. The webpage numbers refresh automatically as the light changes; there is no need to refresh the page manually.
5. Slowly move your palm or a piece of cardboard toward the ultrasonic sensor: the distance number on the webpage decreases accordingly; there is no need to refresh the page manually.

> ESPDash actively pushes data to the webpage, which refreshes automatically while open (about once per second; the actual refresh period is slightly longer than 1 second). The serial output only displays the ready message and IP at startup, then remains silent without filling the screen with messages.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p46_serial.png)

*Figure: KidsBlock serial monitor output*

The webpage dashboard in the browser is shown below (the address bar shows the IP printed in the serial output, `192.168.31.201`; the page title is Overview, and the two value cards refresh automatically):

![Web dashboard](../media/p46_webui.png)

*Figure: Webpage Overview—the address bar shows `192.168.31.201`, `light intensity` displays 256, and `Distance ahead(cm)` displays 277.*

![Web dashboard in a mobile browser](../media/p46_webui_phone.png)

*Figure: ESP-DASH web dashboard opened in a mobile browser—`light intensity` displays 256, and `Distance ahead(cm)` displays 277.*

## Troubleshooting and safety tips

**Problem: Compilation error or webpage will not open**
Cause: The wrong development board is selected; the “Connect WiFi” block for ESP32 37-in-1 generates conflicting `server(80)`.
Solution: Select **Smart school for ESP32** as the development board, and connect to the network using the “Connect WiFi” block.

**Problem: No IP in the serial output or cannot connect to WiFi**
Cause: The WiFi account password is incorrect, the router is 5GHz, or the phone and board are not on the same local network.
Solution: Check `YOUR_WIFI_SSID` and `YOUR_WIFI_PASSWORD`; use 2.4G WiFi and access the board using the IP printed in the serial output this time.

**Problem: The distance is always 0 or the light level does not change**
Cause: Trig/Echo or the photoresistor S is connected incorrectly, or V/G is not connected properly.
Solution: Check Trig→GPIO5, Echo→GPIO13, photoresistor S→GPIO35, and V/G; test by placing your hand in front of the ultrasonic sensor and covering the photoresistor.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse V and G, and do not connect signal wires to the positive power supply; connect the ultrasonic Echo directly to GPIO13 (tested and confirmed to work with this kit), and have Gnd share a common ground with the controller board.
