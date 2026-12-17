#!/usr/bin/env python3
"""Checks for the foundation and for instances. Standard library only.

  python3 tools/check.py                    check this foundation
  python3 tools/check.py --instance PATH    check an instance workspace (run at Verify; the
                                            instance never needs this script afterwards)

Leakage terms (names, employers, places that must never enter the foundation) are read
from the environment variable LEAKAGE_TERMS (comma-separated) or from a local, untracked
file .leakage-terms (one per line). They are never stored in the foundation itself.
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET = re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{16,}|ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
KERNEL = ["Mission", "Users and owners", "Context map", "Boundaries", "Ways of working", "Success", "Architecture record"]
CAP_ROWS = ["Status", "Trigger", "Not needed when", "Adds", "Cost", "Composes with", "Remove"]

def md_files(base):
    return [f for f in glob.glob(os.path.join(base, "**", "*.md"), recursive=True) if "/.git/" not in f]

def broken_links(base):
    out = []
    for f in md_files(base):
        for m in re.finditer(r"\]\(([^)#\s]+)", open(f, encoding="utf-8").read()):
            t = m.group(1)
            if t.startswith(("http", "mailto:")):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), t))):
                out.append(f"{os.path.relpath(f, base)} -> {t}")
    return out

def secrets(base):
    out = []
    for f in glob.glob(os.path.join(base, "**", "*"), recursive=True):
        if "/.git/" in f or not os.path.isfile(f) or os.path.getsize(f) > 2_000_000:
            continue
        try:
            if SECRET.search(open(f, encoding="utf-8", errors="ignore").read()):
                out.append(os.path.relpath(f, base))
        except OSError:
            pass
    return out

def leakage_terms():
    terms = [t.strip() for t in os.environ.get("LEAKAGE_TERMS", "").split(",") if t.strip()]
    p = os.path.join(ROOT, ".leakage-terms")
    if os.path.exists(p):
        terms += [l.strip() for l in open(p, encoding="utf-8") if l.strip()]
    return terms

def check_foundation():
    problems = []
    problems += [f"broken link: {x}" for x in broken_links(ROOT)]
    problems += [f"possible secret: {x}" for x in secrets(ROOT)]
    for f in glob.glob(os.path.join(ROOT, "capabilities", "*.md")):
        if f.endswith("README.md"):
            continue
        s = open(f, encoding="utf-8").read()
        for row in CAP_ROWS:
            if f"**{row}**" not in s:
                problems.append(f"{os.path.basename(f)}: missing row '{row}'")
        if "## Contract" not in s:
            problems.append(f"{os.path.basename(f)}: missing Contract section")
    terms = leakage_terms()
    for f in md_files(ROOT):
        s = open(f, encoding="utf-8").read().lower()
        for t in terms:
            if t.lower() in s:
                problems.append(f"leakage: '{t}' in {os.path.relpath(f, ROOT)}")
    if not terms:
        print("note: no leakage terms configured (LEAKAGE_TERMS or .leakage-terms)")
    return problems

def check_instance(path):
    problems = []
    agents = os.path.join(path, "AGENTS.md")
    if not os.path.exists(agents):
        return ["AGENTS.md missing at the workspace root"]
    s = open(agents, encoding="utf-8").read()
    for sec in KERNEL:
        if not re.search(rf"^##\s+{re.escape(sec)}\s*$", s, re.M):
            problems.append(f"AGENTS.md: missing section '{sec}'")
    if re.search(r"<[^>\n]{3,}>", s):
        problems.append("AGENTS.md: unfilled template placeholders remain")
    lines = s.count("\n")
    if lines > 150:
        problems.append(f"AGENTS.md: {lines} lines; aim under 150 (it is read on every request)")
    if ".bootstrap" in s or "BOOTSTRAP.md" in s:
        problems.append("AGENTS.md references the foundation; only the version string may remain")
    if os.path.isdir(os.path.join(path, ".bootstrap")):
        problems.append(".bootstrap/ still present: remove it (Detach)")
    problems += [f"broken link: {x}" for x in broken_links(path)]
    problems += [f"possible secret: {x}" for x in secrets(path)]
    return problems

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--instance":
        found = check_instance(sys.argv[2])
    else:
        found = check_foundation()
    for p in found:
        print("FAIL", p)
    print("ok" if not found else f"{len(found)} problem(s)")
    sys.exit(1 if found else 0)
