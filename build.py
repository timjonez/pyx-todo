#!/usr/bin/env python3
"""Build script: transpiles all .pyx files to .py files."""

import os
import sys
from pathlib import Path

from pyx.transpiler import transpile


def find_pyx_files(directory: Path) -> list[Path]:
    """Recursively find all .pyx files in directory."""
    return sorted(directory.rglob("*.pyx"))


def transpile_file(pyx_path: Path) -> Path:
    """Transpile a single .pyx file to a .py file in the same directory."""
    py_source = transpile(pyx_path.read_text())
    py_path = pyx_path.with_suffix(".py")
    py_path.write_text(py_source)
    print(f"Transpiled: {pyx_path} -> {py_path}")
    return py_path


def ensure_init_files(directory: Path) -> None:
    """Create __init__.py files in all subdirectories containing pyx/py files."""
    for subdir in sorted(directory.rglob("")):
        if subdir == directory:
            continue
        init_file = subdir / "__init__.py"
        if not init_file.exists():
            init_file.write_text("")
            print(f"Created: {init_file}")


def main() -> int:
    components_dir = Path(__file__).parent / "components"
    if not components_dir.exists():
        print(f"Error: {components_dir} does not exist")
        return 1

    pyx_files = find_pyx_files(components_dir)
    if not pyx_files:
        print("No .pyx files found.")
        return 0

    for pyx_file in pyx_files:
        transpile_file(pyx_file)

    ensure_init_files(components_dir)
    print("Build complete!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
