"""The way from Phnom Da's scripts to the shared cutter of painted animals (`concepts/stages/painted-animals/`)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'painted-animals'))
from painted_animals import FLIP, animal, biggest, breathing, far_birds, in_coat_of, nudged, packed, swung, trimmed  # noqa: E402, F401
