# File name: 4digit_display
# Function: Counts 1 to 9999, one step per second, then stops
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from tm1650 import TM1650
import time

CLK_PIN, DIO_PIN = 22, 21

display = TM1650(CLK_PIN, DIO_PIN)

print("4 bit 7-seg stopwatch start")
for n in range(1, 10000):
    display.show(n)
    print("count = " + str(n))
    time.sleep(1)
