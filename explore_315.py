"""Explore Python 3.15 features: frozendict and lazy imports.

Run with:  uv run python explore_315.py
"""

import sys

# Lazy imports (PEP 810): on Python 3.15 the modules named here are loaded
# only when first used. On older Python this line is just a normal list.
# Python 3.15 also has the keyword form:  lazy import json
__lazy_modules__ = ["json", "pathlib"]

import json  # noqa: E402
from pathlib import Path  # noqa: E402


def show_frozendict() -> None:
    # frozendict is a built-in only in Python 3.15 (PEP 814).
    settings = frozendict(host="localhost", port=8000)  # noqa: F821
    print("frozendict:", settings)
    try:
        settings["port"] = 9000
    except TypeError as error:
        print("Cannot change it:", error)


def show_lazy_import() -> None:
    print("json loaded before use?", "json" in sys.modules)
    data = json.loads('{"week": 1}')
    print("json loaded after use? ", "json" in sys.modules, data)
    print("Current folder:", Path(".").resolve().name)


def main() -> None:
    print("Python version:", sys.version.split()[0])
    if sys.version_info >= (3, 15):
        show_frozendict()
    else:
        print("frozendict needs Python 3.15. Run: uv python install 3.15")
    show_lazy_import()


if __name__ == "__main__":
    main()
