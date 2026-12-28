# Project 47: WiFi-Controlled Light and Motor

## Overview

This project connects a white LED (S to GPIO2) and a 130 motor (IN+ to GPIO25, IN- to GPIO26) to the ESP32 PLUS, and uses “Web Editor PRO” to create a WiFi control panel on port 80. The program uses a unified state variable to control forward, reverse, and stop: both outputs are explicitly written for every action, the motor is automatically stopped before changing direction, and the status card and serial monitor display the actual state in sync.

## Required Components

**Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected and have been checked against the table before powering on; plugging in or unplugging wires while powered can easily cause contact with adjacent pins.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![female-to-female jumper wire](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Female-to-female jumper wires ×7 | Type-C USB cable ×1 |

| ![white LED module](../media/KS6001.jpg) | ![130 motor module](../media/KS6038.jpg) |
| :---: | :---: |
| White LED module ×1 | 130 motor module ×1 |

**Component notes**: The controller board is an ESP32 PLUS; this project uses a white LED module and a 130 motor module. WiFi is built into the controller board, so no additional module is needed. The two modules use a total of 7 wires: 3 for the White LED and 4 for the 130 motor. The motor draws a relatively large current; for extended operation, it is recommended that you add an external power supply yourself.

## How It Works

HR1124S control logic table (IN+ = INA, IN- = INB):

| IN+ (GPIO25) | IN- (GPIO26) | Motor state |
| --- | --- | --- |
| L (PWM 0) | L | Standby stop |
| H (PWM 255) | L | Forward (full speed) |
| L (PWM 0) | H | Reverse (full speed) |
| H (PWM 255) | H | Brake |

The program uses the global variable `motorState` to represent the motor state consistently: 0 = Stop, 1 = Forward, 2 = Reverse. The webpage buttons only modify this state: Forward On sets it to 1, and Reverse On sets it to 2; the corresponding Off button sets it to 0 only when the current state matches, preventing it from accidentally stopping the motor in the other direction.

| Webpage button | motorState | GPIO25 / GPIO26 output | Status card / serial monitor |
| --- | --- | --- | --- |
| Forward On | 1 | First 0 / LOW to stop for 0.5 seconds, then 255 / LOW | Forward / `Motor FWD` |
| Forward Off (state is 1) | 0 | 0 / LOW | Stop / `Motor STOP` |
| Reverse On | 2 | First 0 / LOW to stop for 0.5 seconds, then 0 / HIGH | Reverse / `Motor REV` |
| Reverse Off (state is 2) | 0 | 0 / LOW | Stop / `Motor STOP` |

Every action explicitly writes to both GPIO25 PWM and GPIO26, without retaining any residual signal from the other button. Before changing direction, both outputs are cleared and held for 0.5 seconds so the motor can stop before starting in reverse, avoiding unintended braking. The status card and serial monitor are updated to the same state after the outputs are written, preventing a situation where Stop is displayed while the motor is still turning.

The HR1124S is a dual H-bridge driver. The combination of its two outputs determines forward, reverse, braking, or standby; when both ends are HIGH, it enters braking mode. Clearing both outputs and waiting 0.5 seconds before changing direction can prevent current surges. WiFi is built into the ESP32. After starting the webpage service, button requests only rewrite the state variable, and the main loop then translates it into GPIO and PWM outputs consistently, ensuring that the status card, serial monitor, and motor operation agree. The webpage buttons send commands to the ESP32 via HTTP requests. The phone must connect to the same hotspot and enter the correct address; the page is only a control interface, and the motor is actually driven by the state machine in the main loop.
## Wiring Instructions

With the power off, connect the wires according to the table below, checking each wire one by one before powering on.

| Component pin | Controller board GPIO / power | Description |
| --- | --- | --- |
| White LED module S | GPIO2 | The light is on at HIGH level and off at LOW level |
| White LED module V | V column (3.3V) in the io2 row of the ANALOG section | Module power positive; connect to the V column (3.3V) in the io2 row of the ANALOG section |
| White LED module G | GND | Share a common ground; the light will not turn on without a ground connection |
| 130 motor module IN+ | GPIO25 | Speed control pin; PWM 0~255 controls the speed (LEDC channel 0) |
| 130 motor module IN- | GPIO26 | Direction pin; LOW level for forward, HIGH level for reverse |
| 130 motor module V | V (DIGITAL section, 5V) | Connect to V (5V) in the DIGITAL section according to the wiring diagram |
| 130 motor module G | GND | Must share a common ground with the controller board |

![Wiring diagram](../media/p47_wiring.png)

Power first, then signals: connect the white LED V to the V column (3.3V) in the io2 row of the ANALOG section, the 130 motor V to V (5V) in the DIGITAL section, and both G pins to GND.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p47_flowchart.png)

**Flow summary**: On start it connects to WiFi, sets the web login, declares `motorState = 0`, zeroes the white LED (pin 2), motor direction (pin 26) and PWM (pin 25), and shows the initial state on the page. The white LED callback writes pin 2 only. Both motor callbacks update the unified `motorState`: every turn-on first stops both outputs (PWM 25 = 0, pin 26 = LOW), waits 0.5 s, then writes both outputs according to `motorState` (Forward = 255/LOW, Reverse = 0/HIGH) and updates the state card and serial print. Turn-off only clears the state when it matches the current direction, so the displayed state always matches the two outputs.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p47_program.png)

## Program Explanation

![Program blocks by section](../media/p47_part01.png)

- Startup initialization, Step 1: Connect to WiFi (`YOUR_WIFI_SSID` / `YOUR_WIFI_PASSWORD`), set the web access username to `keyestudio` and password to `123456`, and declare the global variable `motorState = 0` (Stop).

![Program block section](../media/p47_part02.png)

![Program block section](../media/p47_part03.png)

- Startup initialization, Step 3: Set GPIO2 and GPIO26 as outputs and pull both LOW; PWM pin GPIO25 (channel CH0) outputs 0 to stop the motor.

![Program block section](../media/p47_part04.png)

- Startup initialization, Step 4: Create two status cards on the web page—`White LED` (icon idle, ID 1, value `OFF`) and `130 Motor` (icon idle, ID 2, value `Stop`).

![Program block section](../media/p47_part05.png)

- Web button callback (White LED / Motor Forward): The LED button only changes GPIO2; when Forward is turned on, set `motorState = 1`, first write 0 / LOW to stop the motor and wait 0.5 seconds, then write 255 / LOW, print `Motor FWD`, and display `Forward` on the status card; when Forward is turned off, only set 0 and clear both channels if `motorState == 1`, print `Motor STOP`, and display `Stop` on the status card.

![Program block section](../media/p47_part06.png)

- Web button callback (Motor Reverse): When Reverse is turned on, set `motorState = 2`; likewise, first write 0 / LOW to stop the motor and wait 0.5 seconds, then write 0 / HIGH, print `Motor REV`, and display `Reverse` on the status card; when Reverse is turned off, only set 0 and clear both channels if `motorState == 2`, print `Motor STOP`, and display `Stop` on the status card.

## Web Access Steps (Phone / Computer)

1. **Note the IP printed to the serial monitor**: Connect the power and upload the program, then open the serial monitor (baud rate 115200). Wait for the controller board to connect to WiFi. When you first see `WiFi Control Ready`, **the next line is the IP assigned to the controller board this time** (for example, `192.168.31.201`); write it down. The IP assigned may differ for each board and each connection; use the one printed this time.
2. **Connect your phone or computer to the same local network**: When using a router, connect to the same 2.4G WiFi as the controller board; when using a phone hotspot, set the hotspot to 2.4GHz and connect the device that will open the web page to that hotspot as well.
3. **Enter the IP in the browser**: Enter the IP you wrote down directly in the address bar (for example, `192.168.31.201`), without adding `http://`, a port number, or a slash.
4. **Log in**: When the login prompt appears, enter username `keyestudio` and password `123456` to see the web panel (3 button cards and 2 status cards).

## Web Page Operation Instructions

The panel contains three button cards, `White LED Switch`, `Motor Forward`, and `Motor Reverse`, and two status cards, `White LED` and `130 Motor`. The buttons use a unified state, so you do not need to stop the motor manually first:

1. **Click Motor Forward to turn it on**: The motor stops for 0.5 seconds, then runs forward at 255 / LOW; status card `Forward`, serial monitor `Motor FWD`. Click the button again to turn it off → 0 / LOW to stop; status card `Stop`.
2. **Click Motor Reverse to turn it on**: The motor stops for 0.5 seconds, then runs in reverse at 0 / HIGH; status card `Reverse`, serial monitor `Motor REV`. Click the button again to turn it off → 0 / LOW to stop; status card `Stop`.
3. **Switch direction directly**: If you click Reverse on while running forward, or Forward on while running in reverse, the program stops the motor for 0.5 seconds before switching to the new direction, without braking; clicking the other direction's “off” button at this point will not accidentally stop the current direction.

## Observed Results

![Experimental results](../media/p47_result.gif)

*Figure: Actual behavior while the program is running (animated image)*

1. After power-up, the serial monitor prints `WiFi Control Ready` and the current IP (measured as `192.168.31.201`; use the printed value); the light is off, the motor is stopped, and the status cards show “OFF” and “Stop.”
2. Connect a phone or computer to the same local network, enter that IP in the browser, and log in with `keyestudio` / `123456`; the 3 button cards and 2 status cards appear.
3. Click “White LED Switch”: the light turns on, the status card shows ON, and the serial monitor prints `LED ON`; click again to turn the light off, the status card shows OFF, and the serial monitor prints `LED OFF`.
4. Click “Motor Forward”: the motor stops for 0.5 seconds, then runs forward at full speed at 255 / LOW; the status card shows Forward and the serial monitor prints `Motor FWD`; click again to stop, clearing both channels, and the status card shows Stop.
5. Click “Motor Reverse”: the motor likewise stops for 0.5 seconds, then runs in reverse at full speed at 0 / HIGH; the status card shows Reverse and the serial monitor prints `Motor REV`; click again to stop, clearing both channels.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p47_serial.png)

*Figure: KidsBlock serial monitor output*

The web panel in the browser is shown below (the address bar contains the IP printed to the serial monitor, `192.168.31.201`; the two status cards are at the top and the three button cards are below):

![Web control panel](../media/p47_webui.png)

*Figure: Web Overview page—address bar `192.168.31.201`, `White LED` is OFF, and `130 Motor` is Stop; the three button cards below are White LED Switch, 130 Motor Forward, and 130 Motor Reverse (the screenshot uses names from an older version of the panel; the current project button names are Motor Forward and Motor Reverse, with the same functions).*

![Web panel in a mobile browser](../media/p47_webui_phone.png)

*Figure: ESP-DASH web panel open in a mobile browser—`White LED` is OFF, `130 Motor` is Stop; the button cards below are White LED Switch, 130 Motor Forward, and 130 Motor Reverse.*

## Troubleshooting and safety tips

**Problem: The ESP32 repeatedly restarts after uploading, or the webpage will not open or compilation reports an error**
Cause: Repeated restarts occur because `server.begin()` is placed before `WiFi.begin()`; starting the web service before WiFi is connected triggers an assertion. The webpage failing to open or compilation errors are mostly caused by selecting the wrong development board; “Connect to WiFi” in ESP32 37-in-1 generates a conflicting `server(80)`.
Solution: Close and reopen `.sb3`, then upload again (the project has been fixed). If errors persist, place the “Connect to WiFi” block before the web blocks; select **Smart school for ESP32** as the development board, and access the webpage using the IP printed in the serial monitor this time.

**Problem: The button can be clicked, but the light does not turn on or the motor does not rotate**
Cause: The light or motor is wired incorrectly, or “Set pin mode” was added for GPIO25, unbinding PWM, or the phone and controller board are not on the same WiFi network.
Solution: Disconnect the power and check the wiring: light S→GPIO2, motor IN+→GPIO25, IN-→GPIO26; delete the mode block for GPIO25; make sure the phone is connected to the same 2.4G network.

Safety tip: Always disconnect the power before wiring or changing wires; do not reverse-connect V and G; after powering on, do not grab the rotating shaft or insert foreign objects into moving parts; the program automatically stops for 0.5 seconds when changing direction, so do not manually short-circuit the two outputs while powered; for extended operation, it is recommended to connect an external power supply to the controller board.
