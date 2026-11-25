"""Verify the Free AI Coding Basics Guide static site.

Checks:
- All expected HTML pages exist
- Every HTML page links to style.css
- All internal links between site pages resolve to existing files
- Every page footer credits Asdale Dynamics, LLC and the copyright line
- No .github/workflows directory present
- LICENSE contains the exact required copyright line
- README credits Asdale Dynamics, LLC
- Docs markdown files exist
- No obvious secrets/API-key placeholders in docs or site
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
DOCS = ROOT / "docs"

PAGES = [
    "index.html",
    "free-editors.html",
    "ai-assistants.html",
    "prompts.html",
    "staying-in-control.html",
    "cheat-sheet.html",
]

DOCS_FILES = [
    "getting-started.md",
    "free-editors.md",
    "ai-assistants.md",
    "prompts.md",
    "staying-in-control.md",
    "cheat-sheet.md",
]

errors = []
warnings = []


def check(condition, message):
    if not condition:
        errors.append(message)


# 1. All pages exist
for page in PAGES:
    check((SITE / page).is_file(), f"Missing page: {page}")

# 2. Every page links to style.css
for page in PAGES:
    html = (SITE / page).read_text(encoding="utf-8")
    check('href="style.css"' in html, f"{page} does not link to style.css")

# 3. Internal links resolve
for page in PAGES:
    html = (SITE / page).read_text(encoding="utf-8")
    for href in re.findall(r'href="([^"]+\.html)"', html):
        target = SITE / href
        check(target.is_file(), f"{page}: broken link to {href}")

# 4. Every page footer credits Asdale Dynamics, LLC and the copyright line
for page in PAGES:
    html = (SITE / page).read_text(encoding="utf-8")
    check("Asdale Dynamics, LLC" in html,
          f"{page} footer does not credit Asdale Dynamics, LLC")
    check("Copyright (c) 2026 Asdale Dynamics, LLC" in html,
          f"{page} footer missing exact copyright line")

# 5. No .github/workflows
check(not (ROOT / ".github" / "workflows").exists(), ".github/workflows must not exist")

# 6. LICENSE exact copyright line
license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
check(
    "Copyright (c) 2026 Asdale Dynamics, LLC" in license_text,
    "LICENSE missing exact copyright line",
)

# 7. README credits Asdale Dynamics, LLC
readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
check("Asdale Dynamics, LLC" in readme_text, "README does not credit Asdale Dynamics, LLC")

# 8. Docs markdown files exist
for doc in DOCS_FILES:
    check((DOCS / doc).is_file(), f"Missing docs file: {doc}")

# 9. No secrets / API key placeholders in docs or site
secret_patterns = [r"sk-[A-Za-z0-9]{20,}", r"API_KEY\s*=\s*", r"secret\s*=\s*['\"]"]
for path in list(ROOT.glob("docs/*.md")) + list(SITE.glob("*.html")) + [ROOT / "README.md"]:
    text = path.read_text(encoding="utf-8")
    for pat in secret_patterns:
        check(not re.search(pat, text, re.IGNORECASE),
              f"{path.name} contains possible secret pattern: {pat}")

if errors:
    print("VERIFICATION FAILED")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("VERIFICATION PASSED")
print(f"  Pages checked: {len(PAGES)}")
print(f"  Internal links: all resolve")
print(f"  Page footer credits (Asdale Dynamics, LLC): present on all pages")
print(f"  Page footer copyright line: exact match on all pages")
print(f"  LICENSE copyright line: exact match")
print(f"  README credits Asdale Dynamics, LLC: yes")
print(f"  .github/workflows: absent")
print(f"  Docs markdown files: all {len(DOCS_FILES)} present")
print(f"  Secrets/API keys: none detected")
if warnings:
    print("Warnings:")
    for w in warnings:
        print(f"  - {w}")
