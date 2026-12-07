<div align="center">
  <img src="assets/header.svg" alt="GoogleDetox // Outside The Store, Chapter 02" width="100%">
  <h1>GoogleDetox // Less Google, More Control</h1>
  <p>Android privacy without root, without breaking your phone.</p>
  <p>
    <a href="https://github.com/RufusTheDwarf/OutsideTheStore"><img src="https://img.shields.io/badge/OutsideTheStore-Chapter_02-38483F?style=flat-square" alt="Chapter 02"></a>
    <img src="https://img.shields.io/badge/Android-No_root-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android no root">
    <img src="https://img.shields.io/badge/Privacy-Local_first-607D73?style=flat-square" alt="Local first">
    <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-DBB477?style=flat-square" alt="MIT"></a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/ADB-Optional-48595B?style=flat-square" alt="ADB optional">
    <img src="https://img.shields.io/badge/Telemetry-None_in_our_tools-48595B?style=flat-square" alt="No tool telemetry">
    <img src="https://img.shields.io/badge/Play_Protect-Keep_enabled-3E765B?style=flat-square" alt="Keep Play Protect enabled">
    <img src="https://img.shields.io/badge/Level-Beginner-DBB477?style=flat-square" alt="Beginner">
    <img src="https://img.shields.io/badge/Language-EN%20%2F%20FR-48595B?style=flat-square" alt="English French">
  </p>
  <p><a href="https://github.com/RufusTheDwarf/UnknownSources">01 · UnknownSources</a> &nbsp; / &nbsp; <strong>02 · GoogleDetox</strong> &nbsp; / &nbsp; <a href="https://github.com/RufusTheDwarf/FirstAPK">03 · FirstAPK</a></p>
  <p><a href="docs/guide-en.md">English guide</a> · <a href="docs/guide-fr.md">Guide français</a> · <a href="docs/checklist.md">Checklist</a> · <a href="https://github.com/RufusTheDwarf/GoogleDetox/archive/refs/heads/main.zip">Download ZIP</a></p>
</div>

## Why GoogleDetox?

Your Android device should work for you. You do not have to remove Google to make more deliberate choices about your privacy. GoogleDetox helps you understand optional services, reduce unnecessary data collection and prepare your phone for independent software distribution.

This is Chapter 02 of [OutsideTheStore](https://github.com/RufusTheDwarf/OutsideTheStore), a free educational journey beyond official stores. No root, custom ROM or computer is required for the main guide.

## Start here

| Step | Action | Result |
| :-- | :-- | :-- |
| 01 | [Prepare your device](docs/guide-en.md#1-prepare) | Record the original state and check backups |
| 02 | [Review Google account settings](docs/guide-en.md#2-account) | Choose activity and ad settings |
| 03 | [Review device settings](docs/guide-en.md#3-device) | Reduce optional diagnostics and review permissions |
| 04 | [Review unused apps](docs/guide-en.md#4-apps) | Disable optional apps individually where supported |
| 05 | [Validate and document](docs/checklist.md) | Make sure essential functions still work |
| 06 | [Continue to FirstAPK](https://github.com/RufusTheDwarf/FirstAPK) | Explore independent app installation |

## What to change and what to keep

| Setting | Recommendation | Trade-off |
| :-- | :-- | :-- |
| Personalized ads | Optional: turn off | Ads remain; personalization is reduced |
| Web & App Activity | Optional: pause or set auto-delete | Some personalized features may change |
| Usage & diagnostics | Optional: turn off | Less voluntary diagnostic reporting |
| Location, microphone, camera | Review per app | Some functions need these permissions |
| Unused standalone apps | Disable only after review | Widgets, links or integrations may stop |
| Google Play Protect | Keep enabled | Helps detect harmful apps, including sideloaded apps |
| Google Play services, system WebView, security updates | Keep functional | Required by many apps or security mechanisms |
| Backup and device recovery | Keep a working recovery method | Avoid losing data or access |

Changing these settings does not make Android anonymous or eliminate all data collection. There is no universal safe list of packages to remove.

## Included tools

**Offline checklist:** download the repository, extract it and open `offline/index.html` in your browser. No external libraries, account, or network calls are required. Progress is kept in browser storage when available. You can export it as JSON.

**ADB inventory (optional):** a read-only Python tool to record device model, Android version, security patch level and package lists. It does not uninstall, disable or modify packages. It does not upload the report. See [ADB setup](docs/adb.md).

```bash
python scripts/inventory.py --output reports/before.json
```

After reviewing your settings manually:

```bash
python scripts/inventory.py --output reports/after.json
python scripts/compare.py reports/before.json reports/after.json
```

Windows users can use `py -3` instead of `python`. Reports may reveal installed apps and device details; keep them private. Account activity and runtime permissions are not measured by this inventory.

**Portal integration:** [`chapter.json`](chapter.json) exposes the chapter number, guide paths and ZIP URL for the future OutsideTheStore website.

## Project layout

```text
GoogleDetox/
├── assets/           SVG header and footer
├── docs/             EN/FR tutorials, checklist, recovery and references
├── offline/          Standalone browser checklist
├── scripts/          Read-only ADB inventory and comparison
├── tests/            Unit tests using simulated ADB output
├── .github/          CI and issue templates
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
└── LICENSE
```

## Documentation

| Resource | Purpose |
| :-- | :-- |
| [English guide](docs/guide-en.md) / [Français](docs/guide-fr.md) | Complete beginner walkthrough |
| [Checklist](docs/checklist.md) | Before and after validation |
| [Device notes](docs/devices.md) | Pixel, Samsung, Xiaomi and other devices |
| [Recovery](docs/recovery.md) | Re-enable a setting or app safely |
| [ADB](docs/adb.md) | Optional advanced inventory |
| [Official sources](docs/sources.md) | Reference links and limitations |

## Contribute

Report differences in menu paths, translations or device-specific behavior. Include the model, Android version and manufacturer skin, but never share serial numbers, account details or raw private reports. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

Licensed under [MIT](LICENSE). Independent community project; not affiliated with Google or any device manufacturer. The guides are based on public documentation; manufacturer-specific steps and real-device ADB behavior still need community validation.

<div align="center">
  <a href="https://github.com/RufusTheDwarf/FirstAPK"><img src="assets/footer.svg" width="100%" alt="Next chapter: FirstAPK"></a>
  <p><a href="https://github.com/RufusTheDwarf">RufusTheDwarf</a> · <a href="https://github.com/RufusTheDwarf/OutsideTheStore">OutsideTheStore</a></p>
</div>
