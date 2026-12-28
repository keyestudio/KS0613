# File name: dht11
# Function: Prints temperature and humidity every 2s
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import dht
import time

sensor = dht.DHT11(Pin(33))

time.sleep(1)
print("DHT11 ready!")
while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        print("Temp: {} C  Humidity: {} %RH".format(t, h))
    except OSError:
        pass
    time.sleep(2)
