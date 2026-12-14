# Teaching design

## The course
**EEEB3011 Microprocessor System Lab** is a hands-on laboratory course. Students program a PIC18F4550 on the PTK40A training kit using MPLAB X, the XC8 compiler, the pic-as assembler and a PICkit 2 programmer. The course runs a Lab Preview and seven experiments:

| | Experiment |
|---|---|
| Preview | Introduction to the PIC18F4550, the PTK40A, MPLAB X, Proteus and the PICkit 2 |
| 1 | Data manipulation |
| 2 | Elementary input/output programming |
| 3 | The interrupt and polling system |
| 4 | Intermediate I/O: keypad and LCD |
| 5 | Timers and counters |
| 6 | Motor control: stepper and DC motor with PWM |
| 7 | Serial communication (UART) |

The experiment procedures and programs are adapted from UNITEN departmental lab manuals. They are delivered to enrolled students through the university LMS and are not published in this repository. The public version includes one original demonstration experiment instead.

## Learning problems addressed

| Problem | Design response |
|---|---|
| Lab hours are mostly spent on setup and first-time debugging | Students write and test each task before the session, on a board wired like the real kit |
| Pre-lab reading is passive | The pre-lab is active: each procedure step loads a program to complete and run, with a check-off list |
| Beginners cannot tell wiring, jumper, configuration and logic faults apart | The simulation shows pin states, register values and plain-language hints for the common faults; jumpers are visible and explained |
| C and assembly feel like separate subjects | Every lesson exists in both languages on the same hardware, with a C/Assembly switch |
| The hardware is only available in the lab | The simulator runs on any laptop or phone, at any time |
| Students skip parts of the procedure | Completion is gated: a lab session is only complete when every step's checks are ticked |

## The flipped-lab cycle

1. **Before the lab.** In that week's LMS topic, students open the embedded experiment. They read the objectives and introduction, then step through the procedure. Each task's program loads into the editor and the jumpers are set automatically, so they can write and test it on the virtual board.
2. **During the lab.** Students recreate the project in MPLAB X, program the PTK40A, and verify the behaviour they already predicted. That frees lab time for extensions, debugging on real hardware, and discussion with the instructor.
3. **After the lab.** The final step lists the report questions. The 14 progressive lessons (LED patterns through to an ADC voltmeter with LCD and UART) support revision and the mini-project.

## Principles applied

- **Fidelity to the real equipment.** The simulated board copies the actual lab wiring, including the CD4511 latch behaviour and the jumpers. Skills therefore transfer directly, and nothing has to be "un-learned" in the lab.
- **Scaffolding and gradual release.** Lessons move from a complete working program, to "modify this", to "complete this". Lab tasks give starter code with clearly marked gaps.
- **Immediate, specific feedback.** Errors point to a line and explain the cause. Hardware-level hints explain why the board is not doing what the student expects.
- **Visible thinking.** In assembly, W, STATUS, the PC, the stack and the student's variables update live, and students can single-step. In C, the board's pins and callouts tie each statement to the hardware it affects.
- **Mastery checkpoints.** Step check-offs and gated completion structure self-study, and give students a clear sense of when they are done.
- **Access and equity.** There is nothing to install. The page works offline once loaded and runs on low-end devices and phones.

## Fit with blended learning
The design fits a **flipped classroom** model of blended learning. The online component (the virtual lab in the LMS) prepares students for the face-to-face lab, and the face-to-face session builds on that preparation rather than repeating it. Each experiment provides a self-contained online activity per week.

## Evaluating impact (planned)
Suggested measures for the semester the tool is used:
- the share of students arriving at the lab with a working program, compared with previous cohorts;
- the time to first successful hardware run in the lab session;
- lab report and lab test marks compared with previous cohorts;
- a short student survey on preparedness, confidence and usefulness;
- usage evidence from the LMS: views of each embedded lab page.

*(Results will be added here when available.)*
