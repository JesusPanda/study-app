import importlib, sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "papers"))
from common import write
mods = ["p3_2021_May_TZ1", "p3_2021_May_TZ2", "p3_2021_Nov", "p3_2022_May_TZ1", "p3_2022_May_TZ2", "p3_2022_Nov"]
probs = []
for m in mods: probs += importlib.import_module(m).PROBLEMS
write("hl_p3_2021_2022.json", probs)
