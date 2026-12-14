# Bitcoin Next Friday: one number, one reason.
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "line.txt"))
print(open(src).read().strip())
