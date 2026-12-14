import json
import sys
from pathlib import Path

from batch_parts import actors, causeway, courts, effects, moat, road, shared
from batch_parts.doc import HEAD, TAIL

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 24001
LAST_SEED = 24999
SECTIONS = [
    road.WHOLE, road.ROAD, causeway.WAY, moat.MOAT, courts.COURTS, courts.ARENA, shared.PIECES,
    shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.LIGHT, effects.LIFE, effects.LOOT,
    moat.RIDES, actors.DOOR, actors.RAIDERS, actors.GUARDIANS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# mission 24 owns 24001 to 24999, so every job has a seed of its own and none comes twice
def seed_at(index):
    seed = FIRST_SEED + index

    if seed > LAST_SEED:
        raise ValueError(f'job {index + 1} is past the last seed of the range, {LAST_SEED}')

    return seed


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = spec['text']

    return made


def table_row(spec, seeds, risk):
    cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]

    return '| ' + ' | '.join(cells) + ' |'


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

            rows.append(table_row(spec, seeds, risk))

        tables.append('\n'.join(rows))

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    keyed = sum(1 for made in jobs if made.get('magenta'))
    count = {'jobs': len(jobs), 'twins': len(twins), 'last': jobs[-1]['seed'], 'keyed': keyed}

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
