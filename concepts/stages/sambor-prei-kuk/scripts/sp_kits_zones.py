"""Every kit of the mission, by its zone."""
from sp_kits_zones_inner import INNER
from sp_kits_zones_open import OPEN

ZONES = {**OPEN, **INNER}
