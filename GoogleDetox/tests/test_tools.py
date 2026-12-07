import unittest
from scripts.inventory import choose_device, parse_packages, collect
from scripts.compare import compare


class InventoryTests(unittest.TestCase):
    def test_authorized(self):
        self.assertEqual(choose_device("List of devices attached\nABC\tdevice"), "ABC")

    def test_unauthorized(self):
        with self.assertRaises(ValueError):
            choose_device("ABC\tunauthorized")

    def test_multiple(self):
        with self.assertRaises(ValueError):
            choose_device("ABC\tdevice\nXYZ\tdevice")
        self.assertEqual(choose_device("ABC\tdevice\nXYZ\tdevice", "XYZ"), "XYZ")

    def test_packages(self):
        self.assertEqual(parse_packages("package:b\npackage:a\npackage:b"), ["a", "b"])
        with self.assertRaises(ValueError):
            parse_packages("Error: permission denied")

    def test_collect_read_only(self):
        calls = []
        def fake(adb, args):
            calls.append(args)
            return "value" if args[3] == "getprop" else "package:example.app"
        report = collect("adb", "secret", 0, fake)
        self.assertEqual(report["packages"]["installed"], ["example.app"])
        self.assertNotIn("secret", str(report))
        self.assertEqual(len(calls), 9)
        self.assertTrue(all(c[3] in {"getprop", "pm"} for c in calls))
        self.assertTrue(all(c[4:6] == ["list", "packages"] for c in calls if c[3] == "pm"))

    def test_compare(self):
        def report(packages):
            return {"schema_version": 1, "device": {"manufacturer": "Example", "model": "A"},
                    "android_user": 0, "packages": {k: packages for k in ("installed", "enabled", "disabled", "system", "third_party")}}
        result = compare(report(["a"]), report(["b"]))
        self.assertEqual(result["installed"], {"added": ["b"], "removed": ["a"]})
        bad = report(["a"])
        bad["android_user"] = 1
        with self.assertRaises(ValueError):
            compare(report(["a"]), bad)


if __name__ == "__main__":
    unittest.main()
