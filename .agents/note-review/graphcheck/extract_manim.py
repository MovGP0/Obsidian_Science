"""Extract ```manim blocks from notes into manimblocks.js. Usage: python -I extract_manim.py <out_dir> <note>..."""
import json, os, re, sys

out, notes = sys.argv[1], sys.argv[2:]
blocks = []
for f in notes:
    t = open(f, encoding="utf-8").read()
    for i, m in enumerate(re.finditer(r"```manim\n(.*?)\n```", t, re.S)):
        blocks.append({"note": os.path.basename(f), "idx": i + 1, "code": m.group(1)})
open(os.path.join(out, "manimblocks.js"), "w", encoding="utf-8").write("const MANIM_BLOCKS = " + json.dumps(blocks, ensure_ascii=False) + ";\n")
print(len(blocks), "manim blocks")
