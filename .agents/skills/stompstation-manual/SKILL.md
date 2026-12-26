---
name: stompstation-manual
description: >-
  Provides reference and quick access to the official Sonulab StompStation PRO User Manual
  (manual.pdf). Use when querying hardware features, dynamic 16-block chain, 60 presets,
  MIDI CC table (CC 1–22), MIDI PC mapping, effect blocks, expression calibration, and troubleshooting.
---

# StompStation PRO Manual Skill

## Overview
This skill provides a structured reference and index to the official **Sonulab StompStation PRO User Manual** located in the workspace root at:
`c:\Users\dariu\agy\agy-sonulab\manual.pdf` (70 pages, covers firmware v1.4–v2.0+).

## Manual Structure & Topic Map

| Chapter / Topic | Pages in `manual.pdf` | Key Contents |
| :--- | :--- | :--- |
| **Safety & Regulation** | 5–7 | Power requirements (9V DC 1000mA center-negative), hearing safety, CE/WEEE |
| **Hardware & Panel Overview** | 8–11, 16 | BROWSE/VOLUME encoder, F1–F4 knobs, footswitches A/B/C, display layout |
| **Feature Inventory** | 12–15 | 60 presets, 20 banks, dual NAM A2 slots, stereo IRs, 16-block dynamic chain |
| **Usage Guide & Navigation** | 16–25 | Home Screen (Live Mode), Chain Screen (Dynamic Chain Editor), Reordering blocks |
| **System Settings** | 26–28 | Tuner, Input settings, Pickup Sim block, Misc, **Ctrl (Expression Calibration)** |
| **Preset Global (Master)** | 29 | Master Volume, IN 2 Volume, Tap/Preset Tempo, Preset Level |
| **Gate (Noise Gate)** | 30–32 | Threshold, Attack, Release, Hysteresis |
| **Pitch (Harmonizer)** | 33–35 | Dual Voice Pitch Engine, Semitone intervals, Harmony, Detune, Mix |
| **Expr (Expression / Wah)** | 36–41 | Volume pedal, Boost, Wah (Mode: Cry/Vintage, Sweep, Position, Off Value) |
| **Multi Mod (Modulation)** | 42–44 | Chorus, Flanger, Phaser, Tremolo, Stereo Phase, Emphasis |
| **Vintage Flanger & Chorus** | 45–48 | Analog modeled vintage modulation engines |
| **Drive / Amp (NAM Player)** | 49–50 | Native NAM Player (A2), Gain, Volume, Sag, dual NAM engine |
| **IR (Stereo IR Loader)** | 51–52 | Dual stereo cabinet impulses, Level, High/Low cut |
| **EQ (8-Band Graphic EQ)** | 53–55 | 8 peaking bands (100 Hz–12.8 kHz), Lo Cut & Hi Cut (12/24 dB/oct slope) |
| **Delay (Stereo Delay)** | 56–58 | Time, Repeats, Mix, Analog BBD, Tape, Stereo Spread & Bouncing |
| **Reverb Engine** | 59–61 | Multi-algorithm (Galaxy, Room, Hall, Spring, Plate Reverb) |
| **Controls, MIDI & Expression** | 62–66 | MIDI Channel, Fixed CC 1–22 table, PC 0–59 grid, Controllers 1/2/3, LEARN mode |
| **Troubleshooting & Low Power** | 67–69 | Low Power warning, factory reset, audio issues, M-VAVE Chocolate pairing |

---

## Quick Reference: Fixed MIDI CC Table

| CC # | Function | Behavior / Value |
| :--- | :--- | :--- |
| **CC 1** | Drive — Enable | 0–63: OFF, 64–127: ON |
| **CC 2** | Modulation (pre) — Enable | 0–63: OFF, 64–127: ON |
| **CC 3** | Amp (NAM 1) — Enable | 0–63: OFF, 64–127: ON |
| **CC 4** | IR — Enable | 0–63: OFF, 64–127: ON |
| **CC 5** | Reverb — Enable | 0–63: OFF, 64–127: ON |
| **CC 6** | Modulation (post) — Enable | 0–63: OFF, 64–127: ON |
| **CC 7** | Modulation — Tremolo: Enable | 0–63: OFF, 64–127: ON |
| **CC 8** | Compressor — Enable | 0–63: OFF, 64–127: ON |
| **CC 9** | Gate — Enable | 0–63: OFF, 64–127: ON |
| **CC 10** | Delay 1 — Enable | 0–63: OFF, 64–127: ON |
| **CC 11** | Tuner — Enable | 0–63: OFF, 64–127: ON |
| **CC 12** | Expr — Enable | 0–63: OFF, 64–127: ON |
| **CC 13** | Expr — Boost: Enable | 0–63: OFF, 64–127: ON |
| **CC 14** | Expr — Wah: Enable | 0–63: OFF, 64–127: ON |
| **CC 15** | **EQ — Enable** | **0–63: OFF, 64–127: ON** |
| **CC 16** | Pitch — Enable | 0–63: OFF, 64–127: ON |
| **CC 20** | Global Volume (Master) | Continuous 0–127 |
| **CC 21** | Preset UP | Trigger (next preset) |
| **CC 22** | Preset DOWN | Trigger (previous preset) |

*(CC 0–31 are reserved for system/fixed CCs; custom assignable controllers 1/2/3 use range 32–127).*

---

## Python Helper for Reading Specific Manual Pages
When detailed information or verbatim quotes are needed from `manual.pdf`, use:

```powershell
.\.venv\Scripts\python.exe -c "
import sys, pypdf
sys.stdout.reconfigure(encoding='utf-8')
reader = pypdf.PdfReader('manual.pdf')
print(reader.pages[<PAGE_INDEX>].extract_text())
"
```
*(Note: `<PAGE_INDEX>` is 0-indexed, so page 62 of the manual is index 61).*
