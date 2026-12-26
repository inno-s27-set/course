"""Make sibling helpers available when running a renderer by file path."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
