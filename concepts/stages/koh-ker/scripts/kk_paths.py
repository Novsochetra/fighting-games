"""Where Koh Ker's art scripts write the decks and sheets they cut (the dressing and the review
sheets are in kk_dress).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECKS = HERE.parent / 'out/decks'
SHEETS = HERE.parent / 'out/sheets'
