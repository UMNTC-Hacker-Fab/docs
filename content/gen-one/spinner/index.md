# Spinner
The spinner will be used to coat 10 × 10 mm silicon chips with a thin, uniform layer of photoresist or spin-on dopant at a controlled speed (500–6000 RPM). V1 is built and has reached 10,000 RPM with a chip in place. Coating tests are next.

![Spinner concept diagram](spinner_concept_diagram.png)

## Timeline

Updated 12/22/26. Test results are from 12/7–12/11.

**Phase 1 (V1):** built and spin-tested up to 10,000 RPM. Coating tests were planned for 12/6–12/12 and have not started; new date TBD.

**Phase 2 (final version):** 10k RPM with an electrostatic chuck (no tape), target 3/6/27.

| Date | Milestone |
|---|---|
| Done 11/30 | Parts ordered |
| Done 12/7 | Lid switch input, ESC control and RPM telemetry working; first motor spin |
| Done 12/8 | Bare motor to 6000 RPM |
| Done 12/11 | Printed parts assembled and wired; bare motor and full assembly to 10,000 RPM |
| Next | Add magnets to hold the lid closed |
| Next | Add closed-loop speed control and laptop recipes |
| Next | Speed, ramp and stop tests |
| Next | PVA test coats |
| Next | AZ P4210 coats, V1 done (needs lab approval) |

### Speed goals

| Goal | Speed | Status |
|---|---|---|
| Coating range | 500–6000 RPM | Tested from about 890 to 6000 RPM; 500 RPM still to test |
| Top speed | 10,000 RPM | Reached 12/11, held for 5 s with a chip in place |
| Sustained top speed | 10,000 RPM within ±1%, 60 s × 10 runs | Not tested yet. Once it passes, the coating range extends to 10,000 RPM |

### Results so far

These are early trials at fixed throttle, without closed-loop speed control. RPM comes from ESC telemetry and has not been checked with a tachometer yet.

| Throttle (of 2000) | Bare motor (RPM) | Full assembly (RPM) |
|---|---|---|
| 500 | 3742–3771 | 3771 |
| 700 | 5142 | 5171–5200 |
| 1000 | 7371–7385 | 7371–7385 |
| 1200 | 8771–8785 | 8785–8800 |
| 1360 | – | 9971–10,028, held 5 s |
| 1370 | 10,014–10,071, held 5 s | – |

- **Load:** the full assembly runs at nearly the same speed as the bare motor at the same throttle. The ESC stayed at 32–35 °C.
- **Chip:** a 10 × 10 mm silicon chip stayed in the pocket at 10,000 RPM without tape. It was dry; a chip with liquid on it has not been tested.
- **Lid interlock:** the motor ramped down and stopped all 4 times the switch opened during a run, at up to about 3770 RPM.
- **Known issue:** the lid is too light to keep the switch pressed, so it was held down by hand. Four 6 × 3 mm magnets will be added to the pockets in the lid and body.

### Lead times (checked 11/16)

The only long-lead item left is the Phase 2 PCB order, planned at 3 weeks worst case.

| Phase | Vendor | Parts | Stock | Arrival after ordering | Worst case |
|---|---|---|---|---|---|
| 2 | DigiKey | HV supply, capacitor, resistors | In stock | 2–3 days | 1 week |
| 2 | JLCPCB | Electrostatic chuck PCBs (from China) | Made to order | 2–3 weeks | **3 weeks** (ordered 1/26, needed 2/16) |

### Tests

Not started yet.

| Test | Method | Pass |
|---|---|---|
| Speed | Setpoints 500, 1000, 2000, 4000, 6000 RPM, 30 s hold each. Read RPM from ESC telemetry; cross-check with a phone spectrum app (motor tone = RPM × 7 / 60 for a 14-pole motor) | Within ±1% of setpoint |
| Ramp and stop | 1500 RPM/s ramp; open the lid at 6000 RPM | Ramp follows the recipe; motor stops, chip stays in place |
| Coating | AZ P4210, 30 s at 1000, 2000, 4000, 6000 RPM, 3 chips each. Thickness by stylus profilometer at center and 2 mm from the edge | 4000 RPM within 20% of the datasheet curve; center vs. edge within 5%; 3 chips within 5% |

### Phase 1 limit test: 10k RPM

Same motor, ESC and enclosure; no new parts expected.

- **Motor headroom:** 10,000 RPM reached on the 12 V supply at 68% throttle, so no 16 V supply is needed.
- **Chuck strength:** a solid PLA chuck (Ø40 mm) at 10,000 RPM sees about 0.2 MPa, far below PLA strength (about 50 MPa). Reprint at 100% infill so it's balanced.
- **Steps (not done yet):** raise speed 6000 → 8000 → 10,000 RPM with a dummy chip and lid closed; then 10 runs of 60 s at 10,000 RPM.
- **Pass:** speed within ±1%, chip never leaves the pocket, no visible wobble.
- **Coat:** AZ P4210 at 8000 and 10,000 RPM to extend the thickness curve.

### V2 ideas

Balanced aluminum chuck, built-in tachometer, resist drain to a waste bottle.

### Phase 2 timeline: final version (10k RPM, electrostatic chuck)

Dates after 12/12 are estimates; HV testing waits for lab approval.

| Date | Milestone |
|---|---|
| 12/5–12/12 | V2 requirements |
| 1/20–1/23 | Final design |
| 1/26 | Order parts |
| 2/16 | Charging station + hold test |
| 2/23 | Spin test |
| **3/6** | **AZ P4210 coats, Phase 2 done** |

**Spinner BOM**

| Item | Qty | Unit Price | Line Total |
|---|---:|---:|---:|
| [SunnySky X2216 1250KV Brushless Motor](https://sunnyskyusa.com/products/sunnysky-x2216-brushless-motors) | 1 | $18.99 | $18.99 |
| [Holybro Tekko32 F4 45A ESC (AM32)](https://www.readymaderc.com/products/details/87186-holybro-tekko32-f4-45a-esc-am32) | 1 | $22.50 | $22.50 |
| [Mean Well GST60A12-P1J 12 V 5 A Power Supply](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST60A12-P1J/7703712) | 1 | $19.40 | $19.40 |
| Import tariff on power supply (about 21%) | 1 | $4.07 | $4.07 |
| [Pololu D24V10F5 5 V Regulator](https://www.pololu.com/product/2831) | 1 | $13.95 | $13.95 |
| [Omron SS-5GL Lid Interlock Switch](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/SS-5GL/272367) | 1 | $2.09 | $2.09 |
| [E-Switch RA1113112R Power Rocker Switch](https://www.digikey.com/en/products/detail/e-switch/RA1113112R/3778055) | 1 | $0.88 | $0.88 |
| [Adafruit 368 DC Jack to Screw Terminal](https://www.digikey.com/en/products/detail/adafruit-industries-llc/368/5629434) | 1 | $2.00 | $2.00 |
| **Total Build Price** | | | **$83.88** |

Already on hand (no cost): ESP32-S3 dev board, PLA for printed parts (about 350 g, Anderson Labs), Ø93 × 3 mm lid window (printed PLA for now), double-sided Kapton tape, M3 screws and wire, AC power cord (C13; if none, [Mean Well YP12-YC12](https://www.digikey.com/en/products/detail/mean-well-usa-inc/YP12-YC12/7707223)). Not included: shipping, tax. All parts ship from US vendors. Prices checked 11/16/26; ordered 11/30/26.

## Chuck
The chip sits in a recessed pocket (10.3 mm wide, 0.45 mm deep) on a printed PLA chuck (Ø40 mm). The pocket takes the sideways force when spinning. Double-sided Kapton tape can keep the chip from lifting; the first runs were done without tape.

## Motor & Drive
The motor is a SunnySky X2216 1250KV brushless motor, driven by a Holybro Tekko32 ESC running open-source AM32 firmware. The ESC reports the actual RPM over a serial telemetry wire. A printed hub is fixed to the motor with three M2 screws, and the chuck is fixed to the hub with two M3 screws, so the chuck can be swapped without removing the motor.

## Controller
![Spinner control diagram](spinner_control_diagram.jpg)

An ESP32-S3 sends DShot300 speed commands to the ESC and reads RPM back from the telemetry wire. Opening the lid triggers a slow stop instead of a hard brake.

**Working now:** a test program that raises the throttle in steps, holds for 5 s and ramps down. It starts when the lid closes and logs RPM, voltage, current and temperature over USB.

**Still to do:** closed-loop speed control and recipes from a laptop. The planned recipe is 300 RPM start, 1500 RPM/s ramp, 5–180 s hold, then a controlled ramp down, the same profile as the [CMU Hacker Fab spin coater](https://docs.hackerfab.org/home/fab-toolkit/spincoater).

V1 powers the ESP32 from the laptop USB port, so the 5 V regulator in the diagram is not connected yet.

| Signal | From | To | Notes |
|---|---|---|---|
| Speed command (DShot300) | ESP32-S3 GPIO5 | ESC signal pad | |
| RPM telemetry (UART, 115200 8N1) | ESC TX pad | ESP32-S3 GPIO6 | |
| Lid interlock | Omron SS-5GL | ESP32-S3 GPIO4 to GND | Open lid = stop |
| USB serial | ESP32-S3 USB | Laptop | RPM log out; recipes in (planned) |

## Enclosure & Catch Bowl
A round printed body (Ø132 mm) holds the motor and electronics. The catch bowl (Ø95.5 × 32 mm) sits in the top of the body and lifts out for cleaning. A hinged lid presses the interlock switch when closed. Overall size with lid: about 132 × 151 × 72 mm.

The lid window is printed PLA for now. It will be replaced with polycarbonate before any photoresist is used.

## Electrostatic Chuck (Phase 2)
![Electrostatic chuck concept sketch](electrostatic_chuck_sketch.jpg)

An electrostatic chuck is designed and calculated for the final version (Phase 2, 10k RPM, no tape). It needs lab safety approval for high voltage before any testing. Schedule: Phase 2 in the [timeline](#/gen-one/spinner#timeline).
