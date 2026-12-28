import { parseArgs } from 'node:util';
import { SCANS_ROOT } from '../../paths.js';
import { scanScene } from './scan-scene.js';

const USAGE = `npm run scene:scan -- <mission> [--zone <0, 1, … or ride-0, …>] [--port 8765] [--game steel-and-dust-2]
A mission is named by its theme (phnomDa, preahKhan). npm run dev must be running at the port.`;

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    zone: { type: 'string' },
    port: { type: 'string', default: '8765' },
    game: { type: 'string', default: 'steel-and-dust-2' },
  },
});
const [scene] = positionals;

async function scan() {
  const { folder, taken } = await scanScene({
    address: `http://localhost:${values.port}`,
    scansRoot: SCANS_ROOT,
    game: values.game,
    scene,
    zone: values.zone ?? null,
    report: (words) => console.log(words),
  });

  console.log(`${taken} pictures in ${folder}`);
}

function fail(words) {
  console.error(words);
  process.exitCode = 1;
}

if (scene) {
  await scan().catch((error) => fail(`The scan stopped. ${error.message}`));
} else {
  fail(USAGE);
}
