# Project 24: Ultrasonic Sensor

## Overview

In this project, we’ll do something similar: have the controller board emit a sound we can’t hear, then wait for it to hit an object and bounce back. We can calculate how far away it is from the time it takes to make the round trip. Connect the ultrasonic sensor to the ESP32 PLUS, wire it up, run the program, and open the serial monitor to see the distance readings. Slowly move your palm toward the sensor from a distance, and the number will gradually decrease, just like a radar reporting distance.

## Required Components

Before you begin, **do not plug in the Type-C USB cable yet**. Connect all the wires, check each one against the wiring table, and make sure none are connected incorrectly. Only then power on the controller board.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires (female-to-female) ×7 | Type-C USB cable ×1 |

| ![Ultrasonic sensor](../media/MD0017.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Ultrasonic sensor ×1 | White LED module (Lesson 1) ×1 |

**Component description**: The controller board is the ESP32 PLUS controller board. This project mainly uses the ultrasonic sensor (HC-SR04), and also uses the white LED module from Lesson 1 (the module’s LED S pin connects to GPIO2). Connect the ultrasonic sensor VCC to 5V on the DIGITAL pin header, Trig to GPIO5, Echo to GPIO13, and GND to GND; connect the white LED module V to 3V3 and G to GND. Based on tests with this kit, Echo can connect directly to GPIO13; no voltage-divider resistor or additional external power supply is needed.

## Get to Know the Components

![Ultrasonic sensor pin diagram](../media/MD0017_pinout.png)

When you pick it up, you’ll see two “round eyes” on the front of the board: one is the transmitter, which contains a thin metal diaphragm. When powered, it vibrates back and forth at an extremely high speed. There are four pins on the bottom, labeled VCC, Trig, Echo, and GND. What do these four names mean?
- VCC: The pin that supplies power; in this project, connect it to V (5V).
- GND: The ground for the circuit. It must share a common ground with the controller board; otherwise, the signal has no “reference point.”
- Trig: An abbreviation for “trigger.” After it receives a signal, the sensor outputs a HIGH level for a period of time. The duration of this HIGH level represents how long the sound takes to travel there and back.

### Technical Specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 5 V |
| Control signal | Trigger (Trig) + Echo (Echo) |
| Measurement range | 2 – 400 cm |
| Measurement accuracy | About 3 mm |
| Operating frequency | 40 kHz |
| Interface | 4P: VCC / Trig / Echo / GND |

The HC-SR04 is rated for a 5 V supply, and its VCC connects directly to 5 V in this kit. Echo is the module’s echo output pin. Testing of the actual module in this kit confirmed that connecting Echo directly to GPIO13 provides stable distance measurements, so this tutorial connects it directly as shown in the wiring diagram, without a voltage-divider resistor. If you use a module from a different batch or longer wires, it is recommended that you measure the Echo HIGH-level voltage with a multimeter after powering it on and confirm that it does not exceed the ESP32 GPIO’s 3.3 V tolerance (if it is close to 5 V, add a voltage divider).
## How It Works

![Ultrasonic sensor schematic](../media/MD0017-1.gif)

The module doesn’t just transmit continuously; it follows a rule: it emits a pulse only when Trig receives a HIGH level lasting at least 10 microseconds.

After transmitting, the module immediately sets Echo to a HIGH level, then returns it to a LOW level when it receives the echo.

![Ultrasonic operating timing diagram](../media/MD0017-2.gif)

If there is no obstacle ahead or it is beyond the measurement range, the program won’t “freeze”: the HC-SR04 block in KidsBlock uses a measurement process with a **20 ms timeout** and returns different results in two cases:

- **Echo is never set HIGH** (no trigger, a loose connection, or the signal pin is connected incorrectly): The library function waits for the rising edge, then directly returns **0 cm** after timing out. The program’s condition is `distance > 0 and < 10`, so 0 cm follows `-> clear` and the light stays off.
- **Echo is set HIGH but does not return LOW for a long time** (no echo, beyond the measurement range, or the echo is blocked): The library function waits for the falling edge until the 20 ms timeout, then returns the upper limit according to `20000 ÷ 28 ÷ 2 ≈ 357 cm` (the `357 cm` shown in the serial monitor screenshot comes from this and is not the actual distance).

For the HC-SR04 in this kit, VCC connects to 5V, and the ESP32 outputs a 3.3V trigger pulse to Trig. Based on tests of the actual module, Echo connects directly to GPIO13 (see the Technical Specifications section); no additional voltage-divider resistor is needed.

In this project, we’ll do something similar: have the controller board emit a sound we can’t hear, then wait for it to hit an object and bounce back. We can calculate how far away it is from the time it takes to make the round trip.
## Wiring Instructions

With the power off, connect the wires according to the table below. Check each wire carefully before powering on.

| Component Pin | Controller Board GPIO | Description |
| --- | --- | --- |
| Ultrasonic sensor VCC | DIGITAL header 5V (V column) | Powers the module; the HC-SR04 uses 5V |
| Ultrasonic sensor GND | GND | Shares a common ground with the controller board, providing a common signal reference |
| Ultrasonic sensor Trig | GPIO5 | The controller board outputs a 3.3V trigger pulse to tell the module “you can shout now” |
| Ultrasonic sensor Echo | GPIO13 | Connected directly to measure the duration of the HIGH level; tested and works with this kit, no voltage divider needed |
| White LED module S | GPIO2 | The module LED’s signal pin |
| White LED module V | 3V3 | Positive module power pin; connect to the V column in the io2 row of the ANALOG area (3.3V) |
| White LED module G | GND | Shares a common ground with the controller board |

![Wiring diagram](../media/p24_wiring.png)

## Example Program

Program block screenshot:

![Program block diagram](../media/p24_program.png)

## Program Explanation

![Program block sections](../media/p24_part01.png)

- Startup initialization: Set GPIO5 (Trig) as output, GPIO13 (Echo) as input, and GPIO2 (LED) as output; set the serial port to 115200; print `Ultrasonic sensor ready!`, variable `distance = 0`.

![Program block sections](../media/p24_part02.png)

- In the main loop, use the HC-SR04 ultrasonic block (Trig 5, Echo 13) to measure the distance, store the value in centimeters in `distance`, and print `Distance: value cm` to the serial monitor.

- Measure only once at the beginning of each loop to avoid consecutive HC-SR04 triggers causing the readings on the next two attempts to become 0, leaving the light off even when the distance is clearly less than 10 cm.

![Program block sections](../media/p24_part03.png)

- Check `distance > 0 and distance < 10` (within 10 cm): output a HIGH level on GPIO2 and print ` -> too close!`; otherwise, output a LOW level and print ` -> clear`; wait 0.2 seconds each loop.

## Observed Results

After the upload succeeds, open the KidsBlock serial monitor (baud rate 115200). You will first see `Ultrasonic sensor ready!`, followed by distance readings printed line by line, for example `Distance: 24 cm -> clear`:

1. **Hold your palm flat about 30 cm in front of the module** and slowly move it forward: the number gradually decreases, 28, 25, 20, 15... The end of each line remains `-> clear`, and the white LED module on GPIO2 stays off.
2. **When your hand is less than 10 cm away**, the end of the line changes to `-> too close!` and the small light **turns on**; move your hand back so the distance exceeds 10 cm, and the light turns off again.
3. **Place a piece of stiff cardboard 20 cm away and hold it still**; the reading stays around 20 (fluctuations of ±1–2 cm are normal). Move it to 50 cm away, and the reading jumps to around 50.
4. The area within about 2 cm in front of the module is a blind spot; placing an object too close makes measurements inaccurate. When there is no obstruction in front or the object is beyond the measurement range: if there is no echo and the Echo HIGH level times out, the library’s upper-limit estimated value is displayed (measured in the screenshot as `Distance: 357 cm -> clear`, corresponding to the conversion value for an approximately 20 ms timeout, not the actual distance); if Echo is never pulled HIGH at all (not triggered or poor contact), `Distance: 0 cm -> clear` is displayed. In both cases, the light remains off.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p24_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting


**Problem: The serial monitor shows `Distance:` but the reading stays at 0 cm, or the value does not change when you move your palm closer**
Cause: Trig is not connected to GPIO5, Echo is not connected to GPIO13, VCC is not connected to 5V, GND does not share a common ground, or the module is not receiving sufficient power.
Solution: Disconnect the power and check VCC→DIGITAL 5V, Trig→GPIO5, Echo→GPIO13, and GND→GND; make sure the header pins are fully inserted; if the reading is always 0, first use a multimeter to confirm that there is 5V between the module’s VCC and GND.

**Problem: The serial monitor has no output**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port; check whether the small light turns on or off to determine whether the program is running.

**Problem: The distance is less than 10 cm but the light does not turn on**
Cause: The old program measures the distance three times in the same loop, and the next two readings may be 0; or the LED is not connected to GPIO2.
Solution: Use the corrected `.sb3`; check LED S→GPIO2, V→3V3, G→GND.
