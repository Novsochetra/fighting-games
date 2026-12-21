import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, baray, effects, galleries, road, shared, wall
from batch_parts.doc import HEAD, TAIL
from flat_view import flat_view

HERE = Path(sys.argv[0]).resolve().parent
LEDGER = HERE / 'seeds.json'
FIRST_SEED = 22001
LAST_SEED = 22999
SECTIONS = [
    road.WHOLE, road.ROAD, baray.BARAY, wall.WALL, galleries.GALLERIES, galleries.COURT, shared.PIECES,
    shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.DUST, effects.LIFE, effects.LOOT,
    actors.RIDES, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# mission 22 owns the seeds 22001 to 22999. A job keeps the seed it was first given (seeds.json), and
# a new job takes the one after the highest ever given, so taking a job out moves no other job's
# seed and hands nobody a seed that was used before
def seed_of(name, given):
    if name not in given:
        seed = max(given.values(), default=FIRST_SEED - 1) + 1

        if seed > LAST_SEED:
            raise SystemExit(f'{name} is past seed {LAST_SEED}: the batch has outgrown its range')

        given[name] = seed

    return given[name]


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, spec['text']) if spec['magenta'] else spec['text']

    return made


def build(given):
    jobs = []
    tables = []
    twins = []

    for title, specs in SECTIONS:
        rows = [f'### {title}', '', COLUMNS, RULE]

        for spec in specs:
            seed = seed_of(spec['name'], given)
            jobs.append(batch_job(spec, spec['name'], seed))
            seeds = str(seed)
            risk = spec['risk']

            if spec['twin']:
                second = seed_of(spec['name'] + '-b', given)
                jobs.append(batch_job(spec, spec['name'] + '-b', second))
                seeds = f'{seed}, {second}'
                risk += f', second seed `{spec["name"]}-b`'
                twins.append(f'| `{spec["name"]}` | {spec["twin"]} |')

            cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]
            rows.append('| ' + ' | '.join(cells) + ' |')

        tables.append('\n'.join(rows))

    return jobs, tables, twins


def main():
    given = json.loads(LEDGER.read_text())

    jobs, tables, twins = build(given)
    last = max(job['seed'] for job in jobs)
    count = {'jobs': len(jobs), 'twins': len(twins), 'last': last, 'minutes': round(len(jobs) * 13 / 60)}

    LEDGER.write_text(json.dumps(given, indent=2) + '\n')

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=1, ensure_ascii=False) + '\n')
    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
