#!/usr/bin/env python3
import pathlib, sys
text = pathlib.Path("SKILL.md").read_text()
ok = text.startswith("---\n") and "\nname: stormbreaker" in text and "\ndescription:" in text
print("frontmatter ok" if ok else "frontmatter missing name/description")
sys.exit(0 if ok else 1)
