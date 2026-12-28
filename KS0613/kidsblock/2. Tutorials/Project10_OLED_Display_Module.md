# Project 10: OLED Display Module

## Overview

In this project, we connect a small OLED screen to the ESP32 PLUS controller board. The first line displays the title `COUNT`, and the second line displays a counter that increases by 1 every 0.5 seconds. Just connect the four wires in the correct order and run the program, and the numbers on the screen will keep counting up: 0, 1, 2, 3… When you’re done, you’ll have your own little display that you can use to show information in future projects.

## Required Components

Before you begin, disconnect power from the controller board. Insert all the wires, check them against the wiring table, and then power the controller board using a Type-C USB cable. The list below includes only the hardware and wires included in the kit.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) | ![OLED display module](../media/MD0807.jpg) |
| :---: | :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×4 | Type-C USB cable ×1 | OLED display module ×1 |

**Component notes**: The controller board is an ESP32 PLUS controller board; this project mainly uses the OLED display module. For extended operation, we recommend adding an external power supply and connecting it to the controller board.

This module only needs four wires. You can separate individual wires from the included row of jumper wires; we only need four.

## Get to Know the Components

![OLED display module pinout diagram](../media/MD0807_pinout.png)

The image above shows the pin layout of this module. Check the labels printed on the actual module in your hand. There are four pins on the back of the module, usually in this order: GND, VCC, SCL, SDA, but the order may vary between batches. Never connect wires based only on pin position; always check the letters printed next to the pins. The four wires serve these purposes:
- GND: Ground wire. It must share a common ground with the controller board; otherwise, the signals have no reference point.
- VCC: Positive power supply. For this project, connect it to V (5V) on the controller board, as shown in the wiring table below.
- SDA: Data line. The display content is sent one bit at a time through this line.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | I2C (SDA / SCL) |
| Resolution | 128 × 64 pixels |
| Display color | Monochrome (blue) |
| Driver IC | SSD1306 |

The I2C address is usually 0x3C (occasionally 0x3D). Connect the power supply to 3.3 V or 5 V; do not exceed the voltage limit.

> Note: The table above describes the common 0.96-inch 128×64 module included in the kit. If you have the **0.45-inch small screen**, its resolution is usually 128×32, and its color may be white/yellow-blue. In this case, change the height H to 32 in the “OLED Initialization” block and adjust the print position to match the number of screen rows. The I2C address is unrelated to the screen size; this project always uses 0x3c. The graphical program for this project is configured for 128×64.
## How It Works

![OLED display module schematic](../media/MD0807.gif)

When current flows through this layer of material, organic molecules convert electrical energy directly into light. This is called “electroluminescence.”

A dedicated SSD1306 driver chip is soldered onto the module. It contains a block of “display memory” (GDDRAM) with 128 × 64 binary bits, which is 128 × 64 ÷ 8 = 1024 bytes.

The ESP32 PLUS pins use 3.3V logic, so the HIGH level output is 3.3V.

The OLED module supports 3.3V–5V; this project uses the onboard V (5V) power supply.

Connect the module VCC to V (5V) on the controller board; SDA/SCL are 3.3V logic signals, so do not connect them to the 5V power supply.

Also, pull-up resistors are already soldered onto the module for the two I2C lines, so we do not need to add external resistors. This is one of the conveniences of modular components.

If the screen is completely black but the back of the module feels slightly warm, or if significantly less than half of the content is displayed, first unplug the USB cable to disconnect power, then check the wiring again, especially the GND, SCL, and SDA wires. Also confirm whether the module address is 0x3C (a few use 0x3D; change the address dropdown in the initialization block if needed).

The SSD1306 display memory is 128×64 bits, divided into 8 pages of 8 rows each. Each bit corresponds to one pixel being on or off. The program first writes the bitmap to display memory, then refreshes the entire screen. I2C communication is initiated by the controller board: it first calls address 0x3C, then sends data and commands. The pull-up resistors on the module keep the signal HIGH when idle. Clear the screen before writing to it to prevent old characters from remaining and overlapping with new text.
## Wiring Instructions

The basic idea is simple: power the screen (VCC and GND), then connect the two communication lines (SCL and SDA). The default I2C pins on the ESP32 PLUS are GPIO21 for SDA and GPIO22 for SCL. If the board has a separate I2C header labeled SDA/SCL, use those two pins first for clearer wiring.

Before connecting the wires, disconnect power from the controller board (unplug the USB cable) and connect them as shown in the table below:

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| GND | GND | Share a common ground; must be connected, or communication will have no reference level |
| VCC | V | Powers the screen; connect to V (5V) (the V pin on the BUS I2C) |
| SCL | GPIO22 | I2C clock line; if connected incorrectly, the screen will not light up |
| SDA | GPIO21 | I2C data line; if connected incorrectly, the screen will not light up |

⚠️ Precautions:

1. **Check the silkscreen before connecting the wires**. The four pins on the back of the module are labeled GND, VCC, SCL, and SDA. Match the wires to the labels; do not assume their positions from left to right.
2. **Do not swap SCL and SDA**. Reversing these two wires is the most common cause of a “completely black screen.” After connecting them, check once more with your finger: SCL to GPIO22, SDA to GPIO21.
3. **Push the jumper wires all the way in**. When a female connector is pushed onto the module header, you should feel a slight “click.” If it is not fully inserted, the connection may be poor, causing the screen to flicker or display garbled content.
4. **Always disconnect the power before working on the wiring**. Unplug the USB cable while connecting the wires. Once everything is connected and checked, plug the USB cable back in to power the board.

Follow the wiring diagram below, then check every wire again from beginning to end.

![Wiring diagram](../media/p10_wiring.png)

The image shows the physical wiring. When connecting the wires, follow the module silkscreen and the wiring table in this article.

## Example program

The program block screenshot is shown below:

![Program block diagram](../media/p10_program.png)

## Program explanation

![Program blocks, segmented](../media/p10_part01.png)

- Startup initialization: The “OLED Initialize” block actually has only three fields: **W=128, H=64, ADDR=0x3c**. The variable `count = 0`.

- Important note: The SB3 “OLED Initialize” block (`oled_init`) has only three fields: W, H, and ADDR. It has **no pin, font size, or color settings**. Connecting SCL to GPIO22 and SDA to GPIO21 uses the controller board’s default I2C pins. Display styles such as font size and color are default behaviors of the extension/driver library itself; they are not parameters explicitly configured in this project. This project also cannot change the pins, font size, or color through blocks. To change them, modify the extension source/generated code or use Arduino code instead. The I2C address is the only display parameter that can be changed in this block: if your screen uses the uncommon address 0x3D, change it in the address dropdown of the “OLED Initialize” block to `0x3D`. Initialization **does not perform address detection**—detection would attempt communication with a nonexistent address, causing the ESP32’s low-level system to output `I2C hardware NACK` logs. The title `COUNT` is deliberately kept short to prevent the text from exceeding the screen width and wrapping back to the beginning of the line in the default display mode, covering the initial characters.

![Program blocks, segmented](../media/p10_part02.png)

- Main loop: Clear the screen, move the cursor to (0,0) and print `COUNT`, move it to (0,20) and print the current `count`, then refresh the screen; then increment `count` by 1 and wait 0.5 seconds.

- Program structure: “When Arduino starts” runs only once for initialization; “Repeat” continuously refreshes the screen. “OLED Print” sends text/variables to the video memory, and only “OLED Refresh” actually displays them on the screen—if you forget to refresh, the screen will not update.

## Observed results

![Experiment results](../media/p10_result.gif)

*Figure: Actual results while the program is running (animated image)*

After the program has finished uploading, you should see the following:

1. The first line of the screen displays the title “COUNT,” and the second line displays the number 0.
2. After that, the number changes to 1, 2, 3, 4… every 0.5 seconds, continuing to count upward (until integer overflow).
3. The serial monitor remains quiet—the program does not enable serial communication (there is no “Set Serial Baud Rate” block), and it produces no output. Use the screen display to determine whether the program is running.

If the screen is completely black but the back of the module feels slightly warm, or if noticeably less than half of the content is displayed, unplug the USB cable to disconnect the power, then check the wiring again, especially GND, SCL, and SDA, and confirm whether the module address is 0x3C (a few use 0x3D; change the address in the initialization block’s dropdown if needed).

> Tip: The counter uses an int variable. It keeps incrementing until it reaches the int limit (about 2.1 billion), then overflows and wraps around. Normal observation will not take that long. To view the value in the serial monitor, add the “Set Serial Baud Rate 115200” and “Serial Print count” blocks yourself.

## Troubleshooting and safety tips


**Issue: The serial monitor has no output**
Cause: This is normal; the program does not enable serial communication.
Solution: Use the screen display as the reference; ignore the serial monitor.

**Issue: Upload error `Error during build`**
Cause: The OLED address was entered as `3C`, missing `0x`, resulting in a compilation error `operator""C`.
Solution: Reselect `0x78 (0x3c)` from the address dropdown (the project has been fixed).

Safety tip: Always disconnect the power before connecting or changing wires. Do not reverse V and G, and do not connect signal wires to the positive power terminal.
