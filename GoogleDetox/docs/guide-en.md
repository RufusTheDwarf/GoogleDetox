# GoogleDetox // English guide

[Home](../README.md) · [Français](guide-fr.md)

The goal is informed choices, not removing everything with a Google label. Menu names vary by Android version, device and account. Use Settings search if a path differs.

## 1. Prepare

1. Record the device model, Android version and security patch in About phone.
2. Verify system updates, backups, account access and recovery codes. Check that contacts, photos and important app data can be recovered.
3. Record the original settings. Change one setting at a time. Do not delete data as part of this basic walkthrough.

## 2. Account

**Ads:** open [My Ad Center](https://myadcenter.google.com/) while signed into the relevant account. Turn personalized ads off if desired. Ads still exist; the setting may affect other signed-in devices.

**Activity:** open [Activity controls](https://myaccount.google.com/activitycontrols). Review Web & App Activity and choose to pause future saving or set automatic deletion. Recommendations may change. Pausing does not erase previous activity or prevent all operational data collection.

**YouTube and Timeline:** review YouTube History in Activity controls. For Timeline, review the options in Google Maps under your profile and Your Timeline. Availability varies with account and on-device migration. Do not delete history you want to retain.

**Connected apps:** review [third-party connections](https://myaccount.google.com/connections). Revoke only unnecessary access. Ensure you have another sign-in method before disconnecting an app that uses Google sign-in.

**Optional data cleanup:** use [Google Takeout](https://takeout.google.com/) to export available data first. Deleting activity may be irreversible; it is not required for this chapter.

## 3. Device

**Diagnostics:** search Settings for Usage & diagnostics; it may appear under Google and All services. Turn optional sharing off if desired. Essential services remain available according to Google's help page. This is not a universal switch for all device or manufacturer telemetry.

**Permissions:** open Settings > Apps > the app > Permissions. Review camera, microphone, location and contacts. Prefer limited access when appropriate. Test the app afterward. Search for Permission manager or Privacy dashboard to review permissions across apps.

**Location:** review per-app location access and precision rather than globally disabling emergency or recovery features.

**Security:** keep Play Protect, Android and Google Play system updates, screen lock and a working backup method. Do not disable Google Play services, the active WebView provider, package installer or permission controller.

## 4. Apps

Review installed apps in Settings > Apps. If Disable is available, consider only standalone optional apps you do not rely on, such as YouTube or Google TV. Do not force-disable packages with ADB. Disabling may remove updates or affect app data depending on the device.

After each change, check calls, messages, notifications, sign-in, maps, banking authentication and anything you rely on. If functionality breaks, revert the most recent change using [recovery](recovery.md).

## 5. Continue

Complete the [checklist](checklist.md) or open `offline/index.html` from the extracted archive. Optional [ADB inventory](adb.md) records package state without modifying it.

Continue with [FirstAPK](https://github.com/RufusTheDwarf/FirstAPK). Play Protect does not need to be disabled to proceed.

[Official references](sources.md) · [Device notes](devices.md)
