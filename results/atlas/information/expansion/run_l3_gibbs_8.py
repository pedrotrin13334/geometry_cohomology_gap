import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import gibbs_entropy as g
g.ACTIONS = HERE / "l3_chunk_8.txt"
g.OUT = HERE / "l3_gibbs_8.tsv"
g.OUT_JSON = HERE / "l3_gibbs_8.json"
g.MAX_VERTICES = 1200
g.KUBO_MAX_VERTICES = 0
g.main()
