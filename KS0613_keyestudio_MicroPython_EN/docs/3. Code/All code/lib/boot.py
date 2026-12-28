# boot.py - first script run at power-on (MicroPython runs it on every startup)
# Purpose: set CPU to 240MHz (more stable for timing), turn off ESP-IDF debug spam,
#       then hand over to main.py to show the menu.

import gc
import machine

try:
    # default 160MHz; 240MHz makes IR decode, ultrasonic ranging and TM1650 bit-banging more accurate
    machine.freq(240000000)
except Exception:
    pass

try:
    import esp
    esp.osdebug(None)
except Exception:
    pass

gc.collect()
