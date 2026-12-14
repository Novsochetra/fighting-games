import json
import sys
from pathlib import Path

from batch_parts import actors, baray, edge, effects, pools, shared
from batch_parts.doc import HEAD, TAIL, table

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 25001
LAST_SEED = 25999
SECTIONS = [
    edge.WHOLE, edge.WATER, edge.EDGE, baray.GALLOP, baray.CAUSEWAY, pools.POOLS, pools.CONDUIT, pools.ISLAND,
    shared.PIECES, shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.FX, effects.LIFE, effects.LOOT,
    actors.RIDES, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = ['Name', 'Seed', 'Layer or use', 'Parallax', 'Final game size', 'How to cut', 'What it must show', 'Risk']
TWIN_COLUMNS = ['Job', 'Why it has a twin']


# every job has a seed of its own, so a batch that outgrew the mission's range must fail here
def seed_at(index):
    seed = FIRST_SEED + index

    if seed > LAST_SEED:
        raise SystemExit(f'job {index + 1} is past the last seed of the mission, {LAST_SEED}')

    return seed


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
                twins.append([f'`{spec["name"]}`', spec['twin']])

            rows.append([f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk])

        tables.append(f'### {title}\n\n' + table(COLUMNS, rows))

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    count = {'jobs': len(jobs), 'twins': len(twins), 'last': jobs[-1]['seed'], 'minutes': round(len(jobs) * 13 / 60)}

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_table=table(TWIN_COLUMNS, twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
