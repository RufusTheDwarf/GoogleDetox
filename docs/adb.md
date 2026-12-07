# Optional ADB inventory

Requirements: Python 3.10+, official [Android SDK Platform Tools](https://developer.android.com/tools/releases/platform-tools), and a personally owned or authorized Android device. Put the extracted Platform Tools directory on PATH, or pass `--adb` with its executable path. No root is required.

1. Enable Developer options using the manufacturer's documented procedure, then enable USB debugging. Connect to a trusted computer with a data cable and approve the on-device prompt only if you trust the host.
2. Run `adb devices` and confirm exactly one authorized device. If several are connected, pass `--serial SERIAL` (from `adb devices`). The tool does not store the serial.
3. From the repository root run:

```bash
python scripts/inventory.py --output reports/before.json
```

After making changes in Android Settings, repeat with `reports/after.json` and compare:

```bash
python scripts/compare.py reports/before.json reports/after.json
```

The inventory calls `getprop` and `pm list packages` for installed, enabled, disabled, system and third-party packages for the specified Android user (default 0). For another user, use `--user ID` only if authorized. It does not read app contents or inspect Google account settings. If commands fail, the script stops instead of silently generating an incomplete report.

Windows: use `py -3` if needed. ADB can be supplied using `--adb "C:\platform-tools\adb.exe"`. Reports are ignored by Git under `reports/`. Do not publish them; they reveal your apps and device metadata. Comparison is meaningful only for the same physical device and user; the tool checks matching model and user but cannot prove physical identity.

Disconnect and disable USB debugging when finished. If the device shows unauthorized, unlock it and review the prompt; do not bypass authorization. If no device appears, check your cable, drivers, USB mode and Platform Tools.
