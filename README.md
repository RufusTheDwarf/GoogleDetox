<!-- GoogleDetox | OutsideTheStore | Chapter 02 | RufusTheDwarf -->
<p align="center">
  <img src="assets/header.svg" width="100%" alt="GoogleDetox // Less Google, More Control. OutsideTheStore chapter 02" />
</p>

<p align="center">
  <a href="https://github.com/RufusTheDwarf/OutsideTheStore"><img src="https://img.shields.io/badge/OutsideTheStore-02-354b43?style=flat" alt="Chapter 02" /></a>
  <img src="https://img.shields.io/badge/Android-supported-38765a?style=flat&amp;logo=android&amp;logoColor=white" alt="Android" />
  <img src="https://img.shields.io/badge/Root-not_required-354b43?style=flat" alt="No root" />
  <img src="https://img.shields.io/badge/Privacy-local_first-354b43?style=flat" alt="Local first" />
  <img src="https://img.shields.io/badge/Level-beginner-d4b47c?style=flat&amp;labelColor=354b43" alt="Beginner" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-38765a?style=flat" alt="MIT" /></a>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-354b43?style=flat&amp;logo=python&amp;logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/ADB-optional-354b43?style=flat" alt="Optional ADB" />
  <img src="https://img.shields.io/badge/Offline-checklist-38765a?style=flat" alt="Offline checklist" />
  <img src="https://img.shields.io/badge/Play_Protect-enabled-38765a?style=flat" alt="Keep Play Protect enabled" />
  <img src="https://img.shields.io/badge/Guides-EN%20%2F%20FR-354b43?style=flat" alt="English and French" />
  <a href="https://github.com/RufusTheDwarf/GoogleDetox/actions/workflows/tests.yml"><img src="https://github.com/RufusTheDwarf/GoogleDetox/actions/workflows/tests.yml/badge.svg" alt="Python tests workflow" /></a>
</p>
<p align="center">
  <a href="https://github.com/RufusTheDwarf/UnknownSources">01 · UnknownSources</a> &nbsp; / &nbsp; <strong>02 · GoogleDetox</strong> &nbsp; / &nbsp; <a href="https://github.com/RufusTheDwarf/FirstAPK">03 · FirstAPK</a>
</p>
<p align="center">
  <strong><a href="https://github.com/RufusTheDwarf/GoogleDetox/archive/refs/heads/main.zip">Download the complete toolkit (ZIP)</a></strong><br />
  <a href="docs/guide-en.md">English guide</a> &nbsp;·&nbsp; <a href="docs/guide-fr.md">Guide français</a> &nbsp;·&nbsp; <a href="docs/checklist.md">Checklist</a> &nbsp;·&nbsp; <a href="https://github.com/RufusTheDwarf/OutsideTheStore">Series hub</a>
</p>

<p align="center"><i>Keep the features you need. Question the ones you do not.</i></p>

<h2 align="center">Introduction // Your phone, your decisions</h2>

Most Android phones arrive with an ecosystem of services already configured. Some provide important security, connectivity and recovery functions. Others are optional conveniences, personalization settings or diagnostic reporting. Knowing which is which is the first step toward digital independence.

**GoogleDetox is not about breaking Android or removing Google at any cost.** It is a practical guide to understanding your settings, limiting unnecessary data sharing and making informed decisions before exploring apps outside official stores.

This is chapter 02 of [OutsideTheStore](https://github.com/RufusTheDwarf/OutsideTheStore). You can complete the main tutorial using only your phone. No root access, custom ROM, paid software or developer experience is required.

<p align="center">
  <a href="#roadmap">The journey</a> · <a href="#start">Preparation</a> · <a href="#account">Google account</a> · <a href="#device">Android settings</a> · <a href="#apps">Apps</a> · <a href="#tools">Tools</a> · <a href="#troubleshooting">Troubleshooting</a>
</p>

<a id="roadmap"></a>
<h2 align="center">Overview // From default settings to informed choices</h2>

```mermaid
flowchart TD
    A["01 / UnknownSources"] --> B["02 / GoogleDetox"]
    B --> C["Record settings and check backups"]
    C --> D["Review Google account controls"]
    D --> E["Review diagnostics and app permissions"]
    E --> F["Review optional preinstalled apps"]
    F --> G{"Essential functions still work?"}
    G -->|No| H["Restore the latest change"]
    H --> G
    G -->|Yes| I["03 / FirstAPK"]
    C -. Optional .-> J["Read-only ADB inventory"]
    J -. Compare before and after .-> G
```

| Mission | What you will learn | Required equipment |
| :--- | :--- | :--- |
| 01 | Prepare your phone and preserve access to your data | Android phone |
| 02 | Control optional account activity and ad personalization | Android phone |
| 03 | Review diagnostics, location and app permissions | Android phone |
| 04 | Identify optional preinstalled applications | Android phone |
| 05 | Test your changes and restore settings if necessary | Android phone |
| Optional | Compare installed and disabled packages using ADB | Computer and USB data cable |

> [!IMPORTANT]
> Google Play Protect, security updates, essential system packages and recovery features are not targets of this tutorial. Sideloading does not require turning off Play Protect in normal circumstances. If an APK is blocked, investigate the reason instead of assuming the warning is meaningless.

<a id="start"></a>
<h2 align="center">Step 01 // Prepare your device</h2>

Before changing anything, open **Settings → About phone** and note your model, Android version and security patch level. Menu names vary by manufacturer and OS version. Use the search field in Settings when a path is different.

1. Check that Android and Google Play system updates are available and install applicable security updates.
2. Confirm you can access your Google account and recovery methods. Verify backups of your important data.
3. Note the original settings so that you can restore them later.
4. Change one setting at a time. Do not delete account activity, application data or backups simply to complete this tutorial.

| Manufacturer | Starting point |
| :--- | :--- |
| Google Pixel / Android stock | Search Settings for `Google`, `Privacy` or `Permission manager`. |
| Samsung Galaxy | Search Settings for `Google` or `Security and privacy`. |
| Xiaomi / Redmi / POCO | Search Settings for `Google`, `Privacy` and application management. |
| Other devices | Use Settings search or the manufacturer's support documentation. |

See [device-specific notes](docs/devices.md) for additional guidance.

<a id="account"></a>
<h2 align="center">Step 02 // Control your Google account</h2>

These controls are optional. They may apply to your account across multiple signed-in devices, not just the phone you are holding.

### 2.1 · Personalized advertising

Open [My Ad Center](https://myadcenter.google.com/) in your browser, sign in to the correct account and review the personalized ads setting. Turn personalization off if you do not want it.

**What changes:** Google ads are less personalized according to this setting. Ads do not disappear, and this is not a global tracking blocker.

### 2.2 · Web & App Activity

Open [Activity controls](https://myaccount.google.com/activitycontrols) and review **Web & App Activity**. Choose whether to pause future saving or configure automatic deletion according to your needs.

**What changes:** some personalized experiences may change. Pausing activity does not automatically erase previously saved information or stop all operational data processing.

### 2.3 · YouTube History and Timeline

Review YouTube History in Activity controls. For Timeline, use your profile menu in Google Maps and open **Your Timeline**, if available. Review the storage and retention options before making changes. Account and device configurations may differ.

**What changes:** history-based suggestions and access to previously recorded places may be affected. Keep any history you want to retain.

### 2.4 · Connected applications

Open [Third-party connections](https://myaccount.google.com/connections) and review which services are connected to your Google account. Remove access only when you are confident that you no longer need the integration. Check that an alternative login method works first.

<details>
<summary>Optional // Export a copy of your data</summary>

Use [Google Takeout](https://takeout.google.com/) to request an export of available account data. Check the downloaded archive before considering any deletion. An export is not necessarily a complete restorable backup of your device.

</details>

<a id="device"></a>
<h2 align="center">Step 03 // Understand your Android settings</h2>

### 3.1 · Usage and diagnostics

Search your phone's Settings for **Usage & diagnostics**. The option may be located in Google settings under All services. Review optional diagnostic sharing and turn it off if desired.

**What changes:** less optional diagnostic information is shared through this setting. It does not disable all Android or manufacturer telemetry.

### 3.2 · Application permissions

Open **Settings → Apps → select an app → Permissions**. Review the permissions individually. Search for **Permission manager** or **Privacy dashboard** to inspect access across apps where supported.

| Permission | Why review it? | Example of a legitimate use |
| :--- | :--- | :--- |
| Location | May reveal where you are | Maps and weather |
| Camera | Can capture images or video | QR scanner |
| Microphone | Can capture audio | Voice messages |
| Contacts | May expose your address book | Contact synchronization |

A permission alone is not proof of malware. Grant only the access a feature needs, and test the application after making a change. Prefer limited location access when it suits your use case rather than disabling emergency and recovery features indiscriminately.

<a id="apps"></a>
<h2 align="center">Step 04 // Keep only what you actually need</h2>

Open **Settings → Apps** and inspect the applications already installed on your device. If a standalone application such as YouTube or Google TV is unused, you may choose to disable it when Android offers that option. Do not assume every app with a Google name is unnecessary.

| Component | Recommended approach | Reason |
| :--- | :--- | :--- |
| Unused standalone apps | Review individually | Features and integrations vary |
| Google Play services | Keep functional | Many apps rely on its APIs and services |
| Active Android System WebView provider | Keep functional | Apps may rely on embedded web content |
| Package installer and permission controller | Keep functional | Core application management and security |
| Google Play Protect | Keep enabled | Helps identify harmful applications, including sideloaded apps |
| Security updates and screen lock | Keep enabled | Protect the device and its data |
| Backup and recovery | Keep a working method | Prevent data loss and loss of access |

> [!NOTE]
> Disabling an app may affect widgets, links, notifications or stored data. Do not use a universal debloat list or force-disable system packages. This chapter deliberately uses normal Android settings instead of automated package removal.

<h2 align="center">Step 05 // Verify, document and recover</h2>

- [ ] I can still receive calls and messages.
- [ ] My notifications and essential applications work.
- [ ] I can still sign in and use my authentication methods.
- [ ] My location-dependent features work when needed.
- [ ] Play Protect and security updates remain functional.
- [ ] I know how to reverse my changes.

If something no longer works, restore the last change and repeat your tests. Use the [recovery guide](docs/recovery.md) rather than changing unrelated settings.

<a id="tools"></a>
<h2 align="center">Toolkit // Work offline and inspect your device</h2>

GoogleDetox includes a standalone checklist and optional Python utilities. The main tutorial does not require them.

| Resource | Purpose | Requirements |
| :--- | :--- | :--- |
| [Offline checklist](offline/index.html) | Track the tutorial and export your progress as JSON | Browser, extracted ZIP |
| [inventory.py](scripts/inventory.py) | Record Android device and package information | Python 3.10+, ADB |
| [compare.py](scripts/compare.py) | Compare two inventory reports | Python 3.10+ |
| [chapter.json](chapter.json) | Metadata for the OutsideTheStore portal | JSON reader |

### Offline checklist

1. [Download the repository ZIP](https://github.com/RufusTheDwarf/GoogleDetox/archive/refs/heads/main.zip).
2. Extract the archive and open `offline/index.html` locally in a browser.
3. Follow the checklist and export your progress if desired.

The page needs no account, external JavaScript library or network connection. Progress is stored in the browser where available; export it if you want to keep a portable copy.

<details>
<summary>Advanced // Optional ADB inventory and comparison</summary>

Install [Android SDK Platform Tools](https://developer.android.com/tools/releases/platform-tools) and Python 3.10 or later. Enable USB debugging only on a device you own or are authorized to administer. Approve the connection on the phone only if you trust the computer.

```bash
adb devices
python scripts/inventory.py --output reports/before.json
```

Make your changes manually in Android Settings, then create the second report:

```bash
python scripts/inventory.py --output reports/after.json
python scripts/compare.py reports/before.json reports/after.json
```

On Windows, `py -3` can be used instead of `python`. When multiple devices are connected, use the documented `--serial` option to select the correct device. See the [ADB guide](docs/adb.md) for setup and troubleshooting.

The inventory uses read-only ADB queries. It does not modify apps, inspect Google account activity or measure actual network tracking. Keep generated reports private: they may reveal device details and installed applications. Disable USB debugging when finished.

</details>

<h2 align="center">Architecture // Local by design</h2>

```mermaid
flowchart LR
    A["Android device"] -->|Read-only ADB queries| B["inventory.py"]
    B --> C["before.json"]
    B --> D["after.json"]
    C --> E["compare.py"]
    D --> E
    E --> F["Local comparison"]
    G["Offline checklist"] --> H["Browser storage / JSON export"]
    I["chapter.json"] --> J["OutsideTheStore portal metadata"]
```

<h2 align="center">Repository // Explore every file</h2>

```text
GoogleDetox/
├── .github/
│   ├── ISSUE_TEMPLATE/device.yml
│   └── workflows/tests.yml
├── assets/
│   ├── header.svg
│   └── footer.svg
├── docs/
│   ├── adb.md
│   ├── checklist.md
│   ├── devices.md
│   ├── guide-en.md
│   ├── guide-fr.md
│   ├── recovery.md
│   └── sources.md
├── offline/index.html
├── scripts/
│   ├── compare.py
│   └── inventory.py
├── tests/test_tools.py
├── .gitignore
├── chapter.json
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

| Documentation | Contents |
| :--- | :--- |
| [English guide](docs/guide-en.md) | Full English walkthrough |
| [Guide français](docs/guide-fr.md) | Tutoriel complet en français |
| [Device notes](docs/devices.md) | Manufacturer-specific differences |
| [Checklist](docs/checklist.md) | Preparation and validation |
| [Recovery](docs/recovery.md) | Revert settings and recover functionality |
| [ADB guide](docs/adb.md) | Optional inventory setup |
| [Official sources](docs/sources.md) | Primary references and limitations |

<a id="troubleshooting"></a>
<h2 align="center">Troubleshooting // When something does not work</h2>

| Problem | What to do |
| :--- | :--- |
| A setting does not exist | Search Settings and check device documentation. Do not force the change. |
| The Disable button is unavailable | Leave that package alone in this beginner chapter. |
| Notifications or login stop working | Restore the most recent setting or app change and test again. |
| ADB reports `unauthorized` | Unlock the phone and inspect the USB debugging authorization prompt. |
| ADB detects multiple devices | Choose the intended device using `--serial` as documented. |
| The offline checklist loses progress | Use its JSON export; browser storage is not always available for local files. |
| An external APK is blocked | Investigate the specific warning, file provenance and compatibility. Do not disable protections to force installation. |

<h2 align="center">Development // Test the toolkit</h2>

```bash
git clone https://github.com/RufusTheDwarf/GoogleDetox.git
cd GoogleDetox
python -m unittest discover -s tests -v
```

The automated tests use simulated ADB output. The [GitHub Actions workflow](.github/workflows/tests.yml) defines the Python version matrix. Passing unit tests does not establish compatibility with every Android device or manufacturer skin. Contributions with real-device results are welcome.

<h2 align="center">References // Learn from primary sources</h2>

| Source | Topic |
| :--- | :--- |
| [Google My Ad Center](https://myadcenter.google.com/) | Ad preferences |
| [Google Activity controls](https://myaccount.google.com/activitycontrols) | Account activity and history |
| [Google Account connections](https://myaccount.google.com/connections) | Third-party access |
| [Google Takeout](https://takeout.google.com/) | Data exports |
| [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools) | Official ADB downloads |
| [Android Debug Bridge documentation](https://developer.android.com/tools/adb) | ADB usage and authorization |
| [Google Play Protect help](https://support.google.com/googleplay/answer/2812853) | Harmful app detection |
| [More references](docs/sources.md) | Additional documentation |

<h2 align="center">Community // Build knowledge together</h2>

Help make Android freedom accessible. Report menu differences, suggest translations, document tested devices or improve the tools. Include your Android version and manufacturer skin when relevant, but never publish account identifiers, serial numbers or private inventories.

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before submitting reports. GoogleDetox is an independent educational project, not affiliated with Google or Android manufacturers. It does not promise anonymity or complete removal of telemetry. Distributed under the [MIT license](LICENSE).

<h2 align="center">Next chapter // Go beyond the store</h2>

Now that you understand your device settings, the next chapter introduces independent Android app distribution, APK packages and informed installation choices.

<p align="center">
  <a href="https://github.com/RufusTheDwarf/FirstAPK"><img src="assets/footer.svg" width="100%" alt="Next chapter: FirstAPK. Install with understanding." /></a>
</p>
<p align="center">
  <strong>Thank you for exploring the other side of Android.</strong><br />
  If this project helped you, consider leaving a star and sharing it with someone who wants to understand their device better.
</p>
<p align="center">
  <a href="https://github.com/RufusTheDwarf">RufusTheDwarf</a> &nbsp;·&nbsp; <a href="https://github.com/RufusTheDwarf/OutsideTheStore">OutsideTheStore</a> &nbsp;·&nbsp; <a href="https://github.com/RufusTheDwarf/GoogleDetox/issues">Issues</a>
</p>
