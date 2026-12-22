"""Where the raiders' scripts read and write."""
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
GAME = REPO / 'apps/web/games/steel-and-dust-2'
ENEMIES = GAME / 'assets/sprites/enemies'
FX = GAME / 'assets/sprites/fx'
PAINTED = Path.home() / 'ComfyUI-Shared/output/sambor-prei-kuk'
