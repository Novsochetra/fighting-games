import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, causeway, courts, effects, moat, road, shared
from batch_parts.common import PAL_ARENA, PAL_COURT, PAL_ROAD, PAL_WAY
from batch_parts.doc import HEAD, TAIL
from batch_parts.seeds import FIRST_NEW_SEED, KEPT
from flat_view import flat_view

HERE = Path(sys.argv[0]).resolve().parent
LAST_SEED = 24999
SECONDS_A_PAINTING = 13
SECTIONS = [
    road.WHOLE, road.ROAD, causeway.WAY, moat.MOAT, courts.COURTS, courts.ARENA, shared.PIECES,
    shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.LIGHT, effects.LIFE, effects.LOOT,
    moat.RIDES, actors.DOOR, actors.RAIDERS, actors.GUARDIANS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| ---- | ---- | ------------ | -------- | --------------- | ---------- | ----------------- | ---- |'


# mission 24 owns 24001 to 24999, so every job has a seed of its own and none comes twice: a job
# that was in the batch before keeps the seed it had, a new one takes the next that was never used
def seed_giver():
    fresh = iter(range(FIRST_NEW_SEED, LAST_SEED + 1))

    def seed_of(name):
        if name in KEPT:
            return KEPT[name]

        seed = next(fresh, None)

        if seed is None:
            raise ValueError(f'{name} is past the last seed of the range, {LAST_SEED}')

        return seed

    return seed_of


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, spec['text']) if spec['magenta'] else spec['text']

    return made


def table_row(spec, seeds, risk):
    cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]

    return '| ' + ' | '.join(cells) + ' |'


def build():
    jobs = []
    tables = []
    twins = []
    seed_of = seed_giver()

    for title, specs in SECTIONS:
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

            rows.append(table_row(spec, seeds, risk))

        tables.append('\n'.join(rows))

    return jobs, tables, twins


def main():
    jobs, tables, twins = build()
    keyed = sum(1 for made in jobs if made.get('magenta'))
    seeds = [made['seed'] for made in jobs]
    minutes = round(len(jobs) * SECONDS_A_PAINTING / 60)
    count = {'jobs': len(jobs), 'twins': len(twins), 'last': max(seeds), 'keyed': keyed, 'minutes': minutes}

    if len(set(seeds)) != len(seeds):
        raise ValueError('a seed comes twice in the batch')

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    palettes = {'pal_road': PAL_ROAD, 'pal_way': PAL_WAY, 'pal_court': PAL_COURT, 'pal_arena': PAL_ARENA}
    text = HEAD.format(**count, **palettes) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
