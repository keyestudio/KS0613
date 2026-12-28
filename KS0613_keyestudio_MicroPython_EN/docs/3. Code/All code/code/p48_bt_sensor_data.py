# File name: ble_sensor_data
# Function: Phone BLE UART receives flame and photoresistor values
# Compiling IDE: MicroPython (ESP32)
# Upload lib/ble_uart.py to the board first
from machine import ADC, Pin
from ble_uart import BLEUART
import time

flame = ADC(Pin(35))
flame.atten(ADC.ATTN_11DB)
light = ADC(Pin(34))
light.atten(ADC.ATTN_11DB)

ble = BLEUART("ESP32_BT_SENSOR")
print("Bluetooth sensor ready. Pair as ESP32_BT_SENSOR")
print("Waiting for BLE UART connection...")

while True:
    f = flame.read() * 1023 // 4095
    l = light.read() * 512 // 8190
    msg = "F:%d,L:%d\n" % (f, l)
    print(msg, end="")
    if ble.connected():
        ble.send(msg)
    time.sleep_ms(500)
