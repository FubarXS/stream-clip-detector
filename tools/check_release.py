"""Release check. Run it before every release:   python tools/check_release.py
The Windows build runs it on every tag:           python tools/check_release.py v0.8.0   (it stops the build on a mismatch)

It checks that
  1. VERSION in brand.py looks like 1.2.3 (this is what the program shows at the bottom right and in Settings),
  2. the newest section of CHANGELOG.md is for exactly that version and ends with the line 'Version 1.2.3.',
  3. the tag (when given) is 'v' + VERSION - a tag made on a commit with an older VERSION would build an old program,
  4. every helper module of stream_clip_detector.spec exists, and every root module is in the file map of PROJECT_NOTES.md.
Exit code 0 = all good, 1 = something to fix (the messages say what)."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda name: open(os.path.join(ROOT, name), encoding="utf-8").read()


def main(tag=""):
    problems, notes = [], []
    m = re.search(r'^VERSION\s*=\s*"(\d+\.\d+\.\d+)"', read("brand.py"), re.M)
    version = m.group(1) if m else None
    if not version:
        return ["brand.py: VERSION = \"x.y.z\" not found."], []

    head = re.search(r"^## (\S+) - [^\n]*\n(.*?)(?=^## |\Z)", read("CHANGELOG.md"), re.M | re.S)
    if not head:
        problems.append("CHANGELOG.md: no '## x.y.z - date' section found.")
    else:
        if head.group(1) != version:
            problems.append(f"CHANGELOG.md: the newest section is {head.group(1)} but VERSION in brand.py is {version}.")
        if f"- Version {version}." not in head.group(2):
            problems.append(f"CHANGELOG.md: the section {head.group(1)} must end with the item 'Version {version}.'")

    if re.fullmatch(r"v\d+\.\d+\.\d+", tag or "") and tag != "v" + version:
        problems.append(f"The tag is {tag} but the program says {version}: the build would contain an old program. "
                        f"Commit the right files first, then tag v{version} on that commit.")

    spec = read("stream_clip_detector.spec")
    hidden = re.search(r"hidden = \[(.*?)\]", spec, re.S)
    for mod in re.findall(r'"(\w+)"', hidden.group(1) if hidden else ""):
        if not os.path.exists(os.path.join(ROOT, mod + ".py")):
            problems.append(f"stream_clip_detector.spec lists '{mod}' but {mod}.py does not exist.")
    mine = read("PROJECT_NOTES.md")
    for f in sorted(os.listdir(ROOT)):
        if f.endswith(".py") and f"`{f}`" not in mine and not f.startswith("make_"):
            notes.append(f"PROJECT_NOTES.md: {f} is not in the file map.")
    return problems, notes


if __name__ == "__main__":
    bad, notes = main(sys.argv[1] if len(sys.argv) > 1 else "")
    for n in notes:
        print("note:", n)
    for b in bad:
        print("ERROR:", b)
    print("Release check:", "FAILED" if bad else "OK")
    sys.exit(1 if bad else 0)
