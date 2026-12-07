"""Collect a read-only Android package inventory. No network uploads."""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def run(adb, args):
    result = subprocess.run([adb, *args], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=60, check=True)
    return result.stdout.strip()


def choose_device(output, requested=None):
    devices = {}
    for line in output.splitlines():
        fields = line.split()
        if len(fields) >= 2 and fields[1] in {"device", "offline", "unauthorized", "recovery", "sideload", "bootloader", "no"}:
            devices[fields[0]] = fields[1]
    if requested:
        if devices.get(requested) != "device":
            raise ValueError("Requested device is not authorized and online.")
        return requested
    if len(devices) != 1 or next(iter(devices.values()), None) != "device":
        raise ValueError("Connect exactly one authorized device or use --serial.")
    return next(iter(devices))


def parse_packages(output):
    packages = set()
    for line in output.splitlines():
        if not line.strip():
            continue
        if not line.startswith("package:") or not line[8:].strip():
            raise ValueError("Unexpected package manager output.")
        packages.add(line[8:].strip())
    return sorted(packages)


def collect(adb, serial, user, runner=run):
    def shell(*args):
        return runner(adb, ["-s", serial, "shell", *args])
    props = {key: shell("getprop", prop) for key, prop in {
        "manufacturer": "ro.product.manufacturer", "model": "ro.product.model",
        "android": "ro.build.version.release", "security_patch": "ro.build.version.security_patch"}.items()}
    packages = {}
    for name, flags in {"installed": [], "enabled": ["-e"], "disabled": ["-d"],
                        "system": ["-s"], "third_party": ["-3"]}.items():
        packages[name] = parse_packages(shell("pm", "list", "packages", *flags, "--user", str(user)))
    if not packages["installed"] or not props["model"]:
        raise ValueError("Empty inventory; verify device/user access.")
    return {"schema_version": 1, "collected_at": datetime.now(timezone.utc).isoformat(),
            "device": props, "android_user": user, "packages": packages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adb", default="adb")
    parser.add_argument("--serial")
    parser.add_argument("--user", type=int, default=0)
    parser.add_argument("--output", type=Path, default=Path("reports/inventory.json"))
    args = parser.parse_args()
    if args.user < 0:
        parser.error("--user must be non-negative")
    try:
        serial = choose_device(run(args.adb, ["devices"]), args.serial)
        data = collect(args.adb, serial, args.user)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"Inventory failed: {exc}", file=sys.stderr)
        return 1
    print(f"Report saved locally: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
