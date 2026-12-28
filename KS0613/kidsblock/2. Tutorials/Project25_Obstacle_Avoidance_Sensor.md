# Project 25: Obstacle Avoidance Sensor

## Overview

In this project, we’ll make a little “eye” that you can hold in your hand. It can detect an object when you bring it close. Connect the obstacle avoidance sensor to the ESP32 PLUS controller board, finish the wiring, and run the program. The current detection result will then keep appearing on the computer screen. Slowly move your palm toward the sensor from a distance. At a certain distance, the prompt on the screen will suddenly change, and it will switch back when you move your hand away.

## Required components

Before we get started, one thing: **do not plug in the Type-C USB cable yet**. Connect all the wires, check them one by one against the table below, and only power up the controller board after confirming that everything is correct. Don’t skip this step just because it seems like a hassle—when doing experiments, the thing we want to avoid most is connecting wires while the power is on.

| ![ESP32 PLUS development board](../media/ESP32PLUS_board.png) | ![Jumper wires](../media/10220007.jpg) | ![Type-C USB cable](../media/12600028.jpg) |
| :---: | :---: | :---: |
| ESP32 PLUS development board ×1 | Jumper wires ×6 | Type-C USB cable ×1 |

| ![Obstacle avoidance sensor](../media/KS6019.jpg) | ![White LED module](../media/KS6001.jpg) |
| :---: | :---: |
| Obstacle avoidance sensor ×1 | White LED module (Lesson 1) ×1 |

**Component notes**: The controller board is the ESP32 PLUS controller board. This project mainly uses the obstacle avoidance sensor, and also uses the white LED module from Lesson 1 (the module LED’s S pin connects to GPIO2). Connect the obstacle avoidance sensor’s V pin to 5V in the POWER area, S to GPIO33, and G to GND; connect the white LED module’s V to 3V3 and G to GND. Testing with this kit confirms that S can connect directly to GPIO33 and be read normally; no voltage divider or external power supply is needed.

> Note: This project **does not require installing any libraries**. The obstacle avoidance sensor outputs a digital level, so the `read digital pin` block is sufficient. If you later use a sensor that requires a library (such as a temperature and humidity sensor or an OLED), follow these steps in KidsBlock: Tools → Manage Libraries → search for the library name → click Install. Compile after installation.

## Get to know the components
In the previous lessons, we have already used the ESP32 PLUS controller board and jumper wires many times. The only new component in this lesson is the **obstacle avoidance sensor**.

When you hold it in your hand, you’ll see two small black cylinders side by side on the front of the module, one in front of the other—they are a pair of infrared transmitter and receiver tubes. There is also a small blue square nearby, which is a potentiometer. Turn it gently with a screwdriver to change the distance it can “see.” Three pins extend from the back of the module, labeled **S, V, G**: S is the signal, V is the positive power supply, and G is ground. Follow the labels printed on your actual component. The order of the labels may vary between batches, so **check the labels and count the pins; don’t plug them in from memory**.

![Obstacle avoidance sensor pin diagram](../media/KS6019_pinout.png)

The image above shows the obstacle avoidance sensor pin diagram: S outputs a signal to the controller board (connect it to GPIO33), V connects to 5V on the POWER header, and G connects to GND. Make sure not to connect any of the three pins incorrectly; if they are reversed, the module may not light up or respond at all.
### Technical specifications

| Parameter | Value |
| --- | --- |
| Operating voltage | DC 3.3–5 V |
| Control signal | Digital |
| Detection distance | 2–40 cm (adjustable with the onboard potentiometer) |

Infrared reflective type. The detection distance is significantly shorter for black or light-absorbing objects; readjust the threshold in bright light.
## How it works

Inside the module, “how much light it catches” is converted into an electrical signal: if enough reflected light is received, it determines that there is an obstacle ahead; if none is received, it determines that the area in front is clear.

![Obstacle avoidance sensor schematic](../media/KS6019.gif)

The image above illustrates how the module works: the transmitter emits light outward, which reflects off an obstacle and is received by the receiver.

After comparing the signal, the module outputs the result as a voltage level from the S pin: either a HIGH level or a LOW level.

When the ESP32 GPIO reads a HIGH level (about 3.3 V), it reads digital 1; when it reads a LOW level (about 0 V), it reads digital 0.

The program in this lesson is written on the basis that “S is LOW (0) when an obstacle is detected and HIGH (1) when there is no obstacle.” Testing with this kit confirms this polarity; if you use a module with the opposite polarity, reverse the program’s condition.

The obstacle avoidance sensor outputs an already-determined switch signal, so we use digital reading.

The infrared transmitter emits light forward. After reflecting off an object, the light is picked up by the receiver. The comparator compares the reflected light intensity with the threshold set by the potentiometer, and the output switches when the intensity exceeds the threshold. Rotate the potentiometer to adjust the detection distance. Dark, light-absorbing materials reflect less light, and infrared light in direct sunlight can cause interference. When installing the sensor, point it directly at the target and keep it away from bright light. During testing, you can block the sensor while checking the signal level in the serial monitor.
## Wiring instructions

The overall wiring is simple: module S→GPIO33, V→5V in the POWER area, and G→GND—three wires in total. Then add the white LED module’s S→GPIO2, V→3V3, and G→GND, for a total of six jumper wires. **Connect the wires with the power off**, then plug in the USB cable.

| Component pin | Controller board GPIO | Description |
| --- | --- | --- |
| Obstacle avoidance sensor S | GPIO33 | Digital input, read by the program using the `read digital pin 33` |
| Obstacle avoidance sensor V | 5V in the POWER area | Connect to 5V in the POWER area as shown in the wiring diagram (5V) |
| Obstacle avoidance sensor G | GND | Must share a common ground; otherwise, the signal has no reference and readings will jump around |
| White LED module S | GPIO2 | Signal pin for the module LED |
| White LED module V | 3V3 | Positive power supply for the module; connect to the V column in the io2 row of the ANALOG area (3.3V) (the ANALOG V pin) |
| White LED module G | GND | Share a common ground with the controller board |

Note: Connect V to 5V in the POWER area as shown in the wiring diagram, G to GND, and S directly to GPIO33. When powered by 5V, first measure the S output level while it is disconnected and confirm that it does not exceed 3.3V before connecting it to GPIO33.

Compare your wiring with the diagram below. Count the wires one by one from the module to the controller board, confirm that all three wires match, and then plug in the USB cable.

![Wiring diagram](../media/p25_wiring.png)

The image shows the actual wiring. When wiring, refer to the module’s silkscreen labels and the wiring table in this tutorial.

## Example Program

The program block screenshot is shown below:

![Program block diagram](../media/p25_program.png)

## Program Explanation

![Program blocks, section](../media/p25_part01.png)

- Startup initialization: Set GPIO33 as an input (obstacle avoidance signal) and GPIO2 as an output (LED), set the serial baud rate to 115200, and print `Obstacle avoidance sensor ready!`.

![Program blocks, section](../media/p25_part02.png)

- In the main loop, first use `serial 0 print "S = " no-warp` to output the prefix without a line break, then use `serial 0 print (read digital pin IO33) no-warp` to output the digital level, 0 or 1, read from GPIO33, also without a line break. Together, the two lines form the beginning of the output `S = 0` or `S = 1`.

![Program blocks, section](../media/p25_part03.png)

- Next, use `if (read digital pin IO33) = 0 then` to read GPIO33 again and check whether there is an obstacle: if it equals 0 (an obstacle is detected), set GPIO2 to HIGH level to turn on the LED and print `-> Obstacle detected` on a new line; otherwise, set GPIO2 to LOW level to turn off the LED and print `-> clear` on a new line; finally, `wait 0.2 seconds` before starting the next cycle. Note that the condition reads the pin again; it does not reuse the value printed earlier.

## Observed Results

After the upload succeeds and the serial monitor is opened (baud rate 115200), you should see the following sequence:

1. **When the area in front is clear**: The serial monitor prints one line of `S = 1 -> clear` every 0.2 seconds, and the white LED module connected to GPIO2 remains off.
2. **Slowly bring your palm closer**: Face your palm toward the pair of small black tubes on the module and slowly move it closer from 20–30 centimeters away. At a certain distance, the reading suddenly changes to `S = 0 -> Obstacle detected`, and the small light **turns on**.
3. **Hold your palm still**: The light stays on, and the serial monitor continues printing `S = 0 -> Obstacle detected`.
4. **Move your palm away**: The light turns off immediately, and the serial monitor returns to `S = 1 -> clear`.

Tip: Light-colored objects with smooth surfaces are easier to “see,” while dark, fuzzy, or rough-surfaced objects need to be brought closer to trigger a response.

The actual output in the KidsBlock serial monitor (baud rate 115200) is shown below:

![Serial monitor output](../media/p25_serial.png)

*Figure: KidsBlock serial monitor output*

## Troubleshooting


**Problem: The serial monitor continuously prints `S = 0` as `Obstacle detected`, or does not change at all when you move your palm**
Cause: The module’s S pin is not connected to GPIO33, V is not connected to 5V, G does not share a common ground, or the potentiometer threshold is set too far or too close.
Solution: Disconnect the power, then check S→GPIO33, V→5V in the POWER area, and G→GND. Slowly turn the blue potentiometer with a small screwdriver to change the detection distance, and watch the serial monitor and indicator light as you turn it. If the polarity is reversed (S=1 when you move closer), change `= 0` in the condition to `= 1`.

**Problem: The serial monitor has no output**
Cause: The serial monitor is not open, the baud rate is incorrect, or the wrong port is selected.
Solution: Open the KidsBlock serial monitor, set the baud rate to 115200, and select the correct port. Whether the small light turns on and off as you move your palm can be used to determine whether the program is running.
