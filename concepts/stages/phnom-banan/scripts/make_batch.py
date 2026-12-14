import json
import sys
from pathlib import Path

from batch_parts import actors, caves, effects, hill, river, shared, summit
from batch_parts.doc import HEAD, TAIL

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 26001
LAST_SEED = 26999
SECTIONS = [
    river.WHOLE, river.BANK, river.BRIDGE, hill.STAIR, hill.CATWALK, caves.SHRINE, caves.DEEP, summit.SUMMIT,
    shared.PIECES, shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, shared.STREAM, shared.WATER, effects.AIR,
    effects.LIFE, effects.LOOT, actors.RIDES, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# the mission's range holds 999 seeds, so every job has a seed of its own and none comes twice
def seed_at(index):
    seed = FIRST_SEED + index

    if seed > LAST_SEED:
        raise SystemExit(f'job {index + 1} is past the last seed {LAST_SEED}')

    return seed


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = spec['text']

    return made


def section_rows(specs, jobs, twins):
    rows = []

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

    return rows


def build():
    jobs = []
    tables = []
    twins = []

    for title, specs in SECTIONS:
        rows = [f'### {title}', '', COLUMNS, RULE, *section_rows(specs, jobs, twins)]
        tables.append('\n'.join(rows))

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    count = {'jobs': len(jobs), 'twins': len(twins), 'last': jobs[-1]['seed']}

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=1, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
