import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, caves, effects, hill, river, shared, summit
from batch_parts.doc import HEAD, TAIL
from batch_parts.seeds import SEEDS
from flat_view import flat_view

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


# seeds are looked up by name so adding or removing a job moves no other job's seed
def seed_of(name, jobs):
    seed = SEEDS.get(name)

    if seed is None:
        raise SystemExit(f'{name} has no seed in batch_parts/seeds.py')

    if not FIRST_SEED <= seed <= LAST_SEED:
        raise SystemExit(f'{name} has seed {seed}, outside {FIRST_SEED} to {LAST_SEED}')

    if any(made['seed'] == seed for made in jobs):
        raise SystemExit(f'{name} has seed {seed}, which another job has already')

    return seed


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, spec['text']) if spec['magenta'] else spec['text']

    return made


def section_rows(specs, jobs, twins):
    rows = []

    for spec in specs:
        seed = seed_of(spec['name'], jobs)
        jobs.append(batch_job(spec, spec['name'], seed))
        seeds = str(seed)
        risk = spec['risk']

        if spec['twin']:
            second = seed_of(spec['name'] + '-b', jobs)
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
    stale = sorted(set(SEEDS) - {made['name'] for made in jobs})

    if stale:
        raise SystemExit(f'batch_parts/seeds.py names jobs that are not in the batch: {stale}')

    count = {'jobs': len(jobs), 'twins': len(twins), 'last': max(made['seed'] for made in jobs)}

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=1, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
