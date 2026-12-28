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