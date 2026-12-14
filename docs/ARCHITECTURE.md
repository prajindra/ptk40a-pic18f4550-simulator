# Architecture

The application is a single HTML page. It has no build tools, frameworks or server: it is plain HTML, CSS and JavaScript. That was a deliberate choice. The file can be uploaded to any LMS, opened from a USB stick in a lab with no internet, or hosted on GitHub Pages, and it will behave the same everywhere.

```mermaid
flowchart TB
  subgraph UI["06-ui · interface"]
    ED[Code editor<br/>C / assembly] --> RUN{Run}
    STEP[Lab stepper<br/>steps · check-offs · completion]
    BOARD[SVG board<br/>callouts · jumpers · zoom]
  end
  subgraph ENGINE["02-engine · simulation"]
    RUN -->|C| CC[C-subset compiler] --> GEN[async JS + virtual clock]
    RUN -->|asm| ASM[Assembler] --> CPU[PIC18 CPU]
    GEN --> MACH[(Machine<br/>SFR file · ports)]
    CPU --> MACH
    MACH --> PER[ADC · Timer0 · INT0 · USART · CCP1/Timer2 PWM]
    PER --> HW[PTK40A board model]
  end
  HW -->|frame loop| BOARD
  BOARD -->|switches · keypad · pot · LM35 · serial in| MACH
  CONTENT["03/04/05 · lessons and labs<br/>(data: text, programs, checks, jumpers)"] --> UI
```

## 1. The machine model

`PicSim.createMachine()` builds one object that represents the PIC18F4550 plus the PTK40A around it.

- **Special-function registers** are defined once, with their reset values and named bit fields (`INTCON.GIE`, `ADCON0.GO_DONE`, `T0CON.T08BIT` and so on). The same table serves `INTCONbits.GIE = 1` in C and `bsf INTCON, 7, a` in assembly. It also lets the register panel label the bits.
- **Ports** model `TRIS`, `PORT` and `LAT` separately. Reading `PORTx` returns pin levels, so an input pin reads the switch and an output pin reads its latch. That is the behaviour students need to understand on the real chip.
- **Peripherals** are advanced on the simulated clock:
  - the ADC: `ADON`, `GO/DONE`, `ADIF`, `ADCON1` analog/digital configuration and left or right justification (the conversion completes immediately);
  - Timer0: 8 or 16 bit, prescaler, internal or T0CKI source;
  - INT0 on RB0;
  - the USART: transmit and receive, `RCIF`/`TXIF`, the baud-rate generator;
  - Timer2 with CCP1 PWM.

## 2. Two front-ends, one machine

### C (XC8 dialect)
A hand-written lexer, preprocessor (`#define`, `#include` of the virtual lab headers `lcd.h`, `timer0.h`, `usart.h`, `pwm.h`) and recursive-descent parser produce JavaScript. Each C function becomes an `async` function. Delays and polling loops `await` the virtual clock, so a `while(1)` loop never freezes the browser tab. Integer types are wrapped to their C widths (8, 16 or 32 bit, signed or unsigned), so overflow behaves as it does in XC8. Constructs outside the course subset are rejected with a plain-language message.

### Assembly (pic-as)
A two-pass assembler understands the pic-as conventions taught in the course:
- `PROCESSOR`, `CONFIG`, `#include <xc.inc>`;
- `PSECT` sections (`resetVec`/`resetVect`, `isrhVec`, `udata_acs`, `code`);
- `DS`, `DB` and `DW`;
- the access-bank operand (`a` / `c`).

It places code at the reset vector (0x0000) and the interrupt vectors (0x0008 and 0x0018). The emulator then executes the PIC18 instruction set one instruction at a time, updating `STATUS` flags (C, DC, Z, OV, N), `BSR`, the hardware stack, indirect addressing through `FSR`/`INDF` and the table pointer. Instruction timing is counted in instruction cycles (Fosc/4), which keeps software delay loops accurate. Pause and single-step work at instruction level.

Because both paths write the same register file, the board model, the hints and the tests do not care which language produced the behaviour.

## 3. The PTK40A board model

The board is modelled from the lab-manual schematics.

| Part | Connection | Behaviour modelled |
|---|---|---|
| 8 LEDs | RD0–RD7 | active high |
| 2 × 7-segment | CD4511 BCD on RD0–RD3, latch enable RE0 (left) and RE1 (right) | low = follow inputs, high = hold; codes 10–15 blank |
| 16×2 LCD | data RD0–RD7, RS = RA2, E = RA3, backlight RA1 | HD44780 command set: falling-edge latch, cursor, clear, entry mode; warns if data is sent before initialisation |
| SW1–SW3 | RB0–RB2 | active low, shared with keypad columns |
| 4×4 keypad | rows RD4–RD7, columns RB0–RB3 | matrix scanning: a key pulls its column low only while its row is driven low |
| Buzzer | RC2 through JP10 | active buzzer, audible in the browser |
| Stepper / DC motor | L293D, RB4–RB7, enable RC2 (PWM) | stepper coil sequence at 1.8°/step; DC motor speed follows PWM duty and direction follows IN1/IN2; JP20/21 select which motor |
| Encoder | 8-slot disc to T0CKI (RA4) | Timer0 counts slots as the disc turns |
| AN0 | potentiometer or LM35 by jumper | slider voltage or temperature (10 mV/°C) |
| UART | RC6 / RC7 | serial monitor with input |

Jumpers are part of the model. With JP10 on BUZZER, for example, the L293D enable is not driven, and the page explains why the motor does not turn.

## 4. Content as data

Lessons and labs are plain data objects, kept separate from the engine. Each holds:
- the explanatory text and objectives;
- callouts linking board parts to the text;
- for each task: the program (C or assembly), the file name, the jumper settings, the check-off items, and the pre-lab and report questions.

This separation is also what allows a public build: the course experiments (UNITEN material) live in their own content file, which is swapped for `05-labs-demo.html` in this repository.

Adding an experiment means adding one object; no engine change is needed.

## 5. Interface

- **Layouts.** On wide screens the board sits on top, with notes on the left and code on the right below it. On phones everything stacks, with bottom navigation. **Embed mode** (`#embed-<id>`) removes the site chrome so a single lab sits cleanly inside an LMS page.
- **Lab stepper.** Each lab procedure is a sequence of steps: Before you start, one step per task, then Report and finish. Progress, ticks and completion are stored per lab in the browser's `localStorage`. Completion is only possible once every check-off is ticked, and unticking an item later withdraws it.
- **Rendering.** The board is one SVG, updated by a `requestAnimationFrame` loop that reads the machine state. A busy program therefore cannot make the interface stutter.

## 6. Testing

`tests/smoke_test.py` drives the page in headless Chromium with Playwright:
- every lesson in C and in assembly (28 programs);
- every lab program (3 in this public build; 22 in the course build).

Each run fails on any compile, assembly or runtime error and on any JavaScript page error. It also checks known outputs: the LCD greeting, the voltmeter reading of 2.50 V at the default potentiometer setting, and UART output. During development, separate interaction tests also covered:
- switch patterns;
- keypad entry shown on the LCD;
- the encoder counting 8 slots per revolution;
- stepper angles;
- the DC motor speed at 100 % PWM;
- serial echo;
- the full lab-completion flow inside a mock LMS page.
