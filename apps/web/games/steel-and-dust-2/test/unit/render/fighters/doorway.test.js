import { describe, expect, it } from 'vitest';
import { BC_GATE } from '../../../../src/data/bc-gate.js';
import { drawWallOverHero } from '../../../../src/render/fighters/doorway.js';
import { recordingPainter } from '../fx/fx-recorder.js';

const picture = (name) => ({ recordingId: () => name, width: 114, height: 192 });
const sheets = {
  images: { [BC_GATE.door]: picture('door') },
  ready: { [BC_GATE.door]: true },
  gate: { ready: true, image: picture('gate') },
};

function drawnOver(wall) {
  const opening = { x: 20, y: 40, width: 13, height: 40 };
  const gateRun = { inDoorway: true, way: 'out', doorway: { wall, opening, dark: true } };
  const { painter, log } = recordingPainter();
  drawWallOverHero(painter, { game: { gateRun, tickCount: 0, player: {} }, sheets });

  return log.filter((call) => call.startsWith('drawImage(')).map((call) => call.split(/[(,]/)[1]);
}

describe('a door drawn again over a hero in its hole', () => {
  it('has its leaves and the flame of its bowl over it, where it is a gate that opens', () => {
    expect(drawnOver({ kind: BC_GATE.door, x: 40, y: 100 })).toEqual(['door', 'gate', 'gate']);
  });
});
