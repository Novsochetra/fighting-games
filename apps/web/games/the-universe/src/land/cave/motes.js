import * as THREE from '../../vendor/three/three.module.min.js';
import { Rng } from '../../sim/core.js';
import { GRAIN } from '../../view/grain.js';
import { CHANNELS } from './light-channels.js';
import { LIGHT_STEP } from './cave-shape.js';

const MOST = 520;

const VERTEX = `
precision highp float; uniform float uTime; uniform vec3 uCam; uniform float uPixels; uniform float uGrain; uniform vec3 uSkyCol; uniform float uBig; attribute vec4 aSeed; attribute vec4 aInner; varying vec3 vColor;
void main(){
  vec3 place=position+vec3(sin(uTime*.21+aSeed.x*40.),sin(uTime*.17+aSeed.y*40.),cos(uTime*.19+aSeed.z*40.))*1.7; float far=distance(place,uCam);
  float blink=pow(.5+.5*sin(uTime*(.4+aSeed.w)+aSeed.x*30.),2.); vColor=(aInner.yzw*2.2+uSkyCol*aInner.x*1.5)*blink*smoothstep(.5,2.5,far)*smoothstep(75.,40.,far);
  gl_Position=projectionMatrix*modelViewMatrix*vec4(place,1.); gl_PointSize=clamp(uPixels/uGrain*(.035+.05*aSeed.w)*uBig/far,1.,14.)*uGrain;
}`;

const FRAGMENT = `precision highp float; varying vec3 vColor; void main(){ float rim=length(gl_PointCoord-.5)*2.; gl_FragColor=vec4(vColor*pow(max(1.-rim,0.),2.),1.); }`;

function dustOf({ plan, lit }, grid) {
  const nodes = [];
  lit.index.forEach((node, id) => {
    if (node >= 0) {
      nodes.push({ node, id });
    }
  });

  const random = new Rng(plan.seed, 78);

  return Array.from({ length: Math.min(MOST, nodes.length) }, () => {
    const { node, id } = random.pick(nodes);
    const steps = [
      id % lit.side,
      Math.floor(id / lit.side) % lit.side,
      Math.floor(id / lit.side ** 2),
    ];
    const spot = steps.map((step) => (step - lit.half + random.next()) * LIGHT_STEP);

    return {
      at: grid.at(spot),
      seed: [random.next(), random.next(), random.next(), random.next()],
      inner: Array.from(lit.light.subarray(node * CHANNELS, node * CHANNELS + 4)),
    };
  });
}

export function motesOf(cave, grid, { uniforms, isBig }) {
  const dust = dustOf(cave, grid);
  const shape = new THREE.BufferGeometry();
  const list = (pick, size) => new THREE.Float32BufferAttribute(dust.flatMap(pick), size);
  shape.setAttribute(
    'position',
    list(({ at }) => at, 3),
  );
  shape.setAttribute(
    'aSeed',
    list(({ seed }) => seed, 4),
  );
  shape.setAttribute(
    'aInner',
    list(({ inner }) => inner, 4),
  );

  const motes = new THREE.Points(
    shape,
    new THREE.ShaderMaterial({
      uniforms: {
        uTime: uniforms.uTime,
        uCam: uniforms.uCam,
        uSkyCol: uniforms.uSkyCol,
        uPixels: uniforms.uPixels,
        uGrain: GRAIN,
        uBig: { value: isBig ? 1.7 : 1 },
      },
      vertexShader: VERTEX,
      fragmentShader: FRAGMENT,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    }),
  );
  motes.frustumCulled = false;
  motes.renderOrder = 41;

  return motes;
}
