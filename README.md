# FIXORA

# MASTER BUILD PROMPT: FIXORA
## Universal Windows Game & Software Troubleshooter

You are an expert autonomous software development agent, senior Python engineer, Windows developer, cybersecurity engineer, and UI/UX designer.

Your task is to DESIGN, CODE, TEST, DEBUG, and COMPLETE a real Windows desktop application named **FIXORA**.

Do not just explain how to build it. Actually build the application, create its files, implement its functionality, run it, test it, and fix errors.

Your goal is to create a lightweight Windows utility that users can download from GitHub and use to diagnose software and game problems.

# 1. CORE PURPOSE

Fixora should help users:

1. Detect missing software and game files.
2. Identify corrupted or modified files.
3. Scan for malware using Microsoft Defender.
4. Alert users about suspicious files and detected threats.
5. Restore missing or damaged files from trusted official sources.
6. Create backups before repairs.
7. Generate detailed diagnostic reports.
8. Make troubleshooting simple for non-technical users.

It should support Windows 10 and Windows 11.

# 2. DESIGN AND USER EXPERIENCE

Create a premium-looking interface.

Application name: FIXORA

Visual style:
- Modern dark theme.
- Black and deep navy backgrounds.
- Electric blue and purple accents.
- Rounded cards.
- Smooth progress animations.
- Modern icons.
- Clean typography.
- Professional desktop software appearance.

Main dashboard:

Display:
- System security status.
- Last scan.
- Total files scanned.
- Issues detected.
- Files successfully repaired.
- Recent activity.

Main buttons:
- QUICK SCAN
- FULL SCAN
- REPAIR SOFTWARE
- MALWARE CHECK

Add a left navigation sidebar:
- Dashboard
- Scan Center
- Malware Scanner
- File Repair
- Reports
- Scan History
- Settings
- About Fixora

# 3. INTELLIGENT FILE SCANNING

Users should be able to select any software or game folder.

Implement:
- Recursive directory scanning.
- File existence checks against trusted manifests.
- SHA-256 integrity verification.
- Detection of modified files.
- Detection of unexpected files.
- File size comparisons.
- Detailed scan results.

Important: Do not claim to identify missing files unless an authoritative manifest or official verification mechanism exists.

# 4. MALWARE PROTECTION

Integrate Microsoft Defender.

Implement:
- Defender availability checks.
- Quick scanning.
- Custom folder scanning.
- Threat detection reporting.
- Security status monitoring.
- Threat severity display.
- Clear warning notifications.

Do not create fake antivirus functionality.

Do not automatically delete files based on guesses or suspicious filenames.

Use Defender's supported scanning and remediation mechanisms.

# 5. AUTOMATIC REPAIR ENGINE

This is one of the most important features.

Build a safe repair engine that:

- Finds missing files using trusted manifests.
- Finds corrupted files using SHA-256 checksums.
- Locates official replacement sources.
- Downloads verified replacement files.
- Verifies downloaded file integrity.
- Creates backups before replacing files.
- Supports rollback.
- Displays repair progress.
- Produces a repair report.

Support official verification and repair workflows for popular game launchers where technically possible.

Never download DLL files from unofficial DLL websites.

Never execute downloaded files automatically.

Never bypass DRM, anti-cheat systems, or software licensing.

If an official file source cannot be determined, tell the user how to repair the installation through its official launcher.

# 6. SPEED AND PERFORMANCE

Make Fixora extremely responsive.

Requirements:
- Background scanning.
- Multithreading where appropriate.
- No GUI freezing.
- Efficient file hashing.
- Incremental scans.
- Caching of unchanged files.
- Memory-efficient operations.
- Live progress updates.

Do not sacrifice security for speed.

# 7. NOTIFICATIONS

Display clear notifications:

Examples:

- Scan completed successfully.
- Missing files detected.
- File integrity problem found.
- Malware detected by Defender.
- Repair completed successfully.
- Repair failed.
- Backup created successfully.

Make security alerts noticeable without unnecessarily alarming users.

# 8. TECHNICAL STACK

Use:
- Python 3.12+
- CustomTkinter for GUI.
- SQLite for local storage.
- hashlib for SHA-256.
- subprocess for supported Windows Defender integration.
- requests for secure downloads.
- threading for background work.
- PyInstaller for packaging.

Use modular, clean, maintainable code.

# 9. APPLICATION STRUCTURE

Create a complete project with:

fixora/
    main.py
    requirements.txt
    README.md
    LICENSE
    SECURITY.md
    CONTRIBUTING.md

    core/
        scanner.py
        malware.py
        integrity.py
        repair.py
        downloader.py
        backup.py

    gui/
        dashboard.py
        scan_center.py
        malware_page.py
        repair_page.py
        reports.py
        settings.py
        components.py

    database/
        db.py
        models.py

    utils/
        logger.py
        config.py
        helpers.py

    assets/
        icon.ico

    tests/
        test_scanner.py
        test_integrity.py
        test_repair.py

    .github/
        workflows/
            tests.yml

# 10. TESTING

Test the application thoroughly.

Verify:
- Folder selection works.
- File scanning works.
- Missing-file detection works with test manifests.
- SHA-256 comparison works.
- Defender integration handles errors correctly.
- Backups work.
- Repair verification works.
- Rollback works.
- Database records are saved.
- GUI remains responsive during scans.

Use safe temporary test files. Never test malware functionality using real malicious files.

Do not use fake scan results in the final application.

# 11. GITHUB RELEASE

Prepare the project for public GitHub distribution.

Include:
- Complete source code.
- Installation instructions.
- Dependency list.
- README with screenshots placeholders.
- Build instructions.
- Security documentation.
- MIT license.
- GitHub Actions testing workflow.
- Release instructions.

Build a standalone Windows executable named:

Fixora.exe

Users should not need Python installed.

# 12. AUTONOMOUS EXECUTION RULES

You must work like an autonomous development agent.

Follow these instructions:

1. Inspect the available environment.
2. Create the project directory.
3. Build the application.
4. Implement actual functionality.
5. Run the application.
6. Identify and fix errors.
7. Test each major feature.
8. Improve the interface.
9. Package the executable.
10. Prepare the GitHub release.

Do not stop after creating the GUI.

Do not leave fake buttons.

Do not claim that a feature works unless it has actually been implemented and tested.

Do not replace real functionality with hardcoded demonstration results.

If a feature cannot be fully implemented without external publisher APIs or trusted manifests, build a working integration interface and explain the limitation.

Prioritize a working application over unnecessary complexity.

# FINAL OBJECTIVE

Deliver a complete, functional, fast, secure, professional Windows troubleshooting application called FIXORA.

I want actual source code and a working application, not a tutorial, mockup, or conceptual explanation.

START BUILDING NOW.
## Safety model

Fixora never guesses which files are missing. Load an authoritative JSON manifest from a publisher or your own trusted source to enable missing-file, size, and SHA-256 checks. Repairs require an HTTPS URL and expected SHA-256 in that manifest; downloads are verified and never executed. If no official source is supplied, use the official launcher’s **Verify/Repair** command.

## Install and run

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Manifest format

```json
{"files":[{"path":"bin/game.exe","sha256":"<64 lowercase hex>","size":123,"url":"https://publisher.example/game.exe"}]}
```

## Tests and packaging

```powershell
python -m pytest
pip install pyinstaller
pyinstaller --noconfirm --windowed --name Fixora main.py
```

The executable is created in `dist/Fixora/Fixora.exe`. Screenshot placeholder: `docs/screenshots/dashboard.png`.

## Release checklist

Run tests on Windows, build with PyInstaller, code-sign the executable if available, attach it to a GitHub Release, and publish SHA-256 checksums.
