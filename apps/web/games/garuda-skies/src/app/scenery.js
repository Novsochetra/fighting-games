import { createAttract, createHangar } from '../scene/showcase.js';

const MAKERS = { attract: createAttract, hangar: createHangar };

export class Scenery {
  constructor(app) {
    Object.assign(this, { app, kind: null, show: null });
  }

  clear() {
    Object.assign(this, { kind: null, show: null });
  }

  set(kind) {
    const { flights, worlds, settings } = this.app;
    const make = MAKERS[kind];
    if (flights.now || !worlds.current || !make || this.kind === kind) {
      return;
    }

    const { world, terrain } = worlds.current;
    this.kind = kind;
    this.show = make({ world, terrain, look: settings.look });
  }

  renew(kind) {
    this.kind = null;
    this.set(MAKERS[kind] ? kind : 'attract');
  }

  spin(push) {
    this.show?.spin?.(push);
  }

  run(seconds) {
    const { show, app } = this;
    if (!show) {
      return;
    }

    show.update?.(seconds);
    show.session.update(seconds, show.command());
    const pose = show.pose({ isUpright: app.stage.area().isUpright });
    const lens = app.stage.lensFor(pose);
    const view = show.session.viewFor({ pose, lens, reflect: app.pacer.reflects });
    app.stage.renderer.draw(view);
  }
}
