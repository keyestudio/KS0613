# Project 46: WiFi Light and Distance Meter

## Overview

This project uses a photoresistor module (S connected to GPIO35 analog input) and an ultrasonic sensor (Trig connected to GPIO5, Echo connected to GPIO13) to build a WiFi light and distance meter: the ESP32 PLUS connects to a router (STA mode) and hosts a web server on port 80. It reads both sensors and prints `Light: Light value | Dist: Distance cm` to the serial monitor every 1 second. When a device is connected to the same WiFi network, visit `http://development board IP/` to view the light and distance on the webpage. On a phone, only the values are updated; the entire page is not refreshed.

## Required Components

**Do not plug in the Type-C USB cable yet**. Wait until all the wires are connected and you have checked them against the table before powering on; the photoresistor module is ready to measure as soon as it is connected and does not need to warm up.

| ![ESP32 PLUS Development Board](../media/ESP32PLUS_board.png) | ![Type-C USB Cable](../media/12600028.jpg) | ![Female-to-Female Jumper Wires](../media/10220007.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS Development Board ×1 | Type-C USB Cable ×1 | Female-to-Female Jumper Wires ×7 |

| ![Photoresistor Module](../media/KS6026.jpg) | ![Ultrasonic Sensor Module](../media/MD0017.jpg) |
| :---: | :---: |
| Photoresistor Module ×1 | Ultrasonic Sensor Module ×1 |

**Component Description**: The main control board is the ESP32 PLUS development board. This project uses a photoresistor module and an ultrasonic sensor module. WiFi uses the built-in function of the main control board, so no additional module is needed. The two modules use 7 wires in total: 3 for the photoresistor and 4 for the ultrasonic sensor. For long-term operation, we recommend adding an external power supply yourself.

## How It Works

![Photoresistor Module Pin Diagram](../media/KS6026_pinout.png)

![Photoresistor Module](../media/KS6026.jpg)

![Ultrasonic Sensor Pin Diagram](../media/MD0017_pinout.png)

![Ultrasonic sensor principle](../media/MD0017-1.gif)

The entire system does two things: **measure** (light level and distance) and **transmit** (WiFi web service).

- **Photoresistor module**: The small round disk with a zigzag pattern in the middle is a photoresistor (GL5528 type). The brighter the light, the lower its resistance. The module connects the photoresistor in series with a fixed resistor to form a voltage divider, and the S pin outputs an analog voltage that varies with the light level. The program uses `ADC(Pin(35))` to read it and `light.read() * 512 // 8190` to convert it to a light level from 0 to 256: shining a flashlight makes the value increase, and covering it with your hand makes the value decrease.
- **Ultrasonic sensor**: Trig (GPIO5) is given a 10-microsecond HIGH level, and the module emits 40kHz ultrasonic waves. After they hit an obstacle and bounce back, Echo (GPIO13) outputs a HIGH level. The duration of the HIGH level is the time for the sound to travel “there and back.” Distance (cm) ≈ echo duration in microseconds × 0.0343 ÷ 2.
- **WiFi web service**: `network.WLAN(network.STA_IF)` connects to the router and prints the assigned IP address to the serial console. `socket` listens on port 80; when it receives `/`, it returns the entire HTML page; when it receives `/data`, it returns only JSON data. Every 1 second, the page uses `fetch("/data")` to update only the light level and distance values, without reloading the entire page.

The main loop reads once every 1 second and prints one line. When it receives `/data`, it immediately rereads the sensors and then returns JSON.

Safety notice: Disconnect the power before wiring. Do not reverse the power and ground connections. Do not connect signal wires to the positive power terminal.

Import Pin, ADC, and time_pulse_us: control pin levels; read analog values; measure pulse widths.
## Wiring Instructions

Connect power first, then the signal wires: Connect the photoresistor V to 5V in the POWER area, the ultrasonic sensor VCC to V in the DIGITAL area (5V), and GND to GND. Connect the photoresistor S to GPIO35. Connect the ultrasonic sensor Trig to GPIO5 and Echo to GPIO13. These pins were all used in earlier lessons (Projects 15 and 24), and they are stable when powered on.

| Component Pin | Main Control Board GPIO / Power | Description |
| --- | --- | --- |
| Photoresistor Module S | GPIO35 | Analog input (ADC1); outputs a voltage that varies with the light level |
| Photoresistor Module V | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V), matching the module's 5V power supply |
| Photoresistor Module G | GND | Share a common ground; without a ground connection, readings will be erratic |
| Ultrasonic Sensor VCC | V (DIGITAL area, 5V) | Connect to V (5V) in the DIGITAL area as shown in the wiring diagram |
| Ultrasonic Sensor GND | GND | Must share a common ground with the main control board |
| Ultrasonic Sensor Trig | GPIO5 | The main control board outputs the trigger pulse |
| Ultrasonic Sensor Echo | GPIO13 | The module sends the echo pulse width back to the main control board |

Three common wiring mistakes:

1. **The ultrasonic sensor must be connected to 5V**: Connecting it to 3.3V can make the distance readings jump around.
2. **Do not reverse V and G**: Reversing them may destroy the module as soon as it is powered on. The photoresistor S pin outputs an analog voltage; connect it directly to GPIO35 without adding a resistor.
3. **Face the photosensitive surface upward**: The round disk of the photoresistor should face the light being measured. Covering it with your hand or shining a flashlight on it should produce a noticeable change.

![Wiring Diagram](../media/p46_wiring.png)

The figure shows the wiring arrangement. When wiring, follow the labels printed on the modules and the wiring table in this document.

## Program Flowchart

The diagram below is drawn from the actual execution flow of the sample program: start at Start and follow the arrows through each decision, branch and loop.

![Program flowchart](../media/p46_flowchart.png)

**Flow summary**: On boot it connects to WiFi and starts a web server on port 80, then one loop handles both jobs: every full 1 s it re-samples light and distance; every pass it accepts a browser request and waits for a complete HTTP request line within a length cap and total timeout — a valid GET returns the full page for "/" or freshly sampled JSON for "/data" (400 Bad Request otherwise) so the phone page updates values only; with no request the 0.2 s accept timeout keeps polling.

## Example Program

This program connects the main control board to the router and starts a web service, sampling once every 1 second. A `/data` request immediately rereads the sensors, and the phone updates only the values on the page.

Open Thonny and copy all the code below into it (replace `SSID` and `PASSWORD` with your 2.4GHz router information). Select the serial port for the ESP32 PLUS, save the file to the development board (for example, with the filename `wifi_light_distance.py`), and then run it:

```python
# File name: wifi_light_distance
# Function: ESP32 WiFi web page shows light level and ultrasonic distance
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

import network
import socket
import time
from machine import Pin, ADC, time_pulse_us

SSID = "YOUR_WIFI_SSID"          # STA fallback: WiFi SSID (must be 2.4 GHz)
PASSWORD = "YOUR_WIFI_PASSWORD"  # STA fallback: WiFi password

LIGHT_PIN = 35                   # Photoresistor module S (signal pin, analog input ADC1)
TRIG_PIN, ECHO_PIN = 5, 13       # Ultrasonic Trig / Echo

light = ADC(Pin(LIGHT_PIN))
light.atten(ADC.ATTN_11DB)
trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)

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


def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:
        return 0
    return duration * 17 // 1000


def read_light():
    return light.read() * 512 // 8190


def build_page():
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 WiFi Light Distance</title></head>
<body style="text-align:center;font-family:Arial;background:#f2f4f8;">
<h2>ESP32 WiFi Light and Distance</h2>
<p>Light: <b id="light">0</b></p>
<p>Distance: <b id="dist">0</b> cm</p>
<p style="color:#888;">Auto update every 1 second</p>
<script>
function update() {
    fetch("/data", {cache: "no-store"})
        .then(function(r) { return r.json(); })
        .then(function(d) {
            document.getElementById("light").textContent = d.light;
            document.getElementById("dist").textContent = d.dist;
        })
        .catch(function() {});
}
setInterval(update, 1000);
update();
</script>
</body></html>"""


def build_data(l, d):
    return '{"light": %d, "dist": %d}' % (l, d)


MAX_REQUEST_LEN = 1024
REQUEST_TIMEOUT_MS = 1000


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

l = 0
d = 0
last_read = time.ticks_add(time.ticks_ms(), -1000)

while True:
    # Read the photoresistor and ultrasonic sensor every 1 s and print to Serial
    if time.ticks_diff(time.ticks_ms(), last_read) >= 1000:
        l = read_light()
        d = read_distance_cm()
        print("Light:", l, "| Dist:", d, "cm")
        last_read = time.ticks_ms()

    # Wait for a browser request (0.2 s timeout, then go back and check whether to refresh data)
    try:
        client, addr = server.accept()
    except OSError:
        client = None

    if client:
        try:
            request = read_request(client)
            parts = request.split(" ") if request else []
            if len(parts) >= 2 and parts[0] == "GET" and parts[1].startswith("/"):
                path = parts[1]
                print("Request:", path)
                if path == "/data":
                    l = read_light()
                    d = read_distance_cm()
                    body = build_data(l, d).encode("utf-8")
                    ctype = "application/json"
                else:
                    body = build_page().encode("utf-8")
                    ctype = "text/html; charset=utf-8"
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





After connecting to WiFi, this program displays the light level and distance on a web page. It samples once every 1 second, and the phone updates only the returned data every 1 second without refreshing the entire page.

**1. Import modules and initialize the light sensor and ultrasonic sensor pins**

```python
import network
import socket
import time
from machine import Pin, ADC, time_pulse_us

SSID = "YOUR_WIFI_SSID"          # STA fallback: WiFi SSID (must be 2.4 GHz)
PASSWORD = "YOUR_WIFI_PASSWORD"  # STA fallback: WiFi password

LIGHT_PIN = 35                   # Photoresistor module S (signal pin, analog input ADC1)
TRIG_PIN, ECHO_PIN = 5, 13       # Ultrasonic Trig / Echo

light = ADC(Pin(LIGHT_PIN))
light.atten(ADC.ATTN_11DB)
trig = Pin(TRIG_PIN, Pin.OUT, value=0)
echo = Pin(ECHO_PIN, Pin.IN)

# Connect to WiFi (STA mode)
```

*   Import the network module to configure the ESP32's WiFi
*   Import the socket module to set up an HTTP server
*   Import the time module for delays and timing.
*   Import Pin, ADC, and time_pulse_us: control pin levels; read analog values; measure pulse widths.
*   Enter the 2.4 GHz WiFi name and password in `SSID` and `PASSWORD`; connect the photoresistor to `LIGHT_PIN = 35` and the ultrasonic sensor to `TRIG_PIN, ECHO_PIN = 5, 13`.
*   Set `light` as an analog input and expand its range; initialize `trig` to 0 as an output, and set `echo` as an input.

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

*   Set and activate STA mode; if not connected, connect using `SSID`/`PASSWORD`, check every 0.5 seconds, and print the IP after connecting.
*   `time.sleep(0.5)`: wait 0.5 seconds; use this for connection polling or as the main loop interval.

**3. `read_distance_cm()`: Ultrasonic Distance Measurement**

```python
def read_distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:
        return 0
    return duration * 17 // 1000
```

*   `read_distance_cm()`: send a 10µs trigger pulse; `time_pulse_us(echo, 1, 30000)` measures the echo time; on timeout, return 0; otherwise, `duration * 17 // 1000` gives the distance in centimeters.

**4. `read_light()`: Convert the Light Reading**

```python
def read_light():
    return light.read() * 512 // 8190
```

*   `read_light()`: use `light.read() * 512 // 8190` to convert the raw value of 0~4095 into a light value of 0~256 (256 when the raw value is 4095).

**5. `build_page()` and `build_data()`: Web Page and Data Interface**

```python
def build_page():
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 WiFi Light Distance</title></head>
<body style="text-align:center;font-family:Arial;background:#f2f4f8;">
<h2>ESP32 WiFi Light and Distance</h2>
<p>Light: <b id="light">0</b></p>
<p>Distance: <b id="dist">0</b> cm</p>
<p style="color:#888;">Auto update every 1 second</p>
<script>
function update() {
    fetch("/data", {cache: "no-store"})
        .then(function(r) { return r.json(); })
        .then(function(d) {
            document.getElementById("light").textContent = d.light;
            document.getElementById("dist").textContent = d.dist;
        })
        .catch(function() {});
}
setInterval(update, 1000);
update();
</script>
</body></html>"""


def build_data(l, d):
    return '{"light": %d, "dist": %d}' % (l, d)
```

*   `build_page()` returns a web page containing `id="light"` and `id="dist"`; JS uses `setInterval` every 1 second to `fetch("/data")` and update only the two values, without reloading the entire page; `build_data(l, d)` returns only `{"light": ..., "dist": ...}`.

**6. Start an HTTP Server on Port 80**

```python
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("", 80))
server.listen(3)
server.settimeout(0.2)
print("HTTP server started")

l = 0
d = 0
last_read = time.ticks_add(time.ticks_ms(), -1000)
```

*   Create a TCP socket, allow address reuse, bind to port 80, and listen for 3 connections; `settimeout(0.2)` keeps `accept()` from blocking for a long time.
*   `l` and `d` store the most recent readings; set `last_read` to 1 second earlier to ensure an immediate sample upon entering the loop.

**7. `read_request()` and `send_response()`: Wait for a Complete Request Line and Send a Response**

```python
MAX_REQUEST_LEN = 1024
REQUEST_TIMEOUT_MS = 1000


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

*   `read_request()` accumulates `recv()` data up to the `MAX_REQUEST_LEN = 1024`-byte limit and within the `REQUEST_TIMEOUT_MS = 1000`-millisecond total timeout, until it reads `\r\n` at the end of the request line, then returns; fragments arriving separately can be joined, while a timeout or excessive length returns `None`.
*   `send_response()` adds `Content-Type`, `Content-Length`, `Cache-Control: no-store`, and `Connection: close` uniformly, then sends them in one `sendall`; only a valid `GET /path` returns 200, while an invalid or incomplete request returns 400 and performs no action.

**8. Main Loop: Sample Every 1 Second and Respond to Browser Requests**

```python
while True:
    # Read the photoresistor and ultrasonic sensor every 1 s and print to Serial
    if time.ticks_diff(time.ticks_ms(), last_read) >= 1000:
        l = read_light()
        d = read_distance_cm()
        print("Light:", l, "| Dist:", d, "cm")
        last_read = time.ticks_ms()

    # Wait for a browser request (0.2 s timeout, then go back and check whether to refresh data)
    try:
        client, addr = server.accept()
    except OSError:
        client = None

    if client:
        try:
            request = read_request(client)
            parts = request.split(" ") if request else []
            if len(parts) >= 2 and parts[0] == "GET" and parts[1].startswith("/"):
                path = parts[1]
                print("Request:", path)
                if path == "/data":
                    l = read_light()
                    d = read_distance_cm()
                    body = build_data(l, d).encode("utf-8")
                    ctype = "application/json"
                else:
                    body = build_page().encode("utf-8")
                    ctype = "text/html; charset=utf-8"
                send_response(client, "200 OK", ctype, body)
            else:
                print("Request: invalid")
                send_response(client, "400 Bad Request", "text/plain", b"Bad Request")
        except OSError:
            pass
        finally:
            client.close()
```

*   The main loop repeatedly executes the indented statements until power is disconnected or the board is reset.
*   Every 1 second, call `read_light()` and `read_distance_cm()` to update `l` and `d` and print them to the Shell.
*   `server.accept()` has a 0.2-second timeout: when there is no request, catch `OSError`, set `client` to empty, and move on to check whether it is time to refresh the data.
*   When there is a browser connection, first use `read_request()` to wait for a complete request line; only `GET /path` is valid. Get `parts[1]`: `/data` immediately rereads both sensors before returning JSON, while all others return the full HTML page; an invalid or incomplete request returns 400, and after sending one `sendall`, close the connection.

## Experiment Results
![Experiment Results](../media/p46_result.gif)

*Figure: Actual behavior while the program is running (animated)*

1. The serial port (the Shell at the bottom of Thonny) prints `Connecting to WiFi...`, `WiFi connected, IP: actual IP`, and `HTTP server started` (the photographed IP is `10.150.187.75`).
2. Connect the device and phone to the same WiFi, then visit `http://actual IP/` in the phone's browser: the page displays `ESP32 WiFi Light and Distance` and loads only once; the photographed display shows `Light: 189` and `Distance: 42 cm`, with `Auto update every 1 second` shown below. The Light and Distance values update locally every 1 second, with no full-page flicker.
3. The serial port prints `Light: light value | Dist: distance cm` every 1 second (the photographed readings are `Light: 180 | Dist: 56 cm` and `Light: 149 | Dist: 8 cm`); shine a flashlight on the photoresistor, and the web page's light value and serial `Light` increase noticeably; cover the round sensor with your hand, and the value decreases.
4. Slowly move your palm or a piece of cardboard closer to the ultrasonic probe: the distance shown on the web page and serial port decreases together.

![Phone Browser Web Interface](../media/p46_webui.jpg)

*Figure: Web page measured in a phone browser (Light and Distance update locally every second)*

![Thonny Serial Output](../media/p46_serial.png)

*Figure: Serial output measured in the Thonny Shell window*

## Common Problems and Safety Tips

**Problem: The serial port prints `Connecting to WiFi...` and then stops**
Cause: The WiFi name or password was entered incorrectly; the router is 5 GHz or has MAC filtering enabled.
Solution: Check `SSID` and `PASSWORD` (case-sensitive), confirm it is 2.4G, then replace them with the actual values and run again.

**Problem: The webpage will not open, keeps loading, or says it cannot be reached**
Cause: The device is not connected to the same WiFi network, mobile data is being used, or the IP address was copied incorrectly.
Solution: Connect the device to the same 2.4GHz WiFi network, turn off mobile data, and visit `http://actual IP/` using the actual IP printed in the serial output.

**Problem: The distance stays at 0, or the light level never changes**
Cause: A distance reading of 0 is usually due to Trig/Echo being connected incorrectly, no 5V power, or an object being too close; an unchanged light reading is usually because S is not connected to GPIO35, V/G are reversed, or the light itself is not changing.
Solution: Check Trig → GPIO5, Echo → GPIO13, photoresistor S → GPIO35, and V/G. Shine a flashlight on the sensor and cover the round photoresistor disc with your hand to observe changes in the light reading. Place an obstacle 5–30 cm away to test the distance.

Safety notice: Disconnect the power before wiring. Do not reverse the power and ground connections. Do not connect signal wires to the positive power terminal.
