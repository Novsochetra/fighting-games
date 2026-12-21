import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, baray, edge, effects, pools, shared
from batch_parts.doc import HEAD, KIT_TABLES, TAIL, table
from flat_view import flat_view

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


# a seed, once given to a job's name, stays with that name in seeds.json, also after the job has left
# the batch: a prompt can be rewritten or dropped without moving any other job's seed, and no seed
# is ever painted as two pictures. A new name takes the seed after the highest one ever given
def seed_of(name, seeds):
    if name not in seeds:
        seeds[name] = max(seeds.values(), default=FIRST_SEED - 1) + 1

    if seeds[name] > LAST_SEED:
        raise SystemExit(f'{name} is past the last seed of the mission, {LAST_SEED}')

    return seeds[name]


def batch_job(spec, name, seed, text):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, text) if spec['magenta'] else text

    return made


def build(seeds):
    jobs = []
    tables = []
    twins = []

    for title, specs in SECTIONS:
        rows = []

        for spec in specs:
            seed = seed_of(spec['name'], seeds)
            jobs.append(batch_job(spec, spec['name'], seed, spec['text']))
            shown = str(seed)
            risk = spec['risk']

            if spec['twin']:
                second = seed_of(spec['name'] + '-b', seeds)
                jobs.append(batch_job(spec, spec['name'] + '-b', second, spec['twin_text']))
                shown = f'{seed}, {second}'
                risk += f', second seed `{spec["name"]}-b`'
                twins.append([f'`{spec["name"]}`', spec['twin']])

            rows.append([f'`{spec["name"]}`', shown, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk])

        tables.append(f'### {title}\n\n' + table(COLUMNS, rows))

    return jobs, tables, twins


def main():
    ledger = HERE / 'seeds.json'
    seeds = json.loads(ledger.read_text())

    jobs, tables, twins = build(seeds)
    used = [job['seed'] for job in jobs]
    count = {
        'jobs': len(jobs), 'twins': len(twins), 'last': max(used), 'retired': len(seeds) - len(jobs),
        'minutes': round(len(jobs) * 13 / 60),
    }

    if len(set(used)) != len(used):
        raise SystemExit('two jobs of the batch share a seed: look at seeds.json')

    ledger.write_text(json.dumps(seeds, indent=2) + '\n')
    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    text = HEAD.format(**count, **KIT_TABLES) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_table=table(TWIN_COLUMNS, twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
