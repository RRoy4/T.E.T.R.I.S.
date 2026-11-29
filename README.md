# T.E.T.R.I.S. Module: Component List

## 1. Drive motors (x2): N20 6V 100 RPM with encoder

- Light, with a built-in encoder for odometry.
- About 0.4 m/s with an 80 mm wheel, about 0.67 A stall.
- The 100 RPM version was out of stock on Robu. The 150 RPM version has less torque and is only a backup.

## 2. Face rotation servo (x1): MG90S metal gear, 180 degree

- The face turns about a vertical axis, so the servo only fights friction and inertia.
- It must be the 180 degree version, because the 360 degree one can't hold an angle.
- Robu's MG90S pages were the 360 degree type and out of stock, so the 180 degree one comes from FlyRobo.
- This is fine only if the face turns alone. If it has to swing docked modules, it needs a stronger servo.

## 3. Microcontroller (x1): ESP32 DevKit, 30 pin

- Built-in Wi-Fi for module-to-module communication.
- About 12 GPIO pins needed: 4 encoder, 4 driver, 2 servo PWM, 2 I2C.
- Put the encoder channels on the input-only pins (34, 35, 36, 39) and power the encoders from 3.3 V.
- No Robu listing found, so search "ESP32 DevKit" on robu.in.

## 4. IMU (x1): MPU6050 (GY-521)

- Measures rotation and tilt, used with the encoders for position estimation.
- I2C, so it uses only two ESP32 pins.
- No Robu listing found, so search "MPU6050" on robu.in.

## 5. Motor driver (x1): DRV8833 dual H-bridge

- ESP32 pins can't supply motor current, so a driver is needed.
- One board runs both wheel motors, one channel each, with speed and direction set by PWM from the ESP32.
- It handles 1.2 A continuous per channel, well above the N20's 0.67 A stall.
- It works from 2.7 V to 10.8 V, so it runs directly from the 6 V rail.
- It has built-in over-current and over-temperature protection.

## 6. Main voltage regulator (x1): XL4015 5A buck converter

- The battery is 7.4 V but the motors and servos want 6 V, so we step it down.
- It's rated for 5 A. Our worst case (both motors and both servos stalling) is about 4.5 A, so it just covers it.
- It's adjustable, so we can set the output to exactly 6 V.
- **Careful:** it has no reverse polarity protection. Set it to 6 V with a multimeter before connecting any motor or servo.

## 7. Logic regulator (x1): 5V mini buck converter (e.g. LM2596 mini)

- It powers the ESP32 separately from the motors. If the ESP32 shared the 6 V rail, a servo stall could pull the voltage down and reset it.
- Take its input straight from the battery, and connect all grounds together.

## 8. Battery (x1): 2S 7.4V 2000mAh Li-ion

- 2S gives 7.4 V (8.4 V full), which suits both buck converters.
- Servo stalls can briefly pull 4 to 5 A. A 1C pack can only deliver about 2 A and may trip its protection board, so get a 2C pack or better.
- If the pack has no built-in BMS, use our 2S 10 A BMS.

## Cost summary (per module)

| Part | Qty | Price |
|---|---|---|
| N20 100 RPM motor with encoder | 2 | |
| MG90S servo (180 degree) | 1 | |
| Tilt servo | 1 | |
| ESP32 DevKit | 1 | |
| MPU6050 | 1 | |
| DRV8833 driver | 1 | |
| XL4015 buck converter | 1 | |
| Mini 5V buck converter | 1 | |
| Battery 2S 2000mAh | 1 | |
| **Total** | | |

---

## Links

**Robu**
- N20 motor with encoder (SKU 476645): https://robu.in/product-category/n20-gear-motor-with-encoder/
- MG90S (360 degree, out of stock, don't buy): https://robu.in/product/mg90s-9g-servo-metal-gear/
- DRV8833: https://robu.in/?p=699498
- XL4015 buck converter: https://robu.in/product/xl4015-5a-dc-dc-step-down-adjustable-power-supply-buck-module-led-with-heatsink
- 2S Li-ion pack (SKU 513455): https://robu.in/product-tag/li-ion-2s
- ESP32, MPU6050, mini buck: no direct link found, search robu.in

**Other shops**
- MG90S 180 degree (FlyRobo): https://flyrobo.in/mg90s_metal_gear_micro_servo_for_rc_model
- ESP32 DevKit (Probots): https://probots.co.in/esp32-wroom-32d-30-pin-devkit-ch340c-type-c.html
- MPU6050 (Hubtronics): https://hubtronics.in/gy-521-mpu-6050-gyro-accelerometer-module?tag=GYRO
- MPU6050 (Probots): https://probots.co.in/mpu6050-6dof-imu-sensor-module-gyroscope-accelerometer-gy521.html

**Datasheets**
- MG90S: https://w3.braude.ac.il/wp-content/uploads/2021/03/MG90.pdf
- DRV8833: https://www.ti.com/product/DRV8833
- N20 motor: no proper datasheet exists, use the spec table on the product page.
