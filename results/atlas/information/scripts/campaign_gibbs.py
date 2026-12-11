#!/usr/bin/env python3
"""Gibbs pipeline for the campaign families."""

from __future__ import annotations

from pathlib import Path

import gibbs_entropy as g

DATA = Path(__file__).resolve().parent.parent / "data"

g.ACTIONS = DATA / "campaign_level_actions.txt"
g.OUT = DATA / "campaign_gibbs.tsv"
g.OUT_JSON = DATA / "campaign_gibbs.json"
g.MAX_VERTICES = 256
g.KUBO_MAX_VERTICES = 64
g.main()
