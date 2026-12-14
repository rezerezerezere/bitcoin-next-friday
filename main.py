# Bitcoin Next Friday: one number, one reason.
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = open(src).read().strip()
assert "$45,850" in line and len(line) < 280, "one short line, one exact number"
with open(os.path.join(out, "line.txt"), "w") as f:
    f.write(line + "\n")
print(line)
