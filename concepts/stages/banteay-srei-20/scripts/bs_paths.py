"""The older missions' cutting helpers this mission reuses (Preah Vihear's kit cells, Phnom Kulen's
cut), put on the import path."""
import sys
from pathlib import Path

STAGES = Path(__file__).resolve().parents[2]
for folder in ('phnom-kulen', 'preah-vihear', 'bokor'):
    sys.path.insert(0, str(STAGES / folder / 'scripts'))
