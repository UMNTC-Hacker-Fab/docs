# Leonard Jin

I'm building the maskless lithography stepper. I'm also leading the gen one fab to design and assemble the machines by the end of Fall 2026 semester.
## Weekly Update #5 (12/7/26)
Fully assembled the stepper this week and tested the projector and camera.

![stepper assembly](img/stepper_exposure_test.png)
![stepper assembly bright](img/stepper_exposure_test_flash.png)

Next:
- Debug projector
- XYZ stage firmware
- Prepare fab update for Dec 19th 11AM hacker fab status presentation

## Weekly Update #4 (11/30/26)
- Waterjetted the stepper base plate and tapped holes with 1/4"-20 threading. Screwed on the optical beams (1/4"-20 on bottom and #8-32 on top) and attached the top plate with #8-32 screws and washers. I borrowed the tap and oil from Gopher Motosports, thanks to Carson
- Waterjetted the stepper projector-to-optics adapter plate. I tapped the 2.5mm holes with M3 threads and countersunk the 2.2mm M2 clearance holes for the screw heads of the black Anderson Lab screws
- **UV LED PCB**: Soldered the UV LED PCB with Bear. We tested the LED to make sure they were working before soldering both on at once. We placed solder and flux on the copper pads, then used the hot plate to heat up the copper to melt the solder. We carefully placed the UV LED on the copper core while it was on the hot plate - this took us multiple tries before we placed the LEDs without shorting. After we were sure the LED's worked we soldered on the pins using the same approach
- **3D printing**: I 3D printed all of the parts again. The 3d printed parts were cracking on the print lines when I tightened the screws. To fix this, I'm going to reprint some of the parts tilted at an angle in Prusaslicer so they won't easily crack.
- **XYZ stage motion stability**: I tested the XYZ stage motors and micrometers. When the motors are rotating the micrometers they are causing the 3d printed mounts to wobble and rotate with the micrometers motion. This is probably because the mircometers are not securely attached to their mounts, after being hammered by the mallet some of the superglue might have worn off. I'm going to test it again with micrometers from the new stage or superglue the micrometer to their mounts.

### Next
**Stepper**
- I need to calibrate and properly setup the frimware for the XYZ stage
- Attach UV LED PCB to the projector and attach the projector to the optics
- Setup and test projector and camera software
- Reprint xyz stage y and z motor mounts
- Complete the CAD for the V2 stepper frame
**Microplotter**
- Finish the CAD for the microplotter and send the BOM to be purchased by Prof. Cho
**Probe Station**
- Acquire the components we need to setup the probe station
**Fab**
- Follow-up with Fab2
- Do research on how to get gas cylinders for sputterer and other processes that require gasses
- Send out recruitment announcement 

## Weekly Update #3 (11/23/26)
Last week I was busy with exams so I didn't get much done.

I setup a meeting with Basler Wednesday morning to discuss camera software. This week I'll work on finish the stepper and microplotter frames.

Ro and Emilea from Fab2 are currently talking with Alexander and others at the company about the sponsorship. He said we'll hear back from them on the week of 11/30 - 12/4.

## Weekly Update #2 (11/16/26)
![Beamsplitter mirror](img/beamsplitter_mirror.png)
![Stepper optics](img/stepper_optics.png)
![Mitutoyo Plan Apo 10x objective](img/mitoyo_apo10_objective.png)
![Finite vs infinite conjugate objective](img/finite_vs_infinite_conjugate_objective.png)

The SM1A3 objective to SM1 thread adapters are arriving at the end of November, so to get around this blocker I found that the 10x Mitutoyo objective in our probe station had SM1 threads and can replace the 10x PLAN objective from Edmund Optics. The main difference is the Mitutoyo is an infinite conjugate objective that is designed to receive collimated light from a lens, but it can still work without the collimator.

![Main frame front view](img/main_frame_front_view.png)
![Main frame side view](img/main_frame_side_view.png)
![Main frame top view](img/main_frame_top_view.png)

Worked on modifying main frame created by Toby from CMU Hacker Fab for the XYZ stage in V2.1+, this frame is for the [Diffraction Limited nanopositioner](https://github.com/0x23/MicroManipulatorStepper)

![Mech XYZ front view](img/mech_xyz_front_view.png)
![Mech XYZ side view](img/mech_xyz_side_view.png)
![Project assembly bottom view](img/project_assem_bottom_view.png)
![Project assembly front view](img/project_assem_front_view.png)

Building towards a complete assembly for the stepper V2.1+.

## Weekly Update #1 (11/9/26)
- TI Projector arrived
- DigiKey components arrived
- ThorLabs optical components arrived

![Waterjetted stepper to plate.](img/stepper_top_plate.png)

**Waterjetting top plate**:I met up with Carson from GopherMotorsports who taught me how to waterjet. We waterjetted the top plate of the stepper that holds the projection system. Carson also said in the future motorsports is willing to share their scrap metal and we can also setup a way for us to purchase raw materials from them :D

**CAD assembly**: I've been building the complete CAD assembly for the stepper. I met up with Dominic a mechE who helped me with solidworks. I got the NEMA 11 stepper motors from grabcad.com and extrude cutted them in SolidWorks so that they matched the exact length of the motors we purchased. I also pulled the proximity sensors from grabcad and mated both the motors and the sensors to the xyz stage assembly. The inductive proximity sensors are interesting, going to create a short doc on how they work

![Sensor mount top view.](img/sensor_mount_top_view.png)
![Sensor mount side view.](img/sensor_mount_side_view.png)

I realized the 3d printed sensor mounts looked fragile and may break or wobble. This design could be intentional given that Sky from CMU said that they had poor tolerance with the xyz stage and told me to reachout to Carson (Calix on discord) to ask him about the design. The notch is clearance for the proximity sensor nut. 

![X and Y motor mount overlap.](img/motor_mount_overlap.png)

The Y and Z motor mounts for the stepper are overalapping at on point so I carved a rectangular notch in solid works to account for that overlap. I'm not sure how Harshit and Davit were able to assemble the xyz stage with two parts overlapping, but we will have to reprint the motor mounts.

![Toby's CMU Hacker Fab stepper xyz frame design.](img/toby_xyz_stage_frame_design.png)

**XYZ Stage frame**: One of the goals is to improve positioning accuracy of the stepper. I was curious about CMU's stepper frame design so I reached out to Toby from CMU. Toby came up with the cool frame and the tennis ball dampeners at the bottom. The design made the optical and stage one rigid system so vibration effects would be mitigated. Reminds me of a common-mode amplifier in analog design. Tennis balls just worked and that was clever. Toby kindly shared the cad models and 3d printing setup. He mentioned if we can't print this large frame, I can slice sit in half and superglue the parts together. I will recreate this frame for our stepper once midterms are over, right now our current design does not require this frame

**XYZ Stage base plate**: We need a base plate which in cmu's case was an optical table (which doesn't have pneumatic vibration dampening) its just a table with screw holes. I emailed Prof. Ilic and asked him if he had an extra optical breadboard, if not we can 3D print a base plate that serves the same purpose. Ideal Vacuum Products also makes optical breadboards for about $80 so maybe we can ask them for one.

![DMD progressive fabricated array diagram.](img/dmd_research.png)

**DMD and DLP research**: I've also done a lot research on DMDs. They are 3 layer that are fabricated MEMS devices. The digital miromirror device (DMD) in the TI Digital Light Processing (DLP) projector uses a specific type of optical mems device known as a spatial light modulator. I will do more research and organize my findings into a presentation to explain this projection system from the ground up. I also sent an email to Larry Hornbeck the inventor of the dmd dlp projection system, currently a professor at UT Austin.

**Onris' talk**: After Onri's talk I looked into using egg-whites as the resist. According to paper Onri referenced you need light in the DUV range around 230nm for the patterning process to work. Setting up an optical system for DUV projection is going to be difficult and hasn't been done DIY. There are also safety issues with light in the DUV range. However, we can spin on egg-whites and if we can get our hands on some film thickness characterize equipment like ellipsometer and/or profilometer we can measure the film's thickness and surface uniformity. That would be an interesting expirement
