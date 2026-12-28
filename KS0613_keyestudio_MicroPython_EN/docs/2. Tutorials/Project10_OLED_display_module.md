# Project 10: OLED Display Module

## Overview

In this project, we’ll connect a small OLED screen to the ESP32 PLUS development board. It will display the title `COUNT` on the first line and a counter that adds 1 every 0.5 seconds on the second line. Just connect the four wires in order and run the program, and the numbers on the screen will keep increasing: 0, 1, 2, 3... When you’re done, you’ll have your own little display, which you can use to show information in future projects.

## Required Components

Before you begin, disconnect power from the development board. Connect all the wires and check them against the wiring table. Finally, power the development board with a Type-C USB cable. Only the hardware and wires included in the kit are listed below.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![OLED display module](../media/MD0807.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×4 | Type-C USB cable ×1 | OLED display module ×1 |

**Component description**: The development board is an ESP32 PLUS development board. This project mainly uses the OLED display module. For extended operation, we recommend adding an external power supply, connected to the development board.

This module only needs four wires. The row of jumper wires included in the kit can be separated into individual wires; we only need four.

## Get to Know the Components

![ Pin diagram](../media/MD0807_pinout.png)

The image above shows the pin layout of this module. Check the silkscreen on your actual module again. There are four pins on the back of the module, usually in this order: GND, VCC, SCL, SDA, but this may vary between batches. Do not plug in the wires based on position alone. Be sure to check the letters printed next to the pins. The four wires have these functions: - GND: Ground wire. It must share a common ground with the development board; otherwise, the signal has no reference point. - VCC: Positive power supply. For this project, connect it to V (5V) on the development board, as shown in the wiring table below. - SDA: Data wire. The display content is sent in one bit at a time through this wire.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | I2C (SDA / SCL) |
| Resolution | 128 × 64 pixels |
| Display color | Monochrome (blue) |
| Driver IC | SSD1306 |

The I2C address is usually 0x3C (some modules use 0x3D). Connect the power supply to 3.3 V or 5 V; do not exceed the voltage limit.

> Note: The table above lists the commonly included 0.96-inch 128×64 module. If you have a **0.45-inch small screen**, its resolution is usually 128×32, and it may also have a yellow/blue dual-color display. In this case, change the height to 32 when initializing `SSD1306_I2C(128, 64, i2c)` and adjust the display position according to the number of screen rows. The I2C address is unrelated to the screen size; this project uses 0x3C. The program in this project is configured for 128×64.
## How It Works

![ Schematic](../media/MD0807.gif)

When current passes through this layer of material, organic molecules directly convert electrical energy into light. This is called “electroluminescence.”

A dedicated SSD1306 driver chip is soldered onto the module. It contains a block of “video memory” (GDDRAM) with 128 × 64 binary bits, which works out to 128 × 64 ÷ 8 = 1024 bytes.

The ESP32 PLUS pins use 3.3V logic, so the output voltage is 3.3V when they output a HIGH level.

The OLED module supports 3.3V～5V. This project powers it through the onboard V (5V) pin.

Connect the module's VCC to the development board's V (5V). SDA/SCL are 3.3V logic signals; do not connect them to the 5V power supply.

Also, pull-up resistors are already soldered inside the module on the two I2C lines, so we don't need to connect any additional resistors. This is one of the conveniences of modular components.

> Color note: Some batches of 0.96-inch screens are yellow/blue dual-color displays—the top 16 rows of pixels always emit yellow light, while the other 48 rows emit blue light. The color is determined by the pixel's row and cannot be changed by the program. In this project, the title is at y=0～15 in the yellow area (displayed in yellow), and the digits start at y=20 in the blue area (displayed in blue), matching the experiment result image. A monochrome screen displays the same color across the entire screen.

In this project, we'll connect a small OLED screen to the ESP32 PLUS development board and have it display the title `COUNT` on the first row, with a counter on the second row that increments by 1 every 0.5 seconds. Just connect the four wires in order and run the program, and the number on the screen will keep counting up: 0, 1, 2, 3……

`i2c`: Connect SCL to GPIO22 and SDA to GPIO21 to establish the I2C bus.
## Wiring Instructions

With the power off, make the connections according to the table below. Check each wire carefully before powering on.

| Component Pin | Development Board GPIO | Description |
| --- | --- | --- |
| GND | GND | Common ground; this must be connected, or communication will have no reference level |
| VCC | V | Powers the screen; connect to V (5V) (the V pin on BUS I2C) |
| SCL | GPIO22 | I2C clock line; if connected incorrectly, the screen will not light up |
| SDA | GPIO21 | I2C data line; if connected incorrectly, the screen will not light up |

![Wiring diagram](../media/p10_wiring.png)

## Example Program

This program has exactly the same function as the reference program in Lesson 10 (KidsBlock graphical program): the OLED displays the title `COUNT` on the first row and a counter that increments by 1 every 0.5 seconds on the second row. This program does not use the serial port and produces no serial output.

> Before running the program, upload `lib/ssd1306.py` to the root directory of the development board. If you don't know how to upload it, see [MicroPython Tutorial 1.8 Uploading Library Files to the Development Board](<../1. Software tutorial/1.1 MicroPython tutorial.md>).

Open Thonny, copy all the code below, select the serial port for the ESP32 PLUS, save it to the development board, and run it:

```python
# File name: oled
# Function: OLED shows an increasing counter (COUNT + number)
# Compiling IDE: MicroPython
# Author: https://www.keyestudio.com/

from machine import Pin, I2C
import ssd1306, framebuf, time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

def big(text, x, y, s=2):                 # enlarge the 8x8 font s times
    w = 8 * len(text)
    fb = framebuf.FrameBuffer(bytearray(w), w, 8, framebuf.MONO_VLSB)
    fb.text(text, 0, 0, 1)
    for cx in range(w):
        for cy in range(8):
            if fb.pixel(cx, cy):
                oled.fill_rect(x + cx*s, y + cy*s, s, s, 1)

count = 0
while True:
    oled.fill(0)
    big("COUNT", 0, 0)                    # yellow band (rows 0-15)
    big(str(count), 0, 20)                # blue area (from row 20)
    oled.show()
    count += 1
    time.sleep_ms(500)
```

## Code Explanation





This program displays COUNT and a continuously increasing number in a large font on the OLED screen, refreshing every 0.5 seconds.

**1. Initialize I2C and the OLED screen**

```python
from machine import Pin, I2C
import ssd1306, framebuf, time

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)
```

*   Import `Pin` and `I2C` for software I2C communication.
*   Import `ssd1306` (OLED driver), `framebuf` (bitmap font), and `time` (delay).
*   `i2c`: Connect SCL to GPIO22 and SDA to GPIO21 to establish the I2C bus.
*   `oled`: Create a 128×64 OLED object with I2C address 0x3C.

**2. `big()`: Enlarge and display an 8×8 bitmap character**

```python
def big(text, x, y, s=2):                 # enlarge the 8x8 font s times
    w = 8 * len(text)
    fb = framebuf.FrameBuffer(bytearray(w), w, 8, framebuf.MONO_VLSB)
    fb.text(text, 0, 0, 1)
    for cx in range(w):
        for cy in range(8):
            if fb.pixel(cx, cy):
                oled.fill_rect(x + cx*s, y + cy*s, s, s, 1)

count = 0
```

*   `big(text, x, y, s=2)`: Enlarge the 8×8 bitmap character by `s` times and draw it on `(x, y)`.
*   `w = 8 * len(text)` calculates the width of the text bitmap, and `framebuf` first draws the characters into a monochrome buffer.
*   Scan the buffer point by point: when a point is 1, use `oled.fill_rect()` to draw a `s×s` bright block, thereby enlarging the character.

**3. Main loop: clear the screen and display COUNT and the counter value**

```python
while True:
    oled.fill(0)
    big("COUNT", 0, 0)                    # yellow band (rows 0-15)
    big(str(count), 0, 20)                # blue area (from row 20)
    oled.show()
    count += 1
    time.sleep_ms(500)
```

*   `count` starts at 0. Each iteration first uses `oled.fill(0)` to clear the screen, then uses `big("COUNT", 0, 0)` and `big(str(count), 0, 20)` to draw the title and number respectively, and finally uses `oled.show()` to refresh the screen.
*   `count += 1` increments by 1 every 0.5 seconds, so the number on the screen keeps increasing.

## Experiment Results
![Experiment result](../media/p10_result.gif)

*Figure: Actual behavior while the program is running (animated)*


After the program has finished uploading, you should see the following:

1. The first row of the screen displays the title “COUNT,” and the second row displays the number 0.
2. After that, the number changes every 0.5 seconds, counting upward: 1, 2, 3, 4…
3. The serial window remains quiet—the program does not use the serial port (there is no `print` output), and there is no output at all. Check the screen display to determine whether the program is running.

If the screen is completely black but the back of the module feels slightly warm, or if clearly less than half of the content is displayed, unplug the USB cable to cut the power first, then check the wiring again, especially the three GND, SCL, and SDA wires, and confirm whether the module address is 0x3C (a few modules use 0x3D, so change the address during `SSD1306_I2C(128, 64, i2c, addr=0x3D)` initialization).

> Tip: The counter uses an integer variable and will keep counting upward (MicroPython's int does not overflow and wrap around). If you want to view the value in the Shell, you need to add `print(count)` to the loop yourself.

## Common Problems and Safety Tips

**Problem: The screen does not light up at all and remains completely black, but the program is still running normally in the Shell**

Cause: The I2C address or wiring is incorrect.

Solution: Disconnect the power first, then check the four wires—GND, VCC, SCL, and SDA—against the wiring table. Confirm that the initialization address matches the module (usually 0x3C; 0x3D on a few modules).

**Problem: There is no output in the serial window**

Cause: This is normal: this program does not use the serial port.

Solution: Use the screen display as the reference; ignore the Shell window.

**Problem: Error `OSError: [Errno 19] ENODEV` or `OSError: [Errno 5] EIO`**

Cause: `ENODEV` means “device does not exist,” and `EIO` means I2C communication failed.

Solution: First disconnect the power, check whether the SCL and SDA wires are reversed and whether the jumper wires are fully inserted, then confirm the module address.

**Problem: The screen lights up, but displayed characters have missing strokes, horizontal white bars, or keep flickering**

Cause: Power supply or connection problem.

Solution: First confirm that VCC is connected to **V (5V)**, and insert the jumper wires all the way.

**Problem: Error `ImportError: no module named 'ssd1306'` when running**

Reason: The driver file `ssd1306.py` has not yet been placed on the development board.

Solution: Copy `board/lib/ssd1306.py` from the code directory to the development board's `lib` directory, then run it again.

Safety note: Always disconnect the power before wiring or changing wires. Do not reverse V and G, and do not connect the signal wire to the positive power terminal.
