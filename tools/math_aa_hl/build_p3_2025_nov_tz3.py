import importlib, sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "papers"))
from common import write
probs = []
for m in ["p3_2025_Nov_TZ3"]: probs += importlib.import_module(m).PROBLEMS
write("hl_p3_2025_nov_tz3.json", probs)
