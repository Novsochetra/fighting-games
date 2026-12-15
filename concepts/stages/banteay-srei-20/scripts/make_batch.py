# writes scripts/batch1.json from the job files and the job tables of prompts.md between its two
# markers, then checks the batch: python3 scripts/make_batch.py (from concepts/stages/banteay-srei)
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import bs_jobs_scene  # noqa: E402,F401
import bs_jobs_kit  # noqa: E402,F401
import bs_jobs_things  # noqa: E402,F401
from bs_common import JOBS  # noqa: E402

FIRST, LAST = 3001, 3099
START, END = '<!-- jobs:start -->', '<!-- jobs:end -->'
HEAD = (
    '| Name | Seed | Layer or use | Parallax or tiling | Final game size | How to cut | What it must show | Risk |\n'
    '| ---- | ---- | ------------ | ------------------ | --------------- | ---------- | ----------------- | ---- |'
)
STONE = 'warm rose-red and coral-terracotta sandstone'
FLAT = (
    'the steps and the building stand together on one flat level ground line along the very bottom, nothing '
    'under them, no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line'
)


# the range holds 99 seeds and the batch more jobs than that: past the last seed the count starts
# again at the first, on a different prompt, so a twin still sits on the seed after its original
def seeds():
    number = FIRST
    while True:
        yield number
        number = FIRST if number == LAST else number + 1


def entry(spec, name, seed):
    made = {'name': name, 'ratio': spec['ratio'], 'seed': seed, 'text': spec['text']}
    if spec['key']:
        made['magenta'] = True

    return made


def build():
    batch, lines, twins = [], [], []
    numbers = seeds()

    for spec in JOBS:
        if 'group' in spec:
            lines += ['', '### ' + spec['group'], ''] + ([spec['note'], ''] if spec['note'] else []) + [HEAD]
            continue

        seed = next(numbers)
        batch.append(entry(spec, spec['name'], seed))
        shown, risk = str(seed), spec['risk']

        if spec.get('twin'):
            second = next(numbers)
            batch.append(entry(spec, spec['name'] + '-b', second))
            shown = f'{seed}, {second}'
            risk += f", second seed `{spec['name']}-b`"
            twins.append(f"| `{spec['name']}` | {spec['twin']} |")

        cells = [f"`{spec['name']}`", shown, spec['use'], spec['par'], spec['size'], spec['cut'], spec['shows'], risk]
        lines.append('| ' + ' | '.join(cells) + ' |')

    table = ['', '### The second seeds', '', '| Job | Why it has a twin |', '| --- | ----------------- |'] + twins

    return batch, '\n'.join(lines + table) + '\n'


def problems(batch):
    names = [made['name'] for made in batch]
    found = [f'{name}: name used twice' for name in set(names) if names.count(name) > 1]

    for made in batch:
        text, name = made['text'], made['name']
        checks = {
            'seed out of range': FIRST <= made['seed'] <= LAST,
            'no light sentence': bool(re.search(r'\blit\b|light', text)),
            'no "no pink, no purple"': 'no pink, no purple' in text,
            'no "no text"': 'no text' in text,
            'pink asked for': not re.search(r'(?<!no )pink', text),
            'the stone without its words': name == 'bs-tile-backwall' or text.count('sandstone') == text.count(STONE),
            'door without the flat ground line': 'door-end' not in name or FLAT in text,
        }
        found += [f'{name}: {what}' for what, fine in checks.items() if not fine]

    for first, second in zip(batch, batch[1:]):
        if second['name'] == first['name'] + '-b' and second['seed'] == first['seed']:
            found.append(f"{second['name']}: same seed as its original")

    return found


def main():
    batch, tables = build()
    (HERE / 'batch1.json').write_text(json.dumps(batch, indent=1, ensure_ascii=False) + '\n')

    page = HERE.parent / 'prompts.md'
    if page.exists() and START in page.read_text():
        before, rest = page.read_text().split(START)
        page.write_text(before + START + '\n' + tables + END + rest.split(END)[1])

    found = problems(batch)
    twins = sum(made['name'].endswith(('-b', '-c')) for made in batch)
    print(len(batch), 'jobs,', twins, 'second seeds,', len(found), 'problems')
    print('\n'.join(found))


main()
