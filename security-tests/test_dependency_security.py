"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def declared(path, package):
    manifest = json.loads((ROOT / path).read_text(encoding="utf-8"))
    return [manifest[group][package] for group in
            ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
            if package in manifest.get(group, {})]


class DependencySecurity(unittest.TestCase):
    def test_moment(self):
        values = declared("package.json", "moment")
        self.assertTrue(values, "Missing moment")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.30.1"))

    def test_debug(self):
        values = declared("src/package.json", "debug")
        self.assertTrue(values, "Missing debug")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.4.3"))


if __name__ == "__main__":
    unittest.main()
