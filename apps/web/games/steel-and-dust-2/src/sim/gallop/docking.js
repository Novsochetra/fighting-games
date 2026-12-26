import { BALAHA } from '../../data/gallop-run.js';
import { shake } from '../fx/camera-fx.js';
import { addPrint } from './prints.js';

// `run.bump` counts the ticks since the raft knocked against the landing, for its rocking (bob.js)
export function dock(game, gallop, raft) {
  const { run } = gallop;
  if (run.bump !== undefined) {
    run.bump += 1;
    return;
  }

  if (raft.sailing && raft.x >= raft.mooring - 0.5) {
    run.bump = 0;
    const bow = raft.x + raft.width;
    [-8, 6].forEach((ahead) => {
      addPrint(gallop, { kind: 'fan', x: bow + ahead, y: BALAHA.waterY + 2, facing: -1 });
    });
    shake(game, 2.5, 14);
    game.io.sfx('splash', false, { x: bow });
    game.io.sfx('blunt', false, { x: bow });
  }
}
