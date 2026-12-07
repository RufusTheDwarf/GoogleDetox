"""Compare two local GoogleDetox inventory files."""
import argparse
import json
import sys
from pathlib import Path


def compare(before, after):
    if before["schema_version"] != 1 or after["schema_version"] != 1:
        raise ValueError("Unsupported inventory schema")
    for key in ("manufacturer", "model"):
        if before["device"][key] != after["device"][key]:
            raise ValueError("Device models differ")
    if before["android_user"] != after["android_user"]:
        raise ValueError("Android users differ")
    result = {}
    for key in ("installed", "enabled", "disabled", "system", "third_party"):
        a, b = before["packages"][key], after["packages"][key]
        if any(not isinstance(x, list) or any(not isinstance(v, str) for v in x) for x in (a, b)):
            raise ValueError("Invalid package list")
        result[key] = {"added": sorted(set(b) - set(a)), "removed": sorted(set(a) - set(b))}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        result = compare(json.loads(args.before.read_text(encoding="utf-8")),
                         json.loads(args.after.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Comparison failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
