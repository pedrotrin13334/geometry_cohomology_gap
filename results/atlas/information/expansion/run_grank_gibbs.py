import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import gibbs_entropy as g
g.ACTIONS = HERE / "grank_actions.txt"
g.OUT = HERE / "grank_gibbs.tsv"
g.OUT_JSON = HERE / "grank_gibbs.json"
g.MAX_VERTICES = 1000
g.KUBO_MAX_VERTICES = 100
g.main()
