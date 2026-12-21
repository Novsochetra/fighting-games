import json
import sys
import unicodedata
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from batch_parts import actors, causeway, effects, field, passages, roofs, shared
from batch_parts.doc import HEAD, TAIL
from batch_parts.seeds import SEEDS
from flat_view import flat_view

HERE = Path(sys.argv[0]).resolve().parent
FIRST_SEED = 23001
LAST_SEED = 23999
SECONDS_A_PAINTING = 13
SECTIONS = [
    causeway.WHOLE, causeway.CAUSEWAY, field.FIELD, roofs.ROOFS, passages.PASSAGES, passages.HEAP,
    shared.PIECES, shared.BREAKABLES, shared.HIDING, shared.KEYED_FX, effects.AIR, effects.LIFE,
    effects.LOOT, actors.RIDES, actors.DOOR, actors.RAIDERS, actors.BOSS, actors.MOCKS,
]
COLUMNS = '| Name | Seed | Layer or use | Parallax | Final game size | How to cut | What it must show | Risk |'
RULE = '| --- | --- | --- | --- | --- | --- | --- | --- |'


def batch_job(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed}

    if spec['magenta']:
        made['magenta'] = True

    made['text'] = flat_view(name, spec['text']) if spec['magenta'] else spec['text']

    return made


def build():
    jobs = []
    tables = []
    twins = []

    for title, specs in SECTIONS:
        rows = [f'### {title}', '', COLUMNS, RULE]

        for spec in specs:
            seed = SEEDS[spec['name']]
            jobs.append(batch_job(spec, spec['name'], seed))
            seeds = str(seed)
            risk = spec['risk']

            if spec['twin']:
                twin_seed = SEEDS[spec['name'] + '-b']
                jobs.append(batch_job(spec, spec['name'] + '-b', twin_seed))
                seeds = f'{seed}, {twin_seed}'
                risk += f', second seed `{spec["name"]}-b`'
                twins.append(f'| `{spec["name"]}` | {spec["twin"]} |')

            cells = [f'`{spec["name"]}`', seeds, spec['use'], spec['parallax'], spec['size'], spec['cut'], spec['show'], risk]
            rows.append('| ' + ' | '.join(cells) + ' |')

        tables.append('\n'.join(rows))

    return jobs, tables, twins


def cells_of(line):
    return [cell.strip() for cell in line.strip().strip('|').split('|')]


def aligned(table):
    head, _, *body = [cells_of(line) for line in table]
    widths = [max(3, *(len(row[i]) for row in [head, *body])) for i in range(len(head))]
    rows = [head, ['-' * width for width in widths], *body]

    return ['| ' + ' | '.join(cell.ljust(width) for cell, width in zip(row, widths)) + ' |' for row in rows]


# the repo's format check reads this file too, and it wants every table's columns padded to one
# width: padding them here keeps a fresh run of this script passing it with no formatter run after
def align_tables(text):
    out = []
    table = []

    for line in text.split('\n'):
        if line.startswith('|'):
            table.append(line)
            continue

        out += aligned(table) if table else []
        table = []
        out.append(line)

    return '\n'.join(out + (aligned(table) if table else []))


def problems(jobs, text):
    names = [made['name'] for made in jobs]
    found = []

    if len(set(names)) != len(names):
        found.append('two jobs share a name')

    seeds = [made['seed'] for made in jobs]

    if len(set(seeds)) != len(seeds):
        found.append('two jobs share a seed')

    if min(seeds) < FIRST_SEED or max(seeds) > LAST_SEED:
        found.append(f'a seed is outside {FIRST_SEED}-{LAST_SEED}')

    found += [f'{name}: a seed for a job that is not in the batch' for name in SEEDS if name not in names]

    found += [f'{made["name"]}: no "no pink, no purple"' for made in jobs if 'no pink, no purple' not in made['text']]

    # the padding counts one column a character, which is wrong for a wide or a joining one
    if any(unicodedata.east_asian_width(char) in 'WF' or unicodedata.combining(char) for char in text):
        found.append('a wide or joining character: its table would be padded wrong')

    return found


def main():
    jobs, tables, twins = build()
    count = {
        'jobs': len(jobs), 'twins': len(twins), 'first': FIRST_SEED, 'last': max(made['seed'] for made in jobs),
        'minutes': round(len(jobs) * SECONDS_A_PAINTING / 60),
    }

    text = HEAD.format(**count) + '\n\n'.join(tables) + '\n' + TAIL.format(twin_rows='\n'.join(twins), **count)
    text = align_tables(text)
    found = problems(jobs, text)

    if found:
        sys.exit('\n'.join(found))

    (HERE / 'batch1.json').write_text(json.dumps(jobs, indent=2, ensure_ascii=False) + '\n')
    (HERE.parent / 'prompts.md').write_text(text)
    print(count)


if __name__ == '__main__':
    main()
