#!/usr/bin/env python3
"""Gibbs profile for the fiber-tower level-3 action."""
from pathlib import Path
import gibbs_entropy as g

DATA = Path(__file__).resolve().parent.parent / "data"
g.ACTIONS = DATA / "fiber_tower_actions.txt"
g.OUT = DATA / "fiber_tower_gibbs.tsv"
g.OUT_JSON = DATA / "fiber_tower_gibbs.json"
g.MAX_VERTICES = 1024
g.KUBO_MAX_VERTICES = 512
g.main()
