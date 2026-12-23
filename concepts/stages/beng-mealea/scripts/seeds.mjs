// which seeds take the recorded bot furthest along a road; run from the worktree root:
//   node seeds.mjs <theme> <ticks> <first seed> <how many>
import { pathToFileURL } from 'node:url';

const root = pathToFileURL(`${process.cwd()}/apps/web/games/steel-and-dust-2/`);
const load = (file) => import(new URL(file, root));
const { MISSIONS } = await load('src/data/missions/index.js');
const { createGameDriver, createScenarioGame } = await load('test/support/game-driver.js');
const { portableCos, portableSin } = await load('test/support/portable-trig.js');
const { seededRandom } = await load('test/support/seeded-random.js');
const { createRecordedRenderer } = await load('test/support/recorded-view.js');
const { runScenario } = await load('test/support/run-scenario.js');

const [theme, ticks = '4800', first = '1', count = '20'] = process.argv.slice(2);
const mission = MISSIONS.findIndex((one) => one.theme === theme);
const scheduled = { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] };

// the same run the regression test records: the bot, the schedule and a frame drawn every 240 ticks,
// as drawing takes random numbers too
function furthest(seed) {
  Object.assign(Math, { random: seededRandom(seed), sin: portableSin, cos: portableCos });
  const scenario = {
    mission,
    seed,
    ticks: Number(ticks),
    sampleEvery: 30,
    renderEvery: 240,
    scheduled,
  };
  const game = createScenarioGame(undefined, mission);
  const { samples } = runScenario(createGameDriver(game, createRecordedRenderer()), scenario);
  const zone = Math.max(...samples.map((sample) => sample.zone));

  return { seed, zone, x: Math.round(samples.at(-1).player.x), mode: samples.at(-1).mode };
}

for (let seed = Number(first); seed < Number(first) + Number(count); seed++) {
  console.log(JSON.stringify(furthest(seed)));
}
