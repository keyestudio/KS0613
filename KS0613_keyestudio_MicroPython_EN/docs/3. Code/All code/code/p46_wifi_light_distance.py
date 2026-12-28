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
