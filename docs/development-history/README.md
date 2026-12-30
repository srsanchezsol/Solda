# From the first launcher to the Kingdom

[Android fingerprints](android.csv) · [Public source history](https://github.com/srsanchezsol/Solda/commits/main/)

## What the records establish

| Date | Evidence | What changed |
| --- | --- | --- |
| March 9, 2026 | [First public source snapshot](https://github.com/srsanchezsol/Solda/commit/ebd7bb21957d0a87e562c5c4e0978c9378f320bb) | Starting point for the public Unity project. |
| May 12 | [Colosseum Final Build](https://github.com/srsanchezsol/Solda/commit/3b47b1ea130a6d1222d052743dd6356b556c3326) | The public baseline uses Unity 6000.3.9f1. Intro leads into the gameplay scene. |
| December 14–15 | Local Git records | The Android wallet adapter targets Devnet. The prologue gains a skip option. Sword impacts and blocked attacks get distinct feedback. |
| December 24 | Local Git checkpoint | The team preserved the project before the plaza redesign. Five beta packages share this archive date. |
| December 25–26 | Android QA manifests | First Light, Heartwater and Coast use a separate QA application ID. Coast advances from version code 5 to 7. |
| December 27 | Gameplay captures and test logs | Opening V3, the coastal route, three starfish encounters, water flow and Veyr appear in the development build. |
| December 28 | Android 15 ARM64 emulator | Coast 1.0.49 (code 8) passed signature and package checks. A clean install reached the title, Guest shipwreck, waking dialogue and touch movement in the grotto. |
| December 28 | Android 15 ARM64 emulator | Coast 1.0.50 (code 9) installed cleanly. The exported and installed APKs had identical SHA-256 hashes. |
| December 29 | After Six QA manifest | The export reused version 1.0.48.1 (code 7). Its SHA-256 distinguishes it from earlier builds with the same version. It passed a clean install and cold start on an Android 15 ARM64 emulator. |
| December 30 | Kingdom 1.0.51 (code 10) | We checked the APK signature, alignment and archive integrity. The exported package and the APK installed on a clean Android 15 ARM64 emulator had the same SHA-256. |
| December 30 | Rift 1.0.53 (code 12) | The private Android build passed the signature and archive checks. The clean install on an Android 15 ARM64 emulator matched the exported SHA-256. [Rift playtest](../gameplay/README.md#the-rift-at-seeker-harbor) |
| December 30 | City 1.0.54 (code 13) | Clean install on an Android 15 ARM64 emulator. The installed package matched the export. [Guest migration and quest checks](../gameplay/README.md#returning-to-blue-bird-plaza) |

Dates use Mexico City time for Git milestones. Archive dates describe when files were collected. A blank date means the original archive date is unknown. The rows above do not assign an APK to a commit by date.

## Why keep fingerprints?

The two launchers report the same Android version and code. Their SHA-256 digests differ. The same happens with two recovered betas and with Coast 48.1 and Opening V3. Each row represents one distinct file. Labels describe the archive, while version and code come from each Android manifest.

The inventory includes 11 historical packages and 12 QA packages. A separate crash diagnostic stays private. No binary in this list has been cleared for distribution through this page.

## How to check a copy

Run `shasum -a 256 path/to/game.apk` and compare all 64 characters with the [catalog](android.csv). For a future release, record the clean source revision, Android version, signing certificate fingerprint, device test result and APK digest together at build time.

From the repository root, run `python3 tools/check_builds.py` to validate the catalog. Supply one or more local APK paths to identify them offline. The tool returns a nonzero exit code if any file is unknown.
