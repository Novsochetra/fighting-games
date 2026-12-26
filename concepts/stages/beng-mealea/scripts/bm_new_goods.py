"""What breaks on the road, out of ChatGPT's sheets `goods-e`, `moving-e` and `goods-n`: the raiders' goods in their
two sheets of eight cells and the Rubble Field's own, the old plank bridge and the thorn barrier, each in its states."""
import numpy as np

from bm_new_grade import graded, like_screen
from bm_new_join import joined
from bm_new_sheet import keyed, pieces, saved, smaller, trimmed

GOODS = 'apps/web/games/steel-and-dust-2/assets/sprites/lake'
CELL, RATION = (48, 30), (24, 18)
SPAN, WALK = (66, 87), 8
BARRIER = (54, 48)
# the half broken barrier lies in two pieces on its sheet
HALF_BROKEN = (slice(60, 110), slice(160, 222))


def in_cell(part, size=CELL, top=None):
    width, height = size
    cell = np.zeros((height, width, 4), int)
    rows, columns = part.shape[:2]
    left, first = (width - columns) // 2, height - rows if top is None else top
    cell[first : first + rows, left : left + columns] = part

    return cell


def strip(cells):
    return np.concatenate(cells, axis=1)


def goods(parts, jar):
    sack, burst, rack, fallen, pair, shards, _, one_broken, crate, burst_crate, box = parts
    less = lambda part, share: in_cell(smaller(part, share))
    whole_crate = less(crate, 0.69)

    first = [in_cell(jar), less(one_broken, 0.8), whole_crate, less(burst_crate, 0.66)]
    first += [less(rack, 0.7), less(fallen, 0.7), less(sack, 0.74), less(burst, 0.8)]
    other = [less(pair, 0.8), less(shards, 0.8), less(box, 0.95), less(burst_crate[:, ::-1], 0.6)]
    other += [less(rack[:, ::-1], 0.7), less(fallen[:, ::-1], 0.7), less(sack[:, ::-1], 0.74), less(burst[:, ::-1], 0.8)]

    return strip(first), strip(other)


def bridge(whole, cracked, left, right):
    width, _ = SPAN
    middle = cracked.shape[1] // 2
    short = joined(whole, whole, width)
    hung = np.concatenate([joined(cracked[:, :middle], cracked[:, :middle], 33, 6),
                           joined(cracked[:, middle:], cracked[:, middle:], 33, 6)], axis=1)
    parted = np.zeros((max(len(left), len(right)), width, 4), int)
    west, east = joined(left, left, 30, 8), joined(right, right, 30, 8)
    parted[: len(west), :30] = west
    parted[: len(east), -30:] = east

    return strip([in_cell(part, SPAN, WALK) for part in (short, hung, parted, parted)])


# the broken jar's shards lie apart; of the broken crate and the burst basket only so many columns fit a cell
JAR_SHARDS = (slice(20, 58), slice(188, 266))
CRATE_WIDE, BASKET_WIDE = 70, 76


def finds(wood):
    parts = [graded(part, wood) for _, _, part in pieces('goods-n')]
    shards = graded(trimmed(keyed('goods-n')[JAR_SHARDS]), wood)
    wreck, burst = trimmed(parts[4][:, :CRATE_WIDE]), trimmed(parts[6][:, :BASKET_WIDE])
    shares = [(parts[0], 0.68), (shards, 0.62), (parts[3], 0.55), (wreck, 0.66), (parts[5], 0.63), (burst, 0.62)]
    empty = np.zeros((CELL[1], CELL[0], 4), int)

    return strip([*(in_cell(smaller(part, share)) for part, share in shares), empty, empty])


def main():
    moving = [part for _, _, part in pieces('moving-e')]
    wood = like_screen(moving[0][2:13], (196, 380), (174, 181), 'camp-a')
    parts = [graded(part, wood) for _, _, part in pieces('goods-e')]
    first, other = goods(parts, pieces('things-c')[5][2])
    saved(first, f'{GOODS}/bm-breakables.png')
    saved(other, f'{GOODS}/bm-breakables-stores.png')
    saved(in_cell(smaller(parts[-1], 0.56), RATION), f'{GOODS}/bm-ration.png')
    saved(finds(wood), f'{GOODS}/bm-breakables-field.png')

    saved(bridge(*[graded(part, wood) for part in moving[:4]]), f'{GOODS}/bm-planks-moat.png')
    half = trimmed(keyed('moving-e')[HALF_BROKEN])
    barrier = [in_cell(graded(part, wood), BARRIER) for part in (moving[4], half, moving[7])]
    saved(strip(barrier), f'{GOODS}/bm-fence-moat.png')


if __name__ == '__main__':
    main()
