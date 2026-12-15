"""The small things on the tiles (`dress/<name>.png`), cut from the dressing sheets, each scaled so a
stone block is 16 w, leaned into its zone's light, rimmed by its sun and stood on a contact shadow
(their dress entry sinks them `SINK` rows into the ground):

    moat-<i>     rice tufts, cattails, lotus, a pot, rope, a mooring peg, marigold candles, sheaves,
                 twigs, pebbles, a mossy block            (bs-tile-moat-dress)
    wall-<i>     dry grass, a fern, a stone ball, loose blocks, leaves, lamp bowls, a nest, pebbles,
                 pots (cut above their plinths)            (bs-tile-wall-dress)
    burn-<i>     ash, a charred log, broken roof tiles, a jar, coals, a crate, iron, coins, a drum,
                 embers, a burnt bucket                    (bs-tile-burn-dress)
    terrace-<i>  dry grass, a fern, a finial, a slab, a potted lotus, frangipani, marigold petals, a
                 lamp bowl, a broom, pebbles, moss         (bs-tile-terrace-dress)
    offer-<i>    what the people leave                     (bs-dress-offerings)
    raid-<i>     what the raiders leave                    (bs-dress-raiders)
    rubble-<i>   broken blocks and fallen carvings         (bs-tile-rubble)
    court-<i>    the king's camp: drum, rack, fire basket, bowls, chair, pots, arrows, gong
    carved-<i>   single carved blocks, set into walls (no shadow)
    root-hang, nest-root   roots hanging under the wall-walk
"""
from bs_art import AIR, contact, fold, guard, keyed, pieces, resized, rimmed, save, shadowed, toward, trimmed

SINK = 2

WALL_BOXES = [(60, 30, 292, 152), (310, 10, 546, 160), (562, 96, 800, 196), (815, 80, 1052, 196),
              (1068, 120, 1305, 196), (40, 330, 292, 448), (290, 360, 560, 470), (600, 430, 760, 500),
              (820, 316, 1062, 486)]

SHEETS = {
    'moat': ('bs-tile-moat-dress', 0.09, 'moat'),
    'burn': ('bs-tile-burn-dress', 0.1, 'burn'),
    'terrace': ('bs-tile-terrace-dress', 0.09, 'terrace'),
    'offer': ('bs-dress-offerings', 0.075, 'terrace'),
    'raid': ('bs-dress-raiders', 0.1, 'burn'),
    'rubble': ('bs-tile-rubble', 0.12, 'wall'),
    'court': ('bs-court-props', 0.1, 'court'),
}


def lit(image, zone, share=0.05):
    sun = AIR[zone]['sun']

    return rimmed(toward(image, sun, share), sun, 1, 0.35)


def standing(image, zone):
    return guard(fold(shadowed(lit(image, zone), round(image.width * 1.1), SINK, 120), 32))


def sheet_set(prefix, name, scale, zone):
    found = pieces(keyed(name), join=8)

    return {f'{prefix}-{i}': standing(trimmed(resized(piece, scale)), zone) for i, (_, piece) in enumerate(found)}


def wall_set():
    out = {}
    for i, box in enumerate(WALL_BOXES):
        out[f'wall-{i}'] = standing(trimmed(resized(keyed('bs-tile-wall-dress', box=box), 0.1)), 'wall')

    root = trimmed(resized(keyed('bs-tile-wall-dress', box=(1110, 480, 1310, 760)), 0.12))
    nest = trimmed(resized(keyed('bs-tile-wall-dress', box=(400, 470, 480, 680)), 0.12))
    out['root-hang'] = guard(fold(lit(root, 'wall'), 24))
    out['nest-root'] = guard(fold(lit(nest, 'wall'), 24))

    return out


def carved_set():
    found = pieces(keyed('bs-tile-blocks-carved'), join=4)

    return {f'carved-{i}': guard(fold(toward(trimmed(resized(piece, 16 / piece.width)), (120, 56, 46), 0.2), 32))
            for i, (_, piece) in enumerate(found)}


def build():
    out = {}
    for prefix, spec in SHEETS.items():
        out.update(sheet_set(prefix, *spec))

    out.update(wall_set())
    out.update(carved_set())

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')

    for prefix in list(SHEETS) + ['wall', 'carved']:
        contact([(n, im) for n, im in made.items() if n.startswith(prefix + '-')], f'dress-{prefix}.png', 4, columns=8)
    print(len(made), 'pieces')
