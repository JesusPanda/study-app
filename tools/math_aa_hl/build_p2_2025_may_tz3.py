import importlib, sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "papers"))
from common import write
probs = []
for m in ["p2_2025_May_TZ3"]: probs += importlib.import_module(m).PROBLEMS
write("hl_p2_2025_may_tz3.json", probs)
