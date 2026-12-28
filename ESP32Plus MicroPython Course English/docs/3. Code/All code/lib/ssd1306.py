# -*- coding: utf-8 -*-
# ssd1306.py - SSD1306 / SSD1315 OLED driver (I2C interface, 128x64 / 128x32)
#
# Applies to: ESP32 PLUS sensor kit course, project 10 (p10_oled)
#       (project 47 has its own driver and does not use this file)
#
# Usage:
#     from machine import I2C, Pin
#     import ssd1306
#     i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
#     oled = ssd1306.SSD1306_I2C(128, 64, i2c)      # default address 0x3C; some modules use 0x3D
#     oled.fill(0)
#     oled.text("KEYES OLED", 0, 0)
#     oled.show()
#
# Note: inherits framebuf.FrameBuffer, so text / fill / pixel / hline /
#       vline / rect / fill_rect / blit / scroll / invert / line and other methods
#       are all provided by the firmware's built-in framebuf; this file only flushes the framebuffer to the screen.
#       buffer format MONO_VLSB, matching the SSD1306 GDDRAM page layout.

import framebuf
import time

# ---- common command bytes (SSD1306 datasheet section 10.x)----
_SET_CONTRAST        = 0x81
_SET_ENTIRE_ON       = 0xA4
_SET_NORM_INV        = 0xA6
_SET_DISP            = 0xAE
_SET_MEM_ADDR        = 0x20
_SET_COL_ADDR        = 0x21
_SET_PAGE_ADDR       = 0x22
_SET_DISP_START_LINE = 0x40
_SET_SEG_REMAP       = 0xA0
_SET_MUX_RATIO       = 0xA8
_SET_COM_OUT_DIR     = 0xC0
_SET_DISP_OFFSET     = 0xD3
_SET_COM_PIN_CFG     = 0xDA
_SET_DISP_CLK_DIV    = 0xD5
_SET_PRECHARGE       = 0xD9
_SET_VCOM_DESEL      = 0xDB
_SET_CHARGE_PUMP     = 0x8D


class SSD1306(framebuf.FrameBuffer):
    """SSD1306 base class: handles commands and framebuffer layout only, independent of I2C or SPI."""

    def __init__(self, width, height, external_vcc):
        self.width = width
        self.height = height
        self.external_vcc = external_vcc
        self.pages = height // 8
        self.buffer = bytearray(self.pages * width)
        super().__init__(self.buffer, width, height, framebuf.MONO_VLSB)
        self.init_display()

    # ---- power-on init sequence: follow datasheet order, or screen may stay dark or show artifacts ----
    def init_display(self):
        for cmd in (
            _SET_DISP | 0x00,            # 0xAE display off (off during configuration)
            _SET_MEM_ADDR, 0x00,         # horizontal addressing mode
            _SET_DISP_START_LINE | 0x00, # display start line = 0
            _SET_SEG_REMAP | 0x01,       # column address 127 -> SEG0 (left-right direction)
            _SET_MUX_RATIO, self.height - 1,
            _SET_COM_OUT_DIR | 0x08,     # scan direction: COM[N-1] -> COM0 (top-bottom direction)
            _SET_DISP_OFFSET, 0x00,
            _SET_COM_PIN_CFG, 0x02 if self.height == 32 else 0x12,
            _SET_DISP_CLK_DIV, 0x80,
            _SET_PRECHARGE, 0x22 if self.external_vcc else 0xF1,
            _SET_VCOM_DESEL, 0x30,       # 0.83 x VCC
            _SET_CONTRAST, 0xFF,         # contrast (brightness)
            _SET_ENTIRE_ON,              # 0xA4 output follows RAM
            _SET_NORM_INV,               # 0xA6 normal display (not inverted)
            _SET_CHARGE_PUMP, 0x10 if self.external_vcc else 0x14,
            _SET_DISP | 0x01,            # 0xAF display on
        ):
            self.write_cmd(cmd)
        self.fill(0)
        self.show()

    def poweroff(self):
        self.write_cmd(_SET_DISP | 0x00)

    def poweron(self):
        self.write_cmd(_SET_DISP | 0x01)

    def contrast(self, contrast):
        """brightness 0~255"""
        self.write_cmd(_SET_CONTRAST)
        self.write_cmd(contrast & 0xFF)

    def invert(self, invert):
        """inverted display"""
        self.write_cmd(_SET_NORM_INV | (1 if invert else 0))

    # ---- flush: write framebuffer to GDDRAM page by page ----
    def show(self):
        self.write_cmd(_SET_COL_ADDR)
        self.write_cmd(0)
        self.write_cmd(self.width - 1)
        self.write_cmd(_SET_PAGE_ADDR)
        self.write_cmd(0)
        self.write_cmd(self.pages - 1)
        self.write_data(self.buffer)

    # must be implemented by subclasses
    def write_cmd(self, cmd):
        raise NotImplementedError

    def write_data(self, buf):
        raise NotImplementedError


class SSD1306_I2C(SSD1306):
    """I2C version: address 0x3C (7-bit), some modules use 0x3D."""

    def __init__(self, width, height, i2c, addr=0x3C, external_vcc=False):
        self.i2c = i2c
        self.addr = addr
        self.temp = bytearray(2)
        self.write_list = [b"\x40", None]   # 0x40 = data follows
        super().__init__(width, height, external_vcc)

    def write_cmd(self, cmd):
        self.temp[0] = 0x80                # 0x80 = single command follows
        self.temp[1] = cmd & 0xFF
        self.i2c.writeto(self.addr, self.temp)

    def write_data(self, buf):
        # chunked write: 128 bytes per block, more stable with long jumper wires / slow I2C
        for i in range(0, len(buf), 128):
            self.write_list[1] = buf[i:i + 128]
            self.i2c.writeto(self.addr, b"".join(self.write_list))

    @staticmethod
    def scan(i2c):
        """scan bus, return SSD1306 address (0x3C / 0x3D), None if not found."""
        found = i2c.scan()
        for a in (0x3C, 0x3D):
            if a in found:
                return a
        return None


# compatibility: some tutorials use ssd1306.SSD1306(128, 64, i2c); an alias is kept here
SSD1306_I2C_128x64 = SSD1306_I2C
