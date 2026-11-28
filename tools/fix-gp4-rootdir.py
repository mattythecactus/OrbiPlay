#!/usr/bin/env python3
"""Fix a create-gp4 .gp4 whose <rootdir> lacks directories for some files.
create-gp4 emits a hardcoded rootdir template (sce_sys, sce_module, assets/*)
and PkgTool crashes ("Sequence contains no elements") when a file lives in a
dir not listed there (e.g. pplay skin/). This merges the dirs implied by
<files> targ_path entries into the existing <rootdir> tree, in place."""
import sys, re
import xml.etree.ElementTree as ET

gp4 = sys.argv[1]
text = open(gp4, encoding="utf-8").read()

tree = ET.fromstring(text)
files_el = tree.find("files")
dirs = {}
def add_path(d, parts):
    if not parts:
        return
    add_path(d.setdefault(parts[0], {}), parts[1:])
for f in files_el.findall("file"):
    parts = f.get("targ_path").split("/")[:-1]
    add_path(dirs, parts)

old = tree.find("rootdir")
def merge(existing, target):
    for child in existing.findall("dir"):
        merge(child, target.setdefault(child.get("targ_name"), {}))
if old is not None:
    merge(old, dirs)

def render(d, depth):
    out = []
    for name in sorted(d):
        pad = "\t" * depth
        if d[name]:
            out.append(f"{pad}<dir targ_name=\"{name}\">")
            out.extend(render(d[name], depth + 1))
            out.append(f"{pad}</dir>")
        else:
            out.append(f"{pad}<dir targ_name=\"{name}\" />")
    return out

new_block = "\t<rootdir>\n" + "\n".join(render(dirs, 2)) + "\n\t</rootdir>"
new_text, n = re.subn(r"\t<rootdir>.*?</rootdir>", new_block, text, count=1, flags=re.S)
assert n == 1, "rootdir block not found"
open(gp4, "w", encoding="utf-8").write(new_text)
print(f"fixed rootdir in {gp4}: top dirs now {sorted(dirs)}")
