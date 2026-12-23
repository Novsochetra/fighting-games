// writes quality/round-N.md from a zones workflow's journal, so the marks are the reviewers' own
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MARKS = ['environment', 'composition', 'effects', 'light', 'colour', 'terrain'];
const ZONES = ['causeway', 'crossing', 'field', 'roofs', 'passages', 'sanctuary'];
const OUT = join(dirname(fileURLToPath(import.meta.url)), '../quality');

const [journal, transcripts, first = '1'] = process.argv.slice(2);

function reviewsOf(path) {
  const results = readFileSync(path, 'utf8').trim().split('\n').map(JSON.parse);

  return results.filter((line) => line.type === 'result' && line.result?.screens);
}

function zoneOf({ agentId }) {
  const prompt = readFileSync(join(transcripts, `agent-${agentId}.jsonl`), 'utf8').slice(0, 20000);
  const [, zone, round] = prompt.match(/review-(\w+)-(\d+)/) ?? ['', 'whole mission', 0];

  return { zone, round: Number(round) };
}

function zoneText({ zone, result }) {
  const screens = result.screens.map(({ x, score, note }) => `- x ${x}: **${score}** ${note}`);
  const faults = result.faults.map(
    ({ where, fault, fix }, i) => `${i + 1}. **${where}**: ${fault} _Fix:_ ${fix}`,
  );

  return [
    `## ${zone}`,
    `Best: ${result.best}`,
    screens.join('\n'),
    'Faults:',
    faults.join('\n'),
  ].join('\n\n');
}

function roundText(round, reviews) {
  const head = `| Zone | ${MARKS.join(' | ')} |\n| --- |${' --- |'.repeat(MARKS.length)}`;
  const rows = reviews.map(
    ({ zone, result }) => `| ${zone} | ${MARKS.map((mark) => result[mark]).join(' | ')} |`,
  );
  const intro =
    'Each zone was scored by a fresh reviewer (Opus 5.6) from its own pictures of the real game.';

  return `${[`# Round ${round}`, intro, [head, ...rows].join('\n'), ...reviews.map(zoneText)].join(
    '\n\n',
  )}\n`;
}

mkdirSync(OUT, { recursive: true });
const all = reviewsOf(journal).map((line) => ({ ...zoneOf(line), result: line.result }));

// round 0 is the judge of the whole mission, whose words go into whole-mission.md by hand
for (const round of new Set(all.map((review) => review.round).filter(Boolean))) {
  const reviews = all.filter((review) => review.round === round);
  reviews.sort((one, other) => ZONES.indexOf(one.zone) - ZONES.indexOf(other.zone));
  const number = round + Number(first) - 1;
  writeFileSync(join(OUT, `round-${number}.md`), roundText(number, reviews));
  console.log(
    number,
    reviews
      .map(({ zone, result }) => `${zone} ${MARKS.map((mark) => result[mark]).join('/')}`)
      .join('  '),
  );
}
