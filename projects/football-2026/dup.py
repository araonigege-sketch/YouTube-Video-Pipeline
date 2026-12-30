"""Two scenes may not share a name (the later file would silently replace the earlier one)."""
import re, collections, glob
d = collections.defaultdict(list)
for f in sorted(glob.glob("a*.py")):
    for m in re.finditer(r"^def (\w+)\(c, sh", open(f).read(), re.M):
        d[m[1]].append(f)
print("duplicate names:", {a: b for a, b in d.items() if len(b) > 1})
