#!/usr/bin/env python3
"""Static safety check for this plugin. Run it before every release / install update.

  python3 tests/safety_check.py

It fails (exit code 1) if anything in the plugin could act on its own or reach
outside your machine:
  - plugin hooks, MCP servers, agents, or commands that auto-run
  - Python scripts importing anything outside a small offline stdlib allowlist
    (no network, no subprocess, no ctypes, no pickle, ...)
  - dangerous calls: eval, exec, compile, __import__, os.system, os.remove, ...
  - hidden / invisible / bidirectional Unicode characters in any file
    (used to hide instructions from human reviewers)
  - unexpected file types (binaries, shell scripts, archives)
  - web links inside skill instructions (skills shouldn't send Claude to fetch
    instructions from the internet)
"""
import ast
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALLOWED_IMPORTS = {
    "argparse", "csv", "io", "json", "os", "re", "statistics", "sys", "unicodedata", "unittest",
    "importlib", "tempfile", "contextlib",
}
TEST_ONLY_IMPORTS = {"unittest", "importlib", "tempfile", "contextlib"}
BANNED_CALLS = {"eval", "exec", "compile", "__import__", "breakpoint", "input"}
ALLOWED_OS_ATTRS = {"path"}  # os.path.* only; no os.system, os.remove, os.environ, ...
ALLOWED_EXT = {".md", ".py", ".json", ".yml", ".txt", ".csv", ""}
ALLOWED_DOTFILES = {".gitignore"}
FORBIDDEN_PATHS = {"hooks", ".mcp.json", "agents", "commands", "bin"}
HIDDEN_CHARS = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
URL_RE = re.compile(r"https?://", re.I)


def files():
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x != ".git" and x != "__pycache__"]
        for f in fs:
            yield os.path.join(d, f)


def rel(p):
    return os.path.relpath(p, ROOT)


def check_python(path, problems):
    is_test = rel(path).startswith("tests" + os.sep)
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for name in names:
                top = name.split(".")[0]
                if top not in ALLOWED_IMPORTS or (top in TEST_ONLY_IMPORTS and not is_test):
                    problems.append(f"{rel(path)}:{node.lineno} imports '{name}' (not on the offline allowlist)")
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id in BANNED_CALLS:
                problems.append(f"{rel(path)}:{node.lineno} calls {f.id}()")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "os" and node.attr not in ALLOWED_OS_ATTRS:
                problems.append(f"{rel(path)}:{node.lineno} uses os.{node.attr}")


def main():
    problems = []
    for p in files():
        r = rel(p)
        parts = r.split(os.sep)
        if parts[0] in FORBIDDEN_PATHS:
            problems.append(f"{r}: hooks/MCP/agents/commands are not allowed in this plugin")
        name = os.path.basename(p)
        ext = os.path.splitext(name)[1].lower()
        if name.startswith(".") and name not in ALLOWED_DOTFILES and ".github" not in parts and ".claude-plugin" not in parts:
            problems.append(f"{r}: unexpected dotfile")
        elif ext not in ALLOWED_EXT:
            problems.append(f"{r}: unexpected file type '{ext}'")
        try:
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
        except UnicodeDecodeError:
            problems.append(f"{r}: not UTF-8 text (binary files are not allowed)")
            continue
        m = HIDDEN_CHARS.search(text)
        if m and not r.startswith("scripts" + os.sep) and not r.startswith("tests" + os.sep):
            problems.append(f"{r}: hidden Unicode character U+{ord(m.group()):04X}")
        if ext == ".py":
            if HIDDEN_CHARS.search(text):
                # scripts may mention these characters only as \\u escapes, never raw
                problems.append(f"{r}: raw hidden Unicode character in Python source")
            if r != os.path.join("tests", "safety_check.py"):  # the checker itself is a dev tool
                check_python(p, problems)
        if r.startswith("skills" + os.sep) and URL_RE.search(text):
            problems.append(f"{r}: contains a web link; skills must not point Claude at remote instructions")

    manifest = os.path.join(ROOT, ".claude-plugin", "plugin.json")
    with open(manifest, encoding="utf-8") as fh:
        data = json.load(fh)
    for key in ("hooks", "mcpServers", "agents", "commands", "lspServers"):
        if key in data:
            problems.append(f".claude-plugin/plugin.json declares '{key}'")

    for d in sorted(os.listdir(os.path.join(ROOT, "skills"))):
        sk = os.path.join(ROOT, "skills", d, "SKILL.md")
        if not os.path.isfile(sk):
            problems.append(f"skills/{d}: missing SKILL.md")
            continue
        with open(sk, encoding="utf-8") as fh:
            head = fh.read(600)
        if not re.match(r"---\nname: " + re.escape(d) + r"\ndescription: .+\n---", head):
            problems.append(f"skills/{d}/SKILL.md: frontmatter must start with name: {d} and a description")

    if problems:
        print("SAFETY CHECK FAILED")
        for p in problems:
            print("  - " + p)
        return 1
    print("Safety check passed: skills only, offline stdlib scripts, no hooks/MCP, no hidden characters.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
