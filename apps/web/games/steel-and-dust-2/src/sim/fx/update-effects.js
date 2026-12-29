import { floorBelow } from '../stage/terrain.js';
import { HEAVY_PARTICLE_MOVERS } from './heavy/index.js';
import { RUBBLE_MOVERS } from './rubble.js';
import { stepGear } from './loose-gear.js';
import { ROOF_PARTICLE_MOVERS } from './roof-tell.js';
import { SEA_PARTICLE_MOVERS } from './sea-spray.js';
import { SMOKE_PARTICLE_MOVERS } from './smoke-puffs.js';

const MAX_PARTICLES = 500;

const MOVE_PARTICLE = {
  ...ROOF_PARTICLE_MOVERS,
  ...SMOKE_PARTICLE_MOVERS,

  spark(particle) {
    particle.x += particle.vx;
    particle.y += particle.vy;
    particle.vx *= 0.86;
    particle.vy *= 0.86;
  },

  dust(particle) {
    particle.x += particle.vx;
    particle.y += particle.vy;
    particle.vx *= 0.92;
    particle.vy -= 0.005;
    if (particle.life % 5 === 0 && particle.size < 5) {
      particle.size++;
    }
  },

  chunk(particle, terrain) {
    const lastY = particle.y;
    particle.vy += 0.25;
    particle.x += particle.vx;
    particle.y += particle.vy;
    const floor = floorBelow(terrain, particle.x, lastY);
    if (particle.y > floor) {
      particle.y = floor;
      particle.vy *= -0.4;
      particle.vx *= 0.7;
    }
  },

  mote(particle) {
    particle.x += particle.vx;
    particle.y += particle.vy;
  },

  // a leaf thrown about slows to its own drift, rocks from side to side and lies where it lands
  leaf(particle, terrain) {
    if (particle.resting) {
      return;
    }

    const lastY = particle.y;

    particle.vy += (particle.fall - particle.vy) * 0.08;
    particle.vx *= 0.94;
    particle.x += particle.vx + Math.sin(particle.life * 0.12 + particle.phase) * particle.sway;
    particle.y += particle.vy;

    const floor = floorBelow(terrain, particle.x, lastY);

    if (particle.y >= floor) {
      Object.assign(particle, { y: floor - 1, resting: true });
    }
  },

  // a grain of grit drops fast, bounces once off what it hits and lies there till it fades
  grit(particle, terrain) {
    if (particle.resting) {
      return;
    }

    const lastY = particle.y;

    particle.vy = Math.min(4, particle.vy + 0.22);
    particle.x += particle.vx;
    particle.y += particle.vy;

    const floor = floorBelow(terrain, particle.x, lastY);

    if (particle.y >= floor) {
      const bounce = { vy: particle.vy * -0.3, vx: particle.vx * 0.5, bounced: true };

      Object.assign(particle, { y: floor - 1 }, particle.bounced ? { resting: true } : bounce);
    }
  },

  // a startled firefly darts off, slows and drifts upward as it settles
  firefly(particle) {
    particle.vx *= 0.96;
    particle.vy = particle.vy * 0.96 - 0.004;
    particle.x += particle.vx + Math.sin(particle.life * 0.1 + particle.phase) * 0.2;
    particle.y += particle.vy;
  },
};
MOVE_PARTICLE.streak = MOVE_PARTICLE.mote;
Object.assign(MOVE_PARTICLE, HEAVY_PARTICLE_MOVERS, SEA_PARTICLE_MOVERS, RUBBLE_MOVERS);

function updateParticles(game) {
  for (const particle of game.particles) {
    particle.life--;
    MOVE_PARTICLE[particle.kind](particle, game.terrain);
  }

  game.particles = game.particles.filter((particle) => particle.life > 0);
  if (game.particles.length > MAX_PARTICLES) {
    game.particles.splice(0, game.particles.length - MAX_PARTICLES);
  }
}

function updateFloaters(game) {
  for (const effect of game.effects) {
    effect.time++;
    if (effect.kind === 'gear') {
      stepGear(game, effect);
    }
  }

  game.effects = game.effects.filter((effect) => effect.time < effect.duration);
  for (const floater of game.floaters) {
    floater.time++;
    if (floater.vx && floater.time < 20) {
      floater.x += floater.vx;
    }
  }

  game.floaters = game.floaters.filter(({ time, big, lasts }) => time < (lasts ?? (big ? 70 : 40)));
}

function settleCamera(camera) {
  if (camera.zoom.time > 0) {
    camera.zoom.time--;
  }

  camera.kickX *= 0.75;
  camera.kickY *= 0.75;
  if (Math.abs(camera.kickX) < 0.05) {
    camera.kickX = 0;
  }

  if (Math.abs(camera.kickY) < 0.05) {
    camera.kickY = 0;
  }
}

export function updateEffects(game) {
  updateParticles(game);
  updateFloaters(game);
  if (game.comboResult && ++game.comboResult.time > 110) {
    game.comboResult = null;
  }

  if (game.weaponPopup > 0) {
    game.weaponPopup--;
  }

  if (game.hurtFlash > 0) {
    game.hurtFlash--;
  }

  settleCamera(game.camera);
}
