---
name: tone3000-download
description: >-
  Downloads NAM A2 files (.nam) from TONE3000.com based on a search query or a specific Tone ID.
---

# TONE3000 Download Skill

## Overview
This skill allows the agent to download NAM A2 amplifier and rig models (.nam files) from TONE3000.com directly to a local directory (by default `./downloads` or a user-specified path).

## Dependencies
- Virtual environment `.venv` with `requests` library installed.
- Python (`py` / `python`).
- Valid API Secret Key in `c:\Users\dariu\agy\agy-sonulab\.env`.

## Usage
To download tones, run the Python script using the virtual environment:

### Download by Search Query (downloads the top match):
```powershell
.\.venv\Scripts\python.exe c:\Users\dariu\agy\agy-sonulab\download_nam.py --search "<QUERY>" --out-dir "<OUTPUT_DIRECTORY>"
```

### Download by specific Tone ID:
```powershell
.\.venv\Scripts\python.exe c:\Users\dariu\agy\agy-sonulab\download_nam.py --tone-id <TONE_ID> --out-dir "<OUTPUT_DIRECTORY>"
```

### Download multiple tones using a text file list:
```powershell
.\.venv\Scripts\python.exe c:\Users\dariu\agy\agy-sonulab\download_nam.py --file "<PATH_TO_TEXT_FILE>" --out-dir "<OUTPUT_DIRECTORY>"
```

### Filters
You can apply filters when searching to download the correct tone:
- `--gears`: Filter by gear type (`amp`, `amp-cab`, `pedal`, etc.).
- `--sizes`: Filter by model size (`standard`, `lite`, `feather`, `nano`, `custom`).
- `--sort`: Sort by `best-match`, `newest`, `oldest`, `trending`, or `downloads-all-time`.
- `--calibrated`: Only download calibrated models.

## ⚠️ Important: API Pagination & Complete Pack Downloads
- TONE3000 API paginates `/models` endpoints in sets of 10 items per page.
- The `download_nam.py` script automatically iterates through **all pages** (`page=1, 2, ...`) for any Tone ID to ensure that **the complete set of files/models** is downloaded (e.g. including Clean, Edge-of-Breakup, Crunch, and Lead captures across all gain levels).
- **Rule:** Always download the entire pack (all pages/models) for a given Tone ID rather than partial results.

## Workflow
When the user asks to download a tone:
1. Extract the search query, Tone ID, or file list from the user request.
2. Determine the desired output directory (if specified).
3. Run the python command with matching parameters (`download_nam.py` will iterate all pages automatically).
4. Verify the download succeeded (check if `.nam` files across all pages were saved in the output directory) and report the complete count of downloaded files to the user.

