#!/usr/bin/env python3
"""
Validate Connect API endpoint coverage against the official OpenAPI spec.

This script compares:
  1) All documented /ssot paths + HTTP methods from Salesforce's OpenAPI YAML
  2) All BaseClient._request(...) usages in clients/ (static AST scan)

It prints missing and extra operations and exits non-zero if coverage is incomplete.

Usage:
  - Use local spec file:
      python3 scripts/validate_connect_api_coverage.py --spec /path/to/cdp-connect-api-Swagger.yaml
  - Download spec via curl:
      python3 scripts/validate_connect_api_coverage.py
"""

from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path


DEFAULT_SPEC_URL = "https://developer.salesforce.com/static/datacloud/connectapi/spec/cdp-connect-api-Swagger.yaml"


def _norm_path(path: str) -> str:
    path = path.strip()
    if path.startswith("/"):
        path = path[1:]
    if "?" in path:
        path = path.split("?", 1)[0]
    path = re.sub(r"\{[^}]+\}", "{}", path)
    path = re.sub(r"/+", "/", path)
    return path


def load_spec_text(spec_path: Path | None, spec_url: str) -> str:
    if spec_path:
        return spec_path.read_text(encoding="utf-8", errors="replace")

    result = subprocess.run(
        ["curl", "-sL", spec_url],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError(f"Failed to download spec from {spec_url}: {result.stderr.strip()}")
    return result.stdout


def parse_spec_operations(spec_text: str) -> set[tuple[str, str]]:
    """
    Extract (METHOD, path) operations for all /ssot endpoints from the OpenAPI YAML.

    Note: The YAML currently contains a 'complex key' entry for universalIdLookup:
      ? /ssot/universalIdLookup/{...}
      : get:
    This parser handles that case.
    """
    ops: set[tuple[str, str]] = set()
    in_paths = False
    current_path: str | None = None
    pending_complex_key_path: str | None = None

    for line in spec_text.splitlines():
        if line.startswith("paths:"):
            in_paths = True
            continue
        if not in_paths:
            continue

        m = re.match(r"^\s{2}(/ssot/[^:]+):\s*$", line)
        if m:
            current_path = _norm_path(m.group(1)[len("/ssot/") :])
            pending_complex_key_path = None
            continue

        m = re.match(r"^\s{2}\?\s(/ssot/.+)$", line)
        if m:
            pending_complex_key_path = _norm_path(m.group(1)[len("/ssot/") :])
            current_path = None
            continue

        m = re.match(r"^\s{2}:\s+(get|post|put|patch|delete):\s*$", line)
        if m and pending_complex_key_path:
            ops.add((m.group(1).upper(), pending_complex_key_path))
            current_path = pending_complex_key_path
            continue

        m = re.match(r"^\s{4}(get|post|put|patch|delete):\s*$", line)
        if m and current_path:
            ops.add((m.group(1).upper(), current_path))

    return ops


def parse_impl_operations(repo_root: Path) -> set[tuple[str, str]]:
    ops: set[tuple[str, str]] = set()
    for py_path in (repo_root / "clients").rglob("*.py"):
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            if not (isinstance(node.func, ast.Attribute) and node.func.attr == "_request"):
                continue
            if len(node.args) < 2:
                continue

            method_node, path_node = node.args[0], node.args[1]
            if not (isinstance(method_node, ast.Constant) and isinstance(method_node.value, str)):
                continue
            method = method_node.value.upper()

            if isinstance(path_node, ast.Constant) and isinstance(path_node.value, str):
                path = path_node.value
            elif isinstance(path_node, ast.JoinedStr):
                parts: list[str] = []
                for v in path_node.values:
                    if isinstance(v, ast.Constant) and isinstance(v.value, str):
                        parts.append(v.value)
                    else:
                        parts.append("{var}")
                path = "".join(parts)
            else:
                continue

            path = path.replace("{var}", "{}")
            ops.add((method, _norm_path(path)))
    return ops


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    spec_path = None
    spec_url = DEFAULT_SPEC_URL

    if "--spec" in argv:
        idx = argv.index("--spec")
        spec_path = Path(argv[idx + 1]).resolve()
    if "--url" in argv:
        idx = argv.index("--url")
        spec_url = argv[idx + 1]

    spec_text = load_spec_text(spec_path, spec_url)
    spec_ops = parse_spec_operations(spec_text)
    impl_ops = parse_impl_operations(repo_root)

    missing = sorted(spec_ops - impl_ops)
    extra = sorted(impl_ops - spec_ops)

    print(f"Spec ops: {len(spec_ops)}")
    print(f"Impl ops: {len(impl_ops)}")
    print(f"Missing:  {len(missing)}")
    print(f"Extra:    {len(extra)}")

    if missing:
        print("\nMissing operations:")
        for method, path in missing:
            print(f"  - {method} /ssot/{path}")

    if extra:
        print("\nExtra operations (implemented but not in spec parse):")
        for method, path in extra:
            print(f"  - {method} /ssot/{path}")

    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

