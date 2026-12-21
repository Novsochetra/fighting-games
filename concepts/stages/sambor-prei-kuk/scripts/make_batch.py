import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, effects, fig, forest, moat, ravine, shared, terrace
from batch_parts.doc import HEAD, TAIL
from batch_parts.seeds import SEEDED
from flat_view import flat_view

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 21001
LAST_SEED = 21999
SECONDS_A_PAINTING = 13
SECTIONS = [
    forest.WHOLE, forest.FOREST, forest.RAFT_RIDE, moat.MOAT, ravine.RAVINE, fig.FIG, fig.DIG,
    terrace.HOIST_RIDE, terrace.TERRACE, shared.PIECES, shared.BREAKABLES, shared.HIDING, shared.KEYED_FX,
    effects.AIR, effects.LIFE, effects.LOOT, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# a job's seed is its name's place in `seeds.py`, so no job's seed moves when another job leaves the
# batch or joins it; a name with no place there must be added at its end, inside the mission's range
def seed_of(name):
    if name not in SEEDED:
        raise SystemExit(f'{name} has no seed: add it at the end of batch_parts/seeds.py')

    seed = FIRST_SEED + SEEDED.index(name)

    if seed > LAST_SEED:
        raise SystemExit(f'{name} needs seed {seed}, past the mission\'s range {FIRST_SEED}-{LAST_SEED}')

    return seed


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, spec['text']) if spec['magenta'] else spec['text']

    return made


def section_rows(title, specs, jobs, twins):
    rows = [f'### {title}', '', COLUMNS, RULE]

    for spec in specs:
        seed = seed_of(spec['name'])
        jobs.append(batch_job(spec, spec['name'], seed))
        seeds = str(seed)
        risk = spec['risk']

        if spec['twin']:
            second = seed_of(spec['name'] + '-b')
            jobs.append(batch_job(spec, spec['name'] + '-b', second))
            seeds = f'{seed}, {second}'
            risk += f', second seed `{spec["name"]}-b`'
            twins.append(f'| `{spec["name"]}` | {spec["twin"]} |')

        cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]
        rows.append('| ' + ' | '.join(cells) + ' |')

    return '\n'.join(rows)


def build():
    jobs = []
    twins = []
    tables = [section_rows(title, specs, jobs, twins) for title, specs in SECTIONS]

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    used = {job['name'] for job in jobs}
    count = {
        'jobs': len(jobs), 'twins': len(twins), 'last': max(job['seed'] for job in jobs),
        'retired': len([name for name in SEEDED if name not in used]),
        'minutes': round(len(jobs) * SECONDS_A_PAINTING / 60),
    }

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
