"""What grows on the road of the Drowned Causeway: turf that hangs over its broken edges (`cw-turf-*`, out of
../chatgpt/rework/edge-turf.png).
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_growth.py"""
from np_art import pieces, save
from np_settle import settled
from np_zone_causeway_painted import cut, tinted

# its red earth goes brown, its green a dull olive
TURF = dict(multiply=(0.76, 0.86, 0.79), saturation=0.44)
# among the painting's twelve ends the green ones, by the side they hang down on
ENDS = {'cw-turf-right': 9, 'cw-turf-left': 10}


def turf():
    ends = pieces(tinted(cut('rework/edge-turf', 320), **TURF), gap=2, smallest=60)

    return {name: settled(ends[index], 0.025) for name, index in ENDS.items()}


if __name__ == '__main__':
    for name, picture in turf().items():
        print(save(picture, f'dress/{name}.png').name, picture.size)
