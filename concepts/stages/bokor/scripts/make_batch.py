import json
import sys
from pathlib import Path

from batch_parts import actors, effects, hotel, road, shared
from batch_parts.doc import HEAD, TAIL

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 2801
LAST_SEED = 2899
SECTIONS = [
    road.WHOLE, road.ROAD, road.HEATH, hotel.TERRACES, hotel.CELLARS, hotel.ROOF, shared.PIECES,
    shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.FOG, effects.LIFE, effects.LOOT,
    actors.RIDES, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# the range holds 99 seeds and the batch more jobs than that: past 2899 the count starts again at
# 2801, where the same seed meets a different prompt and so paints a different picture
def seed_at(index):
    return FIRST_SEED + index % (LAST_SEED - FIRST_SEED + 1)


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = spec['text']

    return made


def build():
    jobs = []
    tables = []
    twins = []

    for title, specs in SECTIONS:
        rows = [f'### {title}', '', COLUMNS, RULE]

        for spec in specs:
            seed = seed_at(len(jobs))
            jobs.append(batch_job(spec, spec['name'], seed))
            seeds = str(seed)
            risk = spec['risk']

            if spec['twin']:
                second = seed_at(len(jobs))
                jobs.append(batch_job(spec, spec['name'] + '-b', second))
                seeds = f'{seed}, {second}'
                risk += f', second seed `{spec["name"]}-b`'
                twins.append(f'| `{spec["name"]}` | {spec["twin"]} |')

            cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]
            rows.append('| ' + ' | '.join(cells) + ' |')

        tables.append('\n'.join(rows))

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    count = {'jobs': len(jobs), 'twins': len(twins), 'reused': max(0, len(jobs) - (LAST_SEED - FIRST_SEED + 1))}

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=1, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
