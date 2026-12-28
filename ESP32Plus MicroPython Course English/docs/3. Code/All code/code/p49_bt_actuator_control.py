# File name: ble_actuator_control
# Function: Phone BLE UART controls 9G servo and vibration motor
# Compiling IDE: MicroPython (ESP32)
# Upload lib/ble_uart.py to the board first
# Commands: a=0deg b=90deg c=180deg d=vibration ON e=vibration OFF s=stop all
from machine import Pin, PWM
from ble_uart import BLEUART
import time

servo = PWM(Pin(13), freq=50)
vib = Pin(25, Pin.OUT)

def set_angle(angle):
    servo.duty(25 + angle * 103 // 180)

def stop_all():
    vib.value(0)
    set_angle(90)

ble = BLEUART("ESP32_BT_CTRL")

def on_receive(data):
    cmd = data.decode().strip()
    print("CMD:", cmd)
    if cmd == "a":
        set_angle(0)
    elif cmd == "b":
        set_angle(90)
    elif cmd == "c":
        set_angle(180)
    elif cmd == "d":
        vib.value(1)
    elif cmd == "e":
        vib.value(0)
    elif cmd == "s":
        stop_all()

def on_disconnect():
    # Last central disconnected: vibration must not stay on; servo keeps its last angle
    vib.value(0)
    print("BLE disconnected: vibration off, servo holds last angle")

ble.on_receive(on_receive)
ble.on_disconnect(on_disconnect)
stop_all()
print("Waiting for BLE UART commands...")

while True:
    time.sleep_ms(100)
