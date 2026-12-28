# Project 47: WiFi-Controlled Light and Motor

## Overview

This project connects a white LED module (S to GPIO2) and a 130 motor module (IN+ to GPIO25, IN- to GPIO26) to the ESP32 PLUS to make a WiFi remote control: the development board connects to a router (STA mode) and runs a webpage service on port 80. After the device connects to the same WiFi network, visit `http://development board IP/`. The page has “LED ON / OFF” and “Motor FWD / REV / STOP” buttons. Clicking a button sends a fetch request to the corresponding path, and after performing the action, the development board returns only that item's status. The page updates locally without refreshing the whole page, and the serial output also prints items such as `LED ON` and `Motor FWD`.

## Required Components

**Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected and checked against the table before powering on.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Type-C USB Cable](../media/12600028.jpg) | ![Female-to-Female Jumper Wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS Development Board ×1 | Type-C USB Cable ×1 | Female-to-Female Jumper Wires ×7 |

| ![White LED module](../media/KS6001.jpg) | ![130 motor module](../media/KS6038.jpg) |
| :---: | :---: |
| White LED module ×1 | 130 motor module ×1 |

**Component description**: The development board is the ESP32 PLUS development board. This project uses a white LED module and a 130 motor module. WiFi uses the development board's built-in functionality, so no extra module is needed. The two modules use 7 wires in total: 3 for the white LED and 4 for the 130 motor. The motor draws a relatively high current; for extended operation, it is recommended that you add an external power supply yourself.

## How It Works

![White LED module pinout](../media/KS6001_pinout.png)

![130 motor module pinout](../media/KS6038_pinout.png)

The whole system involves three steps: **connect** (WiFi webpage service), **check** (branch according to the path), and **act** (the light and motor perform the action).

- **White LED module**: Connect S to GPIO2. When `Pin(2, Pin.OUT)` outputs 1, the light turns on; when it outputs 0, the light turns off.
- **130 motor module**: The board has an HR1124S single-channel H-bridge. IN+ is INA (GPIO25), and IN- is INB (GPIO26). The two inputs work symmetrically; neither is permanently dedicated to speed control or direction control:

| IN+ (GPIO25 / INA) | IN- (GPIO26 / INB) | Motor status |
| --- | --- | --- |
| L (PWM 0) | L | Standby, stopped |
| H (PWM 1023) | L | Full-speed forward; speed is controlled by outputting PWM on IN+ |
| L (PWM 0) | H | Full-speed reverse; speed is controlled by outputting PWM on IN- |
| H | H | Braking |

So, forward rotation means “apply PWM to IN+ and keep IN- low,” while reverse rotation means “keep IN+ low and set IN- high.” In `motor_reverse()`, setting IN+ to zero and IN- to 1 is full-speed reverse, not a program error. When changing direction, the program first clears both inputs and waits 0.5 seconds so the rotor can stop before setting the new direction.
- **WiFi webpage service**: `network.WLAN(network.STA_IF)` connects to the router and prints the assigned IP address to the serial output. `socket` listens on port 80, extracts the request path, and performs the action. Each button returns only the corresponding status JSON, updating the page locally.

| Path requested by the browser | Development board action | Serial output |
| --- | --- | --- |
| `/led_on` | Set GPIO2 output HIGH; the white LED turns on | `LED ON` |
| `/led_off` | Set GPIO2 output LOW; the white LED turns off | `LED OFF` |
| `/motor_fwd` | Clear both inputs and wait 0.5 seconds, then pull GPIO26 low and output PWM 1023 on GPIO25 for full-speed forward rotation | `Motor FWD` |
| `/motor_rev` | Clear both inputs and wait 0.5 seconds, then set GPIO25 to zero and pull GPIO26 high for full-speed reverse rotation | `Motor REV` |
| `/motor_stop` | Output 0 on GPIO25 and pull GPIO26 low; standby, stopped | `Motor STOP` |
| Other paths | No action; `/` returns the full page | `Request: path` |

In the program, after connecting to WiFi, use the webpage buttons to control the white LED module (GPIO2) and the 130 motor (IN+ GPIO25, IN- GPIO26), including turning them on and off and rotating the motor forward or in reverse.
## Wiring Instructions

Power first, then signal: connect the white LED V to the V column in the ANALOG section's io2 row (3.3V), and the 130 motor V to V in the DIGITAL section (5V). Connect both G pins to GND. Connect the white LED module S to GPIO2, and the 130 motor module IN+ to GPIO25 and IN- to GPIO26. GPIO2 is used as an indicator light, and GPIO25 and GPIO26 drive the motor. The wiring remains unchanged, and power-up is stable.

| Component Pin | Main Control Board GPIO / Power | Description |
| --- | --- | --- |
| White LED module S | GPIO2 | HIGH turns the light on; LOW turns the light off |
| White LED module V | ANALOG section, io2 row, V column (3.3V) | Module power positive; connect to the ANALOG section, io2 row, V column (3.3V) |
| White LED module G | GND | Common ground; the light will not turn on if not grounded |
| 130 motor module IN+ | GPIO25 | H-bridge input (INA); output PWM 0~1023 for speed control when rotating forward; keep LOW when reversing |
| 130 motor module IN- | GPIO26 | H-bridge input (INB); LOW combined with IN+ PWM rotates forward, and HIGH combined with IN+ LOW rotates in reverse (PWM can also be output to adjust reverse speed) |
| 130 motor module V | V (DIGITAL section, 5V) | Connect to V (5V) in the DIGITAL section as shown in the wiring diagram |
| 130 motor module G | GND | Must share a common ground with the development board |

Three common wiring mistakes:

1. **Do not reverse V/G connections**: Reversing them may destroy the module as soon as power is applied; the motor must be connected to 5V, as 3.3V cannot drive it.
2. **Do not grab the shaft after powering on**: The stall current is high; the program stops the motor and waits 0.5 seconds when changing direction, but you should still avoid repeatedly clicking back and forth between forward and reverse at high speed.
3. **The PWM duty cycle range is 0~1023**: In the code, full speed is set to 1023.

![Wiring diagram](../media/p47_wiring.png)

The figure shows the wiring arrangement. When wiring, follow the labels printed on the modules and the wiring table in this document.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p47_flowchart.png)

**Flow summary**: After connecting to WiFi and starting the server on port 80, the main loop polls accept() with a 0.2 s timeout and checks the 30 s motor fail-safe deadline (motor_stop() if no new request arrived). For a client it waits for a complete HTTP request line within a length cap and total timeout; only a valid GET path goes to handle(path) and returns the changed item as JSON (or the full page for "/"), while an invalid or incomplete request gets 400 and runs no action. Both motor_forward() and motor_reverse() first clear both H-bridge inputs (IN+ = 0, IN- = 0) and wait 0.5 s for the rotor to stop before driving the new direction.

## Example Program

This program connects the development board to a router and starts a web server. Buttons use fetch to control the light and motor, refresh only the corresponding status, and print to the serial port.

Open Thonny and copy all of the code below into it (replace `SSID` and `PASSWORD` with your 2.4GHz router information). Select the serial port corresponding to ESP32 PLUS, save the file to the development board (for example, with the filename `wifi_remote_control.py`), and then run it:

```python
# File name: wifi_remote_control
# Function: WiFi web page controls white LED (GPIO2) and 130 motor (IN+ GPIO25 / IN- GPIO26)
#           on/off and forward/reverse
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

import network
import socket
import time
from machine import Pin, PWM

SSID = "YOUR_WIFI_SSID"          # STA fallback: WiFi SSID (must be 2.4 GHz)
PASSWORD = "YOUR_WIFI_PASSWORD"  # STA fallback: WiFi password
LED_PIN = 2                      # White LED module S
MOTOR_IN_PLUS = 25               # 130 motor IN+ (INA; PWM for forward)
MOTOR_IN_MINUS = 26              # 130 motor IN- (INB; LOW forward, HIGH reverse)

led = Pin(LED_PIN, Pin.OUT, value=0)
motor_pwm = PWM(Pin(MOTOR_IN_PLUS), freq=490, duty=0)
motor_dir = Pin(MOTOR_IN_MINUS, Pin.OUT, value=0)

led_on = False
motor_state = "STOP"
motor_until_ms = 0
MOTOR_RUN_LIMIT_MS = 30000       # fail-safe: stop motor if no new request for 30 s
MAX_REQUEST_LEN = 1024
REQUEST_TIMEOUT_MS = 1000

# Connect to WiFi (STA mode)
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print("Connecting to WiFi...")
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():
        time.sleep(0.5)
ip = wlan.ifconfig()[0]
print("WiFi connected, IP:", ip)

# Without a router, replace the Connect-to-WiFi (STA mode) block above with AP mode,
# then connect the device to the ESP32PLUS hotspot and visit 192.168.4.1:
# ap = network.WLAN(network.AP_IF)
# ap.active(True)
# ap.config(essid="ESP32PLUS", authmode=network.AUTH_OPEN)
# ip = ap.ifconfig()[0]


def motor_stop():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)
    motor_dir.value(0)
    motor_state = "STOP"
    motor_until_ms = 0


def motor_forward():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)           # standby: IN+ = 0, IN- = 0
    motor_dir.value(0)
    motor_until_ms = time.ticks_add(time.ticks_ms(), MOTOR_RUN_LIMIT_MS)
    time.sleep(0.5)             # let the rotor stop before changing direction
    motor_dir.value(0)          # IN- LOW: forward
    motor_pwm.duty(1023)        # full speed
    motor_state = "FWD"


def motor_reverse():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)           # standby: IN+ = 0, IN- = 0
    motor_dir.value(0)
    motor_until_ms = time.ticks_add(time.ticks_ms(), MOTOR_RUN_LIMIT_MS)
    time.sleep(0.5)             # let the rotor stop before changing direction
    motor_dir.value(1)          # IN- HIGH with IN+ LOW: reverse full speed
    motor_state = "REV"


def build_page():
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 WiFi Remote</title></head>
<body style="text-align:center;font-family:Arial;background:#f2f4f8;">
<h2>ESP32 WiFi Remote Control</h2>
<p>White LED: <b id="led">%s</b></p>
<p>Motor: <b id="motor">%s</b></p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/led_on','led')">LED ON</button>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/led_off','led')">LED OFF</button>
</p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_fwd','motor')">Motor FWD</button>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_rev','motor')">Motor REV</button>
</p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_stop','motor')">Motor STOP</button>
</p>
<script>
function send(path, id) {
    fetch(path, {cache: "no-store"})
        .then(function(r) { return r.json(); })
        .then(function(d) { document.getElementById(id).textContent = d[id]; })
        .catch(function() {});
}
</script>
</body></html>""" % ("ON" if led_on else "OFF", motor_state)


def handle(path):
    global led_on
    if path == "/led_on":
        led.value(1)
        led_on = True
        print("LED ON")
        return '{"led": "ON"}'
    elif path == "/led_off":
        led.value(0)
        led_on = False
        print("LED OFF")
        return '{"led": "OFF"}'
    elif path == "/motor_fwd":
        motor_forward()
        print("Motor FWD")
        return '{"motor": "FWD"}'
    elif path == "/motor_rev":
        motor_reverse()
        print("Motor REV")
        return '{"motor": "REV"}'
    elif path == "/motor_stop":
        motor_stop()
        print("Motor STOP")
        return '{"motor": "STOP"}'
    return "{}"


def read_request(client):
    """Read one complete HTTP request line within a length cap and total timeout."""
    client.settimeout(0.1)
    buf = b""
    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < REQUEST_TIMEOUT_MS:
        try:
            chunk = client.recv(MAX_REQUEST_LEN - len(buf))
        except OSError:
            continue
        if not chunk:
            break
        buf += chunk
        if b"\r\n" in buf:
            return buf.split(b"\r\n", 1)[0].decode("utf-8", "ignore")
        if len(buf) >= MAX_REQUEST_LEN:
            break
    return None


def send_response(client, status, ctype, body):
    header = ("HTTP/1.1 " + status + "\r\nContent-Type: " + ctype + "\r\n"
              + "Content-Length: %d\r\n" % len(body)
              + "Cache-Control: no-store\r\n"
              + "Connection: close\r\n\r\n").encode("utf-8")
    client.sendall(header + body)


# Start the web server on port 80
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("", 80))
server.listen(3)
server.settimeout(0.2)
print("HTTP server started")

while True:
    # Fail-safe: stop the motor if no new request arrived within the run limit
    if motor_state != "STOP" and motor_until_ms:
        if time.ticks_diff(time.ticks_ms(), motor_until_ms) >= 0:
            motor_stop()
            print("Motor STOP (timeout)")

    try:
        client, addr = server.accept()
    except OSError:
        client = None

    if client:
        try:
            request = read_request(client)
            # Request line format: GET /led_on HTTP/1.1
            parts = request.split(" ") if request else []
            if len(parts) >= 2 and parts[0] == "GET" and parts[1].startswith("/"):
                path = parts[1]
                print("Request:", path)
                result = handle(path)
                if path == "/":
                    body = build_page().encode("utf-8")
                    ctype = "text/html; charset=utf-8"
                else:
                    body = result.encode("utf-8")
                    ctype = "application/json"
                send_response(client, "200 OK", ctype, body)
            else:
                print("Request: invalid")
                send_response(client, "400 Bad Request", "text/plain", b"Bad Request")
        except OSError:
            pass
        finally:
            client.close()
```

> The default mode is STA (connect to a router): the serial console prints `WiFi connected, IP:`. After connecting your device to the same WiFi network, visit `http://Main Control Board IP/`. To switch to a self-created hotspot, replace the STA section with the AP section in the comments. `network`, `socket`, and `machine` are all included with the firmware.

## Code Explanation





After connecting to WiFi, this program uses webpage buttons to control the white LED module (GPIO2) and the 130 motor (IN+ GPIO25, IN- GPIO26), including switching it on and off and changing its rotation direction.

**1. Import modules and initialize the LED and motor pins**

```python
import network
import socket
import time
from machine import Pin, PWM

SSID = "YOUR_WIFI_SSID"          # STA fallback: WiFi SSID (must be 2.4 GHz)
PASSWORD = "YOUR_WIFI_PASSWORD"  # STA fallback: WiFi password
LED_PIN = 2                      # White LED module S
MOTOR_IN_PLUS = 25               # 130 motor IN+ (INA; PWM for forward)
MOTOR_IN_MINUS = 26              # 130 motor IN- (INB; LOW forward, HIGH reverse)
```

*   Import the network module to configure the ESP32's WiFi
*   Import the socket module to set up an HTTP server
*   Import the time module for delays and timing.
*   Import Pin, PWM: control the pin levels; output PWM signals.
*   Set `SSID` and `PASSWORD` to your 2.4GHz WiFi details; `LED_PIN = 2` connects to the white LED module, `MOTOR_IN_PLUS = 25` connects to IN+ (INA), and `MOTOR_IN_MINUS = 26` connects to IN- (INB). The two inputs together determine direction and speed.
*   `led` starts at 0; `motor_pwm` uses 490Hz PWM and starts at 0; `motor_dir` starts at 0 (L/L standby stop); `led_on` and `motor_state` record the status displayed on the webpage.

**2. Connect to WiFi and Obtain an IP Address**

```python
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print("Connecting to WiFi...")
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():
        time.sleep(0.5)
ip = wlan.ifconfig()[0]
print("WiFi connected, IP:", ip)

# Without a router, replace the Connect-to-WiFi (STA mode) block above with AP mode,
# then connect the device to the ESP32PLUS hotspot and visit 192.168.4.1:
# ap = network.WLAN(network.AP_IF)
# ap.active(True)
# ap.config(essid="ESP32PLUS", authmode=network.AUTH_OPEN)
# ip = ap.ifconfig()[0]
```

*   Set STA mode and activate it; if not connected, connect using `SSID`/`PASSWORD` and check every 0.5 seconds. Print the IP address after connecting.

**3. `motor_stop()`: Stop the motor**

```python
def motor_stop():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)
    motor_dir.value(0)
    motor_state = "STOP"
    motor_until_ms = 0
```

*   `motor_stop()`: Set the IN+ duty cycle to zero and set IN- to 0 (the truth table indicates L/L standby stop); record the status as `STOP`.

**4. `motor_forward()`: Rotate the motor forward**

```python
def motor_forward():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)           # standby: IN+ = 0, IN- = 0
    motor_dir.value(0)
    motor_until_ms = time.ticks_add(time.ticks_ms(), MOTOR_RUN_LIMIT_MS)
    time.sleep(0.5)             # let the rotor stop before changing direction
    motor_dir.value(0)          # IN- LOW: forward
    motor_pwm.duty(1023)        # full speed
    motor_state = "FWD"
```

*   `motor_forward()`: First clear both IN+ and IN- (standby stop) and set a 30-second run deadline `motor_until_ms`. Wait 0.5 seconds for the rotor to stop, then set IN- LOW and output PWM 1023 on IN+ (the truth table indicates H/L forward at full speed); record the status as `FWD`.

**5. `motor_reverse()`: Reverse the motor**

```python
def motor_reverse():
    global motor_state, motor_until_ms
    motor_pwm.duty(0)           # standby: IN+ = 0, IN- = 0
    motor_dir.value(0)
    motor_until_ms = time.ticks_add(time.ticks_ms(), MOTOR_RUN_LIMIT_MS)
    time.sleep(0.5)             # let the rotor stop before changing direction
    motor_dir.value(1)          # IN- HIGH with IN+ LOW: reverse full speed
    motor_state = "REV"
```

*   `motor_reverse()`: Clear both inputs and refresh the 30-second deadline, wait 0.5 seconds for the motor to stop, then set IN+ to zero and IN- to 1 (the truth table indicates L/H reverse at full speed); record the status as `REV`. IN+ being 0 is the normal reverse input; to adjust reverse speed, change IN- to output PWM.

**6. `build_page()`: Generate buttons and a partial-refresh script**

```python
def build_page():
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 WiFi Remote</title></head>
<body style="text-align:center;font-family:Arial;background:#f2f4f8;">
<h2>ESP32 WiFi Remote Control</h2>
<p>White LED: <b id="led">%s</b></p>
<p>Motor: <b id="motor">%s</b></p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/led_on','led')">LED ON</button>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/led_off','led')">LED OFF</button>
</p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_fwd','motor')">Motor FWD</button>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_rev','motor')">Motor REV</button>
</p>
<p>
<button style="font-size:20px;padding:10px 24px;" onclick="send('/motor_stop','motor')">Motor STOP</button>
</p>
<script>
function send(path, id) {
    fetch(path, {cache: "no-store"})
        .then(function(r) { return r.json(); })
        .then(function(d) { document.getElementById(id).textContent = d[id]; })
        .catch(function() {});
}
</script>
</body></html>""" % ("ON" if led_on else "OFF", motor_state)
```

*   Insert `build_page()` as the current status and bind `onclick="send(...)"` to the buttons; JS uses `fetch` to request an action path, changing only `#led` or `#motor`, without reloading the page.

**7. `handle(path)`: Execute actions and return the corresponding status**

```python
def handle(path):
    global led_on
    if path == "/led_on":
        led.value(1)
        led_on = True
        print("LED ON")
        return '{"led": "ON"}'
    elif path == "/led_off":
        led.value(0)
        led_on = False
        print("LED OFF")
        return '{"led": "OFF"}'
    elif path == "/motor_fwd":
        motor_forward()
        print("Motor FWD")
        return '{"motor": "FWD"}'
    elif path == "/motor_rev":
        motor_reverse()
        print("Motor REV")
        return '{"motor": "REV"}'
    elif path == "/motor_stop":
        motor_stop()
        print("Motor STOP")
        return '{"motor": "STOP"}'
    return "{}"
```

*   `handle(path)` dispatches according to the path and returns only that item's status JSON (such as `{"led": "ON"}` or `{"motor": "FWD"}`); an unknown path returns `{}`.

**8. Start the HTTP server**

```python
# Start the web server on port 80
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("", 80))
server.listen(3)
server.settimeout(0.2)
print("HTTP server started")
```

*   Create a TCP socket, bind it to port 80, and listen for browser requests.

**9. `read_request()` and `send_response()`: Wait for a complete request line and send a response**

```python
def read_request(client):
    """Read one complete HTTP request line within a length cap and total timeout."""
    client.settimeout(0.1)
    buf = b""
    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < REQUEST_TIMEOUT_MS:
        try:
            chunk = client.recv(MAX_REQUEST_LEN - len(buf))
        except OSError:
            continue
        if not chunk:
            break
        buf += chunk
        if b"\r\n" in buf:
            return buf.split(b"\r\n", 1)[0].decode("utf-8", "ignore")
        if len(buf) >= MAX_REQUEST_LEN:
            break
    return None


def send_response(client, status, ctype, body):
    header = ("HTTP/1.1 " + status + "\r\nContent-Type: " + ctype + "\r\n"
              + "Content-Length: %d\r\n" % len(body)
              + "Cache-Control: no-store\r\n"
              + "Connection: close\r\n\r\n").encode("utf-8")
    client.sendall(header + body)
```

*   `read_request()` accumulates fragments, up to 1024 bytes and 1000 milliseconds, and returns the request line only after reading `\r\n`; on timeout or excessive length, it returns `None`.
*   `send_response()` sends responses uniformly with length and no-cache headers; on failure, return an error with status 400.

**10. Main loop: Stop the motor on timeout after connection loss and respond to button requests**

```python
while True:
    # Fail-safe: stop the motor if no new request arrived within the run limit
    if motor_state != "STOP" and motor_until_ms:
        if time.ticks_diff(time.ticks_ms(), motor_until_ms) >= 0:
            motor_stop()
            print("Motor STOP (timeout)")

    try:
        client, addr = server.accept()
    except OSError:
        client = None

    if client:
        try:
            request = read_request(client)
            # Request line format: GET /led_on HTTP/1.1
            parts = request.split(" ") if request else []
            if len(parts) >= 2 and parts[0] == "GET" and parts[1].startswith("/"):
                path = parts[1]
                print("Request:", path)
                result = handle(path)
                if path == "/":
                    body = build_page().encode("utf-8")
                    ctype = "text/html; charset=utf-8"
                else:
                    body = result.encode("utf-8")
                    ctype = "application/json"
                send_response(client, "200 OK", ctype, body)
            else:
                print("Request: invalid")
                send_response(client, "400 Bad Request", "text/plain", b"Bad Request")
        except OSError:
            pass
        finally:
            client.close()
```

*   Check the connection-loss deadline at the start of each iteration: if the motor is running and there has been no new valid request for 30 seconds, `motor_stop()` and print `Motor STOP (timeout)`.
*   `accept()` has a 0.2-second timeout; when there is no request, catch `OSError` and return to the start to check the timeout again.
*   The client must use `read_request()` to retrieve the complete request line; only a valid `GET /path` calls `handle(path)`, `/` returns the full page, and all others return a status JSON; invalid or incomplete requests return 400 and do not execute any actions.

## Experiment Results
![Experiment Results](../media/p47_result.gif)

*Figure: Actual behavior while the program is running (animated)*

1. The serial port (the Shell at the bottom of Thonny) prints `Connecting to WiFi...`, `WiFi connected, IP: actual IP` (as shown in the photo `10.150.187.75`), and `HTTP server started`; at this point, the light is off and the motor is not running.
2. Connect the device to the same WiFi network, then visit `http://actual IP/` in your phone's browser: the page displays `ESP32 WiFi Remote Control`, initially showing `White LED: OFF` and `Motor: STOP`, with five buttons below: `LED ON`, `LED OFF`, `Motor FWD`, `Motor REV`, and `Motor STOP`.
3. Click “LED ON”: only the LED status changes to ON (the page does not reload), the white LED lights up, and the serial port prints `Request: /led_on` and `LED ON`; click “LED OFF” to turn it off, and `LED OFF` is printed.
4. Click “Motor FWD”: only the Motor status changes to `FWD` (the page does not reload), the motor runs at full speed, and the serial port prints `Motor FWD`; click “Motor REV” to display `REV`, first clear both outputs to stop the motor for 0.5 seconds, then reverse it, and print `Motor REV`; click “Motor STOP” to display `STOP`, the motor stops, and `Motor STOP` is printed.
5. Enter `http://actual IP/abc` in the address bar: the serial port prints `Request: /abc`, returns `{}`, and the LED and motor remain in their previous states.
6. After clicking “Motor FWD,” do nothing else; after more than 30 seconds, the motor will stop automatically, the serial port prints `Motor STOP (timeout)`, and after the page refreshes, it displays `STOP`.

![Mobile browser web interface](../media/p47_webui.png)

*Figure: Web interface tested in a mobile browser (LED and motor control buttons)*

![Thonny serial output](../media/p47_serial.png)

*Figure: Serial output measured in the Thonny Shell window*

## Common Problems and Safety Tips

**Problem: The serial port prints `Connecting to WiFi...` and then stops**
Cause: The WiFi name or password was entered incorrectly; the router is 5 GHz or has MAC filtering enabled.
Solution: Check `SSID` and `PASSWORD` (case-sensitive), confirm it is 2.4G, then replace them with the actual values and run again.

**Problem: The button responds and the serial output appears, but the light does not turn on**
Cause: S is not connected to GPIO2, V/G are reversed, or this batch of modules lights up at a LOW level.
Solution: With the power off, check S → GPIO2, V → V, and G → GND. If the wiring is correct but the light still does not turn on, swap `led.value(1)` and `led.value(0)`.

**Problem: The motor does not turn or only jerks once after tapping “Motor FWD”**
Cause: The motor's V is connected to 3.3V, IN+/IN- are wired incorrectly, or there is no common ground.
Solution: Check that V → V (5V), G → GND, IN+ → GPIO25, and IN- → GPIO26. If the direction is reversed, turn off the power and swap IN+ and IN-.

**Problem: The motor stops automatically after running for a while, and prints `Motor STOP (timeout)`**
Reason: No new valid request is received within 30 seconds, so the stop-on-connection-loss protection is activated.
Solution: This is normal behavior; tap FWD/REV again. To run for longer, increase `MOTOR_RUN_LIMIT_MS`.

Safety reminder: Always disconnect the power before wiring or changing wires; do not reverse the power and ground connections; after powering on, do not hold the rotating shaft or put foreign objects into moving parts; for extended operation, connect an external power supply to the development board.
