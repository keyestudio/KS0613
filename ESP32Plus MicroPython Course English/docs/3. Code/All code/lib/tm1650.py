# File name: tm1650.py
# Function: TM1650 4-digit 7-seg display driver (2 wires: CLK / DIO, NOT standard I2C)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin
import time

# segment codes: 0~9 (common-cathode, bit0=a ... bit6=g, bit7=dp)
NUM = (0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F)
# digit register addresses: DIG[0]=ones ... DIG[3]=thousands
DIG = (0x6E, 0x6C, 0x6A, 0x68)

ADDR_DIS = 0x48  # display mode command
ADDR_KEY = 0x49  # key read command (unused)

ACK_POLL_US = 10      # poll interval while waiting for DIO to be pulled low
ACK_TIMEOUT_US = 100  # ACK must arrive within the 9th clock window

BRIGHT_DARKEST = 0
BRIGHT_TYPICAL = 2
BRIGHTEST = 7


class TM1650:
    def __init__(self, clk_pin, dio_pin, brightness=BRIGHT_TYPICAL):
        self.clk = Pin(clk_pin, Pin.OUT, value=1)
        self.dio_pin = dio_pin
        self.dio = Pin(dio_pin, Pin.OUT, value=1)
        # DisplayCommand: bit7-4 brightness, bit3 segment mode(0=8seg), bit0 on/off
        self.cmd = (brightness << 4) | 0x01
        self.dot = [0, 0, 0, 0]
        for d in range(4):
            self._clear_bit(d)

    def _write_byte(self, data):
        for _ in range(8):
            self.dio.value(1 if (data & 0x80) else 0)
            self.clk.value(0)
            time.sleep_us(100)
            self.clk.value(1)
            time.sleep_us(100)
            self.clk.value(0)
            data <<= 1

    def _start(self):
        self.dio.value(1)
        self.clk.value(1)
        time.sleep_us(100)
        self.dio.value(0)

    def _ack(self):
        self.clk.value(0)
        time.sleep_us(ACK_POLL_US)
        self.dio = Pin(self.dio_pin, Pin.IN)
        waited = 0
        ack = False
        while waited < ACK_TIMEOUT_US:
            if self.dio.value() == 0:
                ack = True
                break
            time.sleep_us(ACK_POLL_US)
            waited += ACK_POLL_US
        self.clk.value(1)
        time.sleep_us(ACK_POLL_US)
        self.clk.value(0)
        self.dio = Pin(self.dio_pin, Pin.OUT, value=1)
        if not ack:
            raise OSError("TM1650 ACK timeout")
        return True

    def _stop(self):
        self.dio.value(0)
        self.clk.value(1)
        time.sleep_us(100)
        self.dio.value(1)

    def _set_brightness(self, b):
        self.cmd = (self.cmd & 0x0F) | ((b & 7) << 4)

    def _display_bit(self, digit, seg):
        # apply display control first; stop the transaction on any missing ACK
        self._start()
        try:
            self._write_byte(ADDR_DIS)
            self._ack()
            self._write_byte(self.cmd)
            self._ack()
        except OSError:
            self._stop()
            raise
        self._stop()
        # write one digit's segment data
        self._start()
        try:
            self._write_byte(DIG[digit])
            self._ack()
            if self.dot[digit]:
                seg |= 0x80
            self._write_byte(seg)
            self._ack()
        except OSError:
            self._stop()
            raise
        self._stop()

    def _clear_bit(self, digit):
        self._display_bit(digit, 0x00)

    def set_dot(self, digit, on):
        """digit: 0=ones ... 3=thousands; on: 0/1"""
        self.dot[digit] = 1 if on else 0

    def set_brightness(self, b):
        """b: 0(darkest) ~ 7(brightest)"""
        self._set_brightness(b)

    def show(self, number):
        """Show integer 0~9999; leading zeros blanked."""
        n = number % 10000
        top = 0
        t = n
        for d in range(4):
            if t >= 10:
                top += 1
                t //= 10
            else:
                break
        for d in range(4):
            digit = n % 10
            if d > top:
                self._clear_bit(d)
            else:
                self._display_bit(d, NUM[digit])
            n //= 10
