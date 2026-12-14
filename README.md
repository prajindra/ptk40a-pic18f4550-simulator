# Learn PIC18F4550: a browser-based virtual lab for the PTK40A trainer

An interactive, zero-install virtual laboratory for teaching microcontroller programming on the **PIC18F4550** and the **PTK40A training kit**. Students write real **MPLAB X–compatible C (XC8) and assembly (pic-as)** code in the browser, run it on a faithful simulation of the actual lab board, and work through each lab experiment step by step, before and after they meet the physical hardware.

Built for **EEEB3011 Microprocessor System Lab** at Universiti Tenaga Nasional (UNITEN), and delivered to students through the university's Moodle-based LMS (Brighten).

### ▶ [Live demo](https://prajindra.github.io/ptk40a-pic18f4550-simulator/)

No sign-in, no install. Open it on a laptop or phone and press **Run**.

![The simulated PTK40A board running a running-light program](docs/screenshots/demo-running-light.gif)

---

## At a glance

| | |
|---|---|
| **What it is** | A complete virtual lab: simulated hardware, two compilers, guided lessons and step-by-step lab experiments in one web page |
| **Audience** | Undergraduate electrical and electronic engineering students (EEEB3011; content also supports Microprocessor Systems, EEEB2043/2044) |
| **Languages taught** | C (XC8 dialect) and PIC18 assembly (pic-as), side by side for every lesson |
| **Content** | 14 progressive lessons × 2 languages (public), plus the course's Lab Preview and Experiments 1–7 (22 lab programs; LMS only, [see below](#lab-experiments)) |
| **Hardware modelled** | The PTK40A as wired in the lab: LEDs, two-digit 7-segment (CD4511), 16×2 LCD, 4×4 keypad, switches, buzzer, stepper and DC motor (L293D), encoder, potentiometer / LM35, UART |
| **Delivery** | One self-contained HTML file (~300 KB, no server, no dependencies); embedded lab-by-lab in the LMS weekly topics |
| **Verification** | Automated browser test runs every program and checks its outputs: 31 in this public version, 50 in the full course version |

---

## Why I built it

Teaching a microcontroller lab runs into the same problems every semester:

- **Hardware time is scarce.** Students only touch the PTK40A during scheduled lab hours, so most of the session goes on setting up and first-time debugging instead of learning.
- **Students arrive unprepared.** Reading a lab sheet is not the same as having run the code. Pre-lab work is hard to make meaningful without the kit.
- **Hardware errors are opaque.** When an LED does not light, a beginner cannot tell a wiring, jumper, configuration or logic fault apart.
- **C and assembly are taught separately.** Students rarely see how one maps onto the other on the same chip.

This project moves the first, error-prone part of every experiment *before* the lab. Students can open the exact experiment in their LMS topic, read the procedure, write the program and see it work on a board that is wired exactly like the real one. The lab session is then spent verifying on hardware, extending the task and discussing results.

---

## Features

### A faithful copy of the lab board
The simulated board follows the PTK40A schematics in the lab manual, pin for pin. LEDs sit on PORTD. The 7-segment digits are driven through **CD4511 BCD decoders with latch enables on RE0/RE1**, so students meet the same latch behaviour as on the kit. The LCD uses RS = RA2 and E = RA3, switches are active-low on RB0–RB2, and the motors run through the L293D with the jumpers that select stepper or DC. Board jumpers (JP10, JP20/21, AN0 select) can be toggled on screen, and each experiment sets them for you.

![Full site: board on top, notes and code below](docs/screenshots/full-site.png)

### Real code, in both languages
- **C (XC8 style).** A purpose-built compiler handles the C subset used in the course: `TRISx`/`PORTx`/`LATx`, `xxxbits.` register fields, `__delay_ms`, interrupts (`__interrupt()`), `printf` over UART, `#define`, `switch`, arrays, functions, `float` and more. Unsupported constructs (such as `struct`) give a clear message instead of failing silently.
- **Assembly (pic-as).** An assembler and instruction-level CPU emulator cover the PIC18 instruction set, with `PSECT`, `CONFIG`, `#include <xc.inc>`, `DS`, `DB`/`DW` tables and the reset and interrupt vectors. Students see **W, STATUS, BSR, PC, the stack and their own variables** update live, and can **pause and single-step**.
- Every program is written to **build unchanged in MPLAB X** with XC8 or pic-as. Each lesson includes the MPLAB X project settings (linker options such as `-presetVec=0h`).

![C lesson driving the 16×2 LCD](docs/screenshots/lesson-lcd-c.png)

![Assembly voltmeter with live registers](docs/screenshots/lesson-voltmeter-asm.png)

### Lab experiments as guided, gated procedures
<a id="lab-experiments"></a>
In the course version, the EEEB3011 Lab Preview and Experiments 1–7 are built in. Each has its objectives, pre-lab, introduction, set-up and tasks, with starter programs in C or assembly:

| | Experiment | What students do on the simulated board |
|---|---|---|
| Preview | Tools and workflow | Build a first program in MPLAB X and run it with the switches and LEDs |
| 1 | Data manipulation | Addition, subtraction, logic and rotate instructions in assembly, stepped one instruction at a time |
| 2 | Elementary I/O | Read switches; drive LEDs, the buzzer and the 7-segment display |
| 3 | Interrupts and polling | Compare polling with the INT0 interrupt |
| 4 | Intermediate I/O | Write and scroll text on the LCD; scan the 4×4 keypad |
| 5 | Timer/counter | Count encoder slots with Timer0 as a counter, shown on the LEDs and 7-segment |
| 6 | Motor control | Step the stepper motor; set the DC motor's speed and direction with PWM |
| 7 | Serial communication | Send characters and strings, receive input and convert to ASCII over the UART |

> **Why the experiments are not in this repository.** The procedures, starter programs and questions are adapted from UNITEN departmental lab manuals. That is protected university course material, so it is available only to enrolled students through the university LMS. To show how the lab procedures work, this public version includes one **original demonstration experiment** (switches, LEDs, 7-segment and buzzer) written for this repository.

In the procedure view:

- each task is a **step**: opening it loads that task's program into the editor and sets the jumpers;
- each step has its own **check-off list**;
- the final **Report and finish** step lists the report questions. It only allows **Complete session** once every item in every step is ticked, and it names the steps that are still missing.

<p>
<img src="docs/screenshots/lms-embed-step.png" width="62%" alt="Lab embedded in the LMS, showing a procedure step">
<img src="docs/screenshots/session-complete.png" width="34%" alt="Session complete after all steps are ticked off">
</p>

### Feedback a beginner can act on
- Compile errors point to the line, in plain language.
- **Teaching hints** catch the classic mistakes: writing to the LCD before initialising it, reading an analog channel that `ADCON1` has set as digital, starting the ADC with `ADON` off, sending on the UART with the transmitter disabled, a motor jumper in the wrong position, the wrong oscillator setting, and an assembly program that runs off its last instruction.
- A **serial monitor** shows UART output and can send keystrokes back to the program.
- Callouts on the board link each part of the code to the hardware it drives.

### Built for the LMS
Any lab can be opened in a compact **embed mode** (`#embed-lab-demo` here, or `#embed-lab-3` in the course version) designed to sit inside an LMS page: the board on top, the procedure on the left and the code on the right. Each weekly topic in the course page embeds only that week's experiment. See [docs/LMS-INTEGRATION.md](docs/LMS-INTEGRATION.md).

### Works on any device
The layout adapts from a wide monitor down to a phone, with a bottom navigation bar and a pan-and-zoom board.

<img src="docs/screenshots/mobile.png" width="260" alt="Mobile layout">

---

## How it works

The page contains two front-ends feeding one hardware model. Everything runs in the browser, with no server.

```mermaid
flowchart LR
  subgraph Editor
    C[C source<br/>XC8 dialect]
    A[Assembly source<br/>pic-as]
  end
  C --> CC[C-subset compiler<br/>lexer · parser · type checks]
  CC --> JS[Generated async JavaScript<br/>with simulated clock]
  A --> AS[Two-pass assembler<br/>PSECTs · vectors · macros]
  AS --> CPU[PIC18 CPU emulator<br/>instruction-accurate]
  JS --> M[(Machine model<br/>SFRs · ports · TRIS/LAT)]
  CPU --> M
  M --> P[Peripherals<br/>ADC · Timer0 · interrupts · USART · CCP1 PWM]
  P --> B[PTK40A board model<br/>CD4511 · HD44780 LCD · keypad · L293D · encoder]
  B --> R[SVG board renderer<br/>LEDs · digits · LCD · motors]
  R -->|switches · keypad · pot · serial| M
```

Key design decisions are explained in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). In brief:

- **One machine, two languages.** The C path and the assembly path both drive the same special-function-register model. A lesson therefore behaves identically in either language, and the board cannot tell which one wrote to `PORTD`.
- **Simulated time, not wall-clock time.** Delays, instruction cycles and timer overflows are counted against a virtual 20 MHz clock, so `__delay_ms(500)` and a nested-loop assembly delay both take half a simulated second.
- **Hardware behaviour, not pictures.** The display is a CD4511 latch model and the LCD is an HD44780 controller model. The stepper follows the coil sequence at 1.8° per step, and the slotted encoder disc clocks Timer0 through T0CKI. Wrong code produces the same wrong behaviour as on the kit.

---

## Teaching design

The project is designed around a **flipped-lab** model:

1. **Before the lab** (in the LMS topic for that week): students read the objectives, then step through the procedure, writing and testing each task on the virtual board.
2. **In the lab**: they build the same program in MPLAB X, program the PTK40A with the PICkit 2, verify it, and attempt extensions.
3. **After the lab**: the Report and finish step lists the report questions. The 14 lessons remain available for revision and for the mini-project.

More detail on the learning design, the alignment with blended-learning practice and how impact can be evaluated is in [docs/TEACHING-DESIGN.md](docs/TEACHING-DESIGN.md).

---

## Repository layout

```
index.html            the complete application (built from src/), served by GitHub Pages
src/
  01-shell.html       page structure, styles and responsive layouts
  02-engine.html      C compiler, assembler, PIC18 CPU, machine and peripheral model, base lessons
  03-lessons-c.html   lesson content updated for the real PTK40A wiring
  04-lessons-asm.html assembly (pic-as) version of all 14 lessons
  05-labs-demo.html   the demonstration experiment (the course experiments are not published)
  06-ui.html          board drawing, editor, navigation, lab stepper, embed mode
build.sh              concatenates src/ into index.html
tests/smoke_test.py   runs every lesson and lab program in a headless browser
docs/                 architecture, teaching design, LMS integration, screenshots
```

### Run locally
Open `index.html` in any modern browser. Nothing else is needed.

### Rebuild after editing a source part
```sh
./build.sh
```

### Run the tests
```sh
pip install playwright && python -m playwright install chromium
python tests/smoke_test.py
```

The test opens every lesson in both languages and every lab program (28 + 3 here), runs each one and checks for compile or runtime errors. It also checks known outputs: the LCD greeting, a voltmeter reading of 2.50 V from the potentiometer, and UART output.

---

## Author

**Ir. Ts. Dr. Prajindra Sankar Krishnan**, Senior Lecturer, College of Engineering, Universiti Tenaga Nasional (UNITEN), Malaysia

Concept, teaching design, lesson content and validation against the PTK40A hardware by the author. The software was developed with AI pair-programming assistance.

---

## Licence

© 2026 Ir. Ts. Dr. Prajindra Sankar Krishnan. All rights reserved. You are welcome to view the source and use the live demo for evaluation. Please contact the author before reusing the code or the content. The EEEB3011 lab experiments are UNITEN course material and are not included in this repository.
