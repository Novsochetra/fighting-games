import { WORLD_ART } from '../art/worlds/index.js';
import { createTerrain } from '../sim/terrain.js';
import { buildWorld } from '../worldgen/build-world.js';

const KEPT = 2;

// Only the last two worlds are kept: each is some fifty megabytes.
export class WorldStore {
  constructor({ renderer, onReady, onError }) {
    Object.assign(this, { renderer, onReady, onError });
    this.made = new Map();
    this.current = null;
    this.wanted = null;
    this.progress = 0;
    this.isBuilding = false;
  }

  isReady(id) {
    return this.current?.id === id;
  }

  want(id) {
    this.wanted = id;
    if (this.isReady(id)) {
      return;
    }

    if (this.made.has(id)) {
      this.show(id);
    } else {
      this.build();
    }
  }

  // A player who flips through the maps wants only the last one, so nothing queues up.
  async build() {
    if (this.isBuilding) {
      return;
    }

    const id = this.wanted;
    this.isBuilding = true;
    this.progress = 0;

    try {
      const report = (share) => {
        this.progress = share;
      };
      this.keep(await buildWorld({ world: id, colors: WORLD_ART[id].palette, report }));
    } catch (error) {
      this.onError(error);
      return;
    } finally {
      this.isBuilding = false;
    }

    this.want(this.wanted);
  }

  keep(world) {
    this.made.set(world.id, { id: world.id, world, terrain: createTerrain(world.land) });
    const spare = [...this.made.keys()].filter((id) => id !== this.wanted);
    spare.slice(0, Math.max(0, this.made.size - KEPT)).forEach((id) => this.made.delete(id));
  }

  show(id) {
    this.current = this.made.get(id);
    this.renderer.setWorld(this.current.world, WORLD_ART[id]);
    this.onReady(this.current);
  }
}
