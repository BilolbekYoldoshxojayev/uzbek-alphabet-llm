"""Where things live. followup/ is inside the Research repo, which holds the big data and the converter."""
import os
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
RESEARCH = Path(os.environ.get("UZ_RESEARCH", PROJECT.parent))   # followup/ sits inside the Research repo
DATA = PROJECT / "data"
RESULTS = PROJECT / "results"
