"""Cross-check helper: rebuild the entry from main.py and verify the gate."""

import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "entry_main", pathlib.Path(__file__).with_name("main.py")
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

line = module.LINE
assert isinstance(line, str)
assert 1 <= len(line) <= 200, len(line)
assert "\n" not in line and line.strip() == line
print("GATE OK", len(line), "characters")
print(line)
