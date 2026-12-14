import json
import sys
from pathlib import Path

from batch_parts import actors, effects, fig, forest, moat, ravine, shared, terrace
from batch_parts.doc import HEAD, TAIL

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


# every job has a seed of its own, so a batch that outgrows the mission's range must stop here
# instead of handing a second job a seed that is already used
def seed_at(index):
    seed = FIRST_SEED + index

    if seed > LAST_SEED:
        raise SystemExit(f'job {index + 1} needs seed {seed}, past the mission\'s range {FIRST_SEED}-{LAST_SEED}')

    return seed


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = spec['text']

    return made


def section_rows(title, specs, jobs, twins):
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

    return '\n'.join(rows)


def build():
    jobs = []
    twins = []
    tables = [section_rows(title, specs, jobs, twins) for title, specs in SECTIONS]

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    count = {
        'jobs': len(jobs), 'twins': len(twins), 'last': jobs[-1]['seed'],
        'minutes': round(len(jobs) * SECONDS_A_PAINTING / 60),
    }

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
