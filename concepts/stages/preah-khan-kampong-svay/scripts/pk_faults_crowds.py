"""Pictures of the dressing that stand more than once on one screen."""
from pk_faults_lib import SCREEN
from pk_faults_repeats import PATCH, found_again
from pk_faults_zone import art_of


def same_pieces(zone):
    kinds = {}
    for piece in zone.pieces:
        large = min(piece['width'], piece['height']) >= PATCH
        if piece['kind'] == 'dress' and large and _in_sight(zone, piece) > 0.55:
            kinds.setdefault(piece['file'], []).append(piece)
    for placed in kinds.values():
        crowd = max((_on_one_screen(piece, placed) for piece in placed), key=len)
        if len(crowd) > 1:
            corners = [(at['left'] - zone.left, at['top']) for at in crowd]
            boxes = [(x, y, x + crowd[0]['width'], y + crowd[0]['height']) for x, y in corners]
            yield found_again(boxes, f"the picture {crowd[0]['name']} {len(crowd)} times on one screen", 0.6)


def _in_sight(zone, piece):
    """the share of a picture that other dressing leaves to be seen"""
    shown, _ = zone.shown(piece)
    return 0 if shown is None else shown.sum() / max(1, (art_of(piece)[:, :, 3] > 0).sum())


def _on_one_screen(piece, placed):
    return [other for other in placed if 0 <= other['left'] + other['width'] - piece['left'] <= SCREEN[0]]
