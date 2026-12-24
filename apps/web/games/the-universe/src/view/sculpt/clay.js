import { CLOTH } from '../../art/model-colors.js';
import { Mesher } from '../mesher.js';
import { cross, dot, minus } from './vectors.js';

export const FINISH = { cloth: 0, paint: 1, stripe: 2, glass: 3, lamp: 4 };

const NO_BEND = () => 0;

export class Clay {
  constructor() {
    this.mesh = new Mesher();
    this.hold(0);
    this.paint('cloth');
  }

  hold(part, { side = 0, pivot = null, bend = NO_BEND } = {}) {
    this.part = part;
    this.side = side;
    this.bend = bend;
    this.mesh.pivot = pivot;
  }

  paint(finish, color = CLOTH) {
    this.finish = FINISH[finish];
    this.mesh.pen = color;
  }

  point({ at, out }) {
    return this.mesh.vert(at, out, [this.part, this.side, this.bend(at[1]), this.finish]);
  }

  tube(path, radii, sides = 8) {
    this.mesh.tag = [this.part, this.side, this.bend(path[0][1]), this.finish];
    this.mesh.tube(path, radii, sides);
  }

  // the drawing turns the light round on a face seen from behind, so each must face its normals
  face(one, two, three) {
    const { pos, nor } = this.mesh;
    const read = (list, i) => [list[i * 3], list[i * 3 + 1], list[i * 3 + 2]];
    const from = read(pos, one);
    const facing = cross(minus(read(pos, two), from), minus(read(pos, three), from));

    if (dot(facing, read(nor, one)) < 0) {
      this.mesh.idx.push(one, three, two);
      return;
    }

    this.mesh.idx.push(one, two, three);
  }

  quad(one, two, three, four) {
    this.face(one, two, three);
    this.face(one, three, four);
  }
}
