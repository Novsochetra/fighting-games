import { BOAT_KINDS } from '../../../data/boats.js';
import { boatsUnderWay, wakePoints } from '../boats-under-way.js';
import { drawLakeFrame } from '../lake-sprites.js';

// the painted wave at our own raft's bow (npBowWave) and the foam at its stern, solid, for the rafts of
// the raiders too: high as one comes on, low once it is drawn along at our side
const COMES = { frames: [1, 2, 3, 4], ticks: 6 };
const KEEPS = { frames: [0, 5, 0, 1], ticks: 9 };
const ASTERN = 5;
// how far inside its hull each begins
const [IN_BOW, IN_STERN] = [4, 6];
// under this pace of ours nothing breaks at a raft that lies beside us
const CALM = 0.6;

const frameOf = ({ frames, ticks }, tick) => frames[Math.floor(tick / ticks) % frames.length];

function washOfRaft(boat, { run, tick }) {
  if (boat.state !== 'docked') {
    return frameOf(COMES, tick);
  }

  return run.speed > CALM ? frameOf(KEEPS, tick) : null;
}

const isAfloat = ({ state }) => state !== 'sinking';

export function drawRaidersWash({ context }, { boats, gallop, sheets, cameraX, tick }) {
  const afloat = boats.filter(isAfloat);
  const coming = new Set(boatsUnderWay({ boats: afloat, cameraX }));
  for (const boat of afloat) {
    const frame = washOfRaft(boat, { run: gallop.run, tick });
    if (frame === null || (boat.state !== 'docked' && !coming.has(boat))) {
      continue;
    }

    const { waterline, ...points } = wakePoints(boat, tick);
    const facing = BOAT_KINDS[boat.kind].astern ? 1 : points.facing;
    const [bow, stern] = facing > 0 ? [boat.x + boat.width, boat.x] : [boat.x, boat.x + boat.width];
    const y = waterline + 3;

    const astern = { frame: Math.floor(tick / ASTERN) % 5, x: stern + IN_STERN * facing };
    drawLakeFrame(context, sheets, { name: 'npSternFoam', ...astern, y: y - 1, facing });
    drawLakeFrame(context, sheets, {
      name: 'npBowWave',
      frame,
      x: bow - IN_BOW * facing,
      y,
      facing,
    });
  }
}
