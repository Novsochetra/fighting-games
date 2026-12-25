import * as THREE from '../vendor/three/three.module.min.js';
import { GRAIN } from './grain.js';
import { Rng, clamp, lerp, smooth } from '../sim/core.js';
import {
  starsAround,
  starEnd,
  nebulaeAround,
  galaxiesAround,
  galaxyByKey,
  shapeAt,
  webAt,
  stretch,
  CELL,
} from '../sim/galaxy.js';
import { galaxyAt, historyOf, SHAPE } from '../sim/galaxy-history.js';
import { describeGalaxy } from '../sim/galaxy-words.js';
import { isAlone } from '../sim/star-fate.js';
import { seedFromText } from '../sim/core.js';
import { starColor } from './planet.js';
import { NOISE } from './glsl.js';
import { galaxyLooks } from './galaxy-looks.js';
import { OLD_STARS, PLANET_RING, tintInShader, YOUNG_STARS } from '../art/star-tints.js';

const V3 = THREE.Vector3,
  KIND = {
    sun: 0,
    orange: 0,
    dwarf: 0,
    giant: 1,
    twin: 2,
    gas: 0,
    pulsar: 3,
    hole: 4,
    red: 1,
    hyper: 1,
  };
const HAS_PLANETS = 10;
const TEMP = {
  dwarf: 3000,
  orange: 4500,
  giant: 14000,
  pulsar: 18000,
  hole: 3600,
  red: 3100,
  hyper: 21000,
};
const GIANT_MARK_SIZES = { red: 3.6, hyper: 3 };
const tone = (h, s, l) => {
  const c = new THREE.Color().setHSL(((h % 1) + 1) % 1, s, l, THREE.LinearSRGBColorSpace);

  return [c.r * c.r, c.g * c.g, c.b * c.b];
};
const glowing = (o) =>
  new THREE.ShaderMaterial({
    transparent: true,
    depthTest: false,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    ...o,
  });

export const REACH = 4;
const CLOSEST = 5;
const CLOSEST_TO_SHIP = 0.4;
const OUT_OF_THE_SHIP = 9;
const ARRIVED = 1.3;
const STEEPEST = 1.45;
export const SHIP = 'ship';
const MOST_GALAXIES = 700,
  MOST_GUESTS = 200;

const NEBULA = `precision highp float; precision highp int; varying vec2 vUv; varying vec3 vA; varying vec3 vB; varying vec4 vS; uniform float uTime,uK; ${NOISE}
float fbm(vec3 p,int s){ float a=.5,v=0.; for(int i=0;i<5;i++){ v+=a*noise3(p,s+i); p*=2.1; a*=.52; } return v; }
void main(){ int s=int(vS.x); float r=length(vUv); if(r>1.) discard; vec3 q=vec3(vUv*1.7,vS.x*.13+uTime*.006); q.xy+=vec2(fbm(q+2.,s),fbm(q+7.,s+9))*.95; float n=fbm(q,s+20),m=fbm(q*2.2,s+30),e=smoothstep(1.,.25,r+n*.55);
  float body,rim=pow(max(0.,1.-abs(m)*3.6),3.); vec3 c;
  if(vS.y>1.5){ float shell=exp(-pow((r+n*.13-.62)/.075,2.))+.5*exp(-pow((r+m*.2-.5)/.05,2.)); c=mix(vA,vB,smoothstep(.45,.75,r+m*.2))*(shell*1.5+rim*shell*1.6)+vec3(.7,.85,1.2)*exp(-r*r*500.)*2.; c+=vA*.08*smoothstep(.65,.1,r); gl_FragColor=vec4(c*uK*vS.z,1.); return; }
  body=smoothstep(-.12,.5,n+.12)*e; float dark=smoothstep(.03,.33,fbm(q*1.5-4.,s+40)); c=mix(vA,vB,smoothstep(-.2,.25,m))*(body*body*.75+rim*body*.7)+vec3(1.,.88,.75)*pow(body,4.)*(.35+rim)*.55; if(vS.y>.5) c=mix(c,vec3(.45,.62,1.)*(body*.55+rim*body*.5),.55); c*=1.-.82*dark*(1.-rim*.4); gl_FragColor=vec4(c*uK*vS.z*1.15,1.); }`;

const GALAXY = `precision highp float; precision highp int; varying vec2 vUv; varying vec4 vG; varying vec4 vH; varying vec3 vW; varying vec3 vCl; varying float vL; uniform float uTime; ${NOISE}
void main(){ float r=length(vUv); if(r>1.) discard; float a=atan(vUv.y,vUv.x),t=vG.x,n=noise3(vec3(vUv*7.,vH.z),int(vH.z))*.5+noise3(vec3(vUv*17.,vH.z),int(vH.z)+1)*.35,arm=0.,b=exp(-r*r/.012),d=exp(-r*3.4)*smoothstep(1.,.7,r); vec3 c;
  if(t<.5) arm=pow(.5+.5*cos(vG.y*(a-vG.z*log(r+.12))),2.2); else if(t<1.5){ float bar=smoothstep(.1,.0,abs(vUv.y))*smoothstep(.44,.3,abs(vUv.x)); b=max(b,bar*.6); arm=pow(.5+.5*cos(2.*(a-sign(vG.z)*2.6*log(max(r,.36)/.36))),3.)*smoothstep(.26,.42,r); } else if(t<2.5){ b=exp(-r*6.5)*1.5+exp(-r*3.4)*.35; d=0.; b*=smoothstep(1.,.5,r); } else if(t<3.5){ arm=exp(-pow((r-.66)/.1,2.)); d=arm*.42+.03; b*=.8; } else { arm=clamp(noise3(vec3(vUv.x*2.6,.5,vUv.y*2.6),int(vH.z))*2.2+.35,0.,1.); d=arm*smoothstep(.95,.25,r)*.35; b*=.12; }
  float clump=clamp(noise3(vec3(vUv*3.1,vH.z*.7),int(vH.z)+5)*2.2+.4,0.,1.),order=vG.w; arm=mix(clump,arm,order); d=mix(exp(-r*2.4)*smoothstep(1.,.4,r)*(.2+clump),d,order); b*=mix(.5,1.,order);
  c=vW*b*1.5+mix(vW*.6,vCl,smoothstep(.05,.4,r))*d*(.12+1.35*arm)*(1.+n*1.5); c+=vec3(1.,.3,.5)*d*pow(arm,3.)*smoothstep(.25,.6,n)*.9; c+=vec3(.7,.85,1.3)*(exp(-r*r*900.)*7.+exp(-r*r*60.)*.6)*vH.y;
  c*=1.+1.6*(1.-order); gl_FragColor=vec4(c*vL,1.); }`;

export class Chart {
  constructor() {
    this.scene = new THREE.Scene();
    this.deep = new THREE.Scene();
    this.center = new V3();
    this.goal = new V3();
    this.dist = 26;
    this.want = 26;
    this.yaw = 0.7;
    this.pitch = 0.5;
    this.stars = [];
    this.clouds = [];
    this.galaxies = [];
    this.level = 'stars';
    this.reach = REACH;
    this.isFollowing = false;
    this.far = { center: new V3(), goal: new V3(), dist: 24, want: 24 };
    this.u = {
      uScale: { value: 600 },
      uGrain: GRAIN,
      uTime: { value: 0 },
      uNow: { value: 1000 },
      uK: { value: 1 },
      uDeep: { value: 0 },
      uRich: { value: 0 },
      uSkip: { value: new V3(1e6, 0, 0) },
    };
    this.jobs = {};
    this.histories = new WeakMap();
    this.points = new THREE.Points(
      new THREE.BufferGeometry(),
      glowing({
        uniforms: this.u,
        vertexShader:
          'uniform float uScale,uGrain,uTime,uNow,uK,uDeep,uRich; uniform vec3 uSkip; attribute vec3 aC; attribute vec4 aS; varying vec3 vC; varying float vD; varying float vN; varying float vK; varying float vRing; void main(){ float age=uNow-aS.y,left=aS.z-uNow,kind=mod(aS.w,10.); vK=age>=0.?kind:0.; vRing=age>=0.&&left>0.&&kind<3.5?step(9.5,aS.w)*mix(1.,uRich,step(.5,uDeep)):0.; vN=smoothstep(-260.,-180.,age)*(1.-step(0.,age)); float young=step(0.,age)*exp(-max(age,0.)/160.),dead=step(left,0.); vec4 v=modelViewMatrix*vec4(position,1.); float d=-v.z; vD=(uDeep>.5?max(smoothstep(29.,20.,d),uRich*smoothstep(62.,30.,d)):smoothstep(96.,34.,d))*uK; vC=mix(aC*(.9+.1*sin(uTime*2.+position.x*7.))+vec3(.35,.75,1.2)*young,vec3(.2,.27,.42),dead); if(kind>2.5&&kind<3.5) vC*=.6+.8*pow(.5+.5*sin(uTime*7.+position.x),6.); if(age<0.) vC=mix(vec3(.9,.25,.5),vec3(1.4,.8,.6),smoothstep(-90.,0.,age))*vN; vC*=step(-260.,age); float sz=aS.x*(1.+1.6*young+2.2*vN*(1.-.6*uDeep*uRich))*(1.-.6*dead); if(uDeep>.5) sz*=max(mix(.2,.065,smoothstep(.6,2.4,d)),uRich*1.25*d/(d+14.)); gl_PointSize=clamp(sz*uScale/d,3.*uGrain,uScale*.3); gl_Position=projectionMatrix*v; if(age<-260.||distance(position,uSkip)<.001) gl_Position=vec4(2.,2.,2.,1.); }',
        fragmentShader: `precision highp float; varying vec3 vC; varying float vD; varying float vN; varying float vK; varying float vRing; void main(){ vec2 p=gl_PointCoord*2.-1.; float r=length(p); if(r>1.) discard; vec2 tilted=vec2(p.x*.94+p.y*.34,(p.y*.94-p.x*.34)*2.7); vec3 ring=${tintInShader(PLANET_RING)}*exp(-pow((length(tilted)-.86)/.055,2.))*.5*vRing*vD; if(vN>.001){ gl_FragColor=vec4(vC*pow(1.-r,1.6)*.8*vD,1.); return; } if(vK>3.5){ float disk=exp(-pow((length(p*vec2(1.,2.6))-.62)/.13,2.))+.6*exp(-pow((r-.36)/.05,2.)); gl_FragColor=vec4(vec3(1.6,.75,.3)*disk*step(.25,r)*vD,1.); return; } if(vK>1.5&&vK<2.5){ float a=length(p-vec2(.2,.06)),b=length(p+vec2(.22,.05)); gl_FragColor=vec4((vC*(.02/(a*a+.012)+.012/(b*b+.012))*smoothstep(1.,.3,r)+vec3(1.4)*(smoothstep(.13,.08,a)+smoothstep(.1,.06,b)))*vD+ring,1.); return; } float core=smoothstep(.2,.12,r); float a=.05/(r*r+.03)*smoothstep(1.,.25,r); if(vK>2.5||(vK>.5&&vK<1.5)) a+=.035*smoothstep(1.,0.,r)*(exp(-abs(p.x)*22.)+exp(-abs(p.y)*22.))*(vK>2.5?9.:5.); gl_FragColor=vec4((vC*a*.55+mix(vC,vec3(1.),vK>.5&&vK<1.5?.12:.5)*core*1.8)*vD+ring,1.); }`,
      }),
    );
    this.points.frustumCulled = false;
    this.points.renderOrder = 3;
    this.scene.add(this.points);
    this.path = new THREE.Line(
      new THREE.BufferGeometry(),
      new THREE.LineBasicMaterial({
        color: new THREE.Color(1.1, 0.45, 0.25),
        transparent: true,
        opacity: 0.9,
        depthTest: false,
      }),
    );
    this.path.frustumCulled = false;
    this.path.renderOrder = 4;
    this.scene.add(this.path);
    const quad = new THREE.PlaneGeometry(2, 2),
      inst = (n, list) => {
        const g = new THREE.InstancedBufferGeometry();
        g.index = quad.index;
        g.setAttribute('position', quad.attributes.position);
        g.setAttribute('uv', quad.attributes.uv);
        for (const [k, s] of list) {
          g.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(n * s), s));
        }

        g.instanceCount = 0;

        return g;
      };
    this.nu = { uTime: this.u.uTime, uK: { value: 1 }, uDeep: this.u.uDeep };
    this.neb = new THREE.Mesh(
      inst(40, [
        ['iP', 4],
        ['iA', 3],
        ['iB', 3],
        ['iS', 4],
      ]),
      glowing({
        uniforms: this.nu,
        vertexShader:
          'uniform float uDeep; attribute vec4 iP; attribute vec3 iA; attribute vec3 iB; attribute vec4 iS; varying vec2 vUv; varying vec3 vA; varying vec3 vB; varying vec4 vS; void main(){ vUv=position.xy; vA=iA; vB=iB; vS=iS; vec4 c=modelViewMatrix*vec4(iP.xyz,1.); float an=iS.w; vec2 q=mat2(cos(an),sin(an),-sin(an),cos(an))*position.xy; vS.z=smoothstep(iP.w*.15,iP.w*1.3,-c.z)*(1.-uDeep*smoothstep(62.,96.,-c.z)); gl_Position=projectionMatrix*(c+vec4(q*iP.w,0.,0.)); if(vS.z<.01) gl_Position=vec4(2.,2.,2.,1.); }',
        fragmentShader: NEBULA,
      }),
    );
    this.neb.frustumCulled = false;
    this.neb.renderOrder = 1;
    this.scene.add(this.neb);
    this.cu = {
      uScale: this.u.uScale,
      uK: { value: 0 },
      uTime: this.u.uTime,
      uOrder: { value: 1 },
      uBlue: { value: 0.3 },
      uR: { value: 300 },
      uOld: { value: OLD_STARS },
      uYoung: { value: YOUNG_STARS },
    };
    this.cloud = new THREE.Points(
      new THREE.BufferGeometry(),
      glowing({
        uniforms: this.cu,
        vertexShader:
          'uniform float uScale,uK,uOrder,uBlue,uR; uniform vec3 uOld,uYoung; attribute vec3 aC; attribute float aP; varying vec3 vC; void main(){ vec3 placed=position; float late=1.-uOrder,far=length(placed.xz)/uR,an=late*(2.4+1.6/(far+.3)); placed.xz=mat2(cos(an),sin(an),-sin(an),cos(an))*placed.xz*(1.+late*(fract(aP*91.7)*1.6-.3)); placed.y=placed.y*(1.+late*6.)+late*uR*.22*(fract(aP*37.3)-.5); vec4 v=modelViewMatrix*vec4(placed,1.); float d=max(1.,-v.z),s=aP*uScale/d; gl_PointSize=clamp(s,1.2,uScale*.2); vC=aC*mix(uOld,uYoung,uBlue)*uK*min(1.,s*.9)*smoothstep(3.,40.,d)*(aP>6.?.09:1.); gl_Position=projectionMatrix*v; }',
        fragmentShader:
          'precision highp float; varying vec3 vC; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; gl_FragColor=vec4(vC*pow(1.-r,1.7),1.); }',
      }),
    );
    this.cloud.frustumCulled = false;
    this.cloud.renderOrder = 2;
    this.scene.add(this.cloud);
    this.guest = new THREE.Points(this.cloud.geometry, this.cloud.material);
    this.guest.frustumCulled = false;
    this.guest.renderOrder = 2;
    this.guest.visible = false;
    this.cloud.add(this.guest);
    this.gu = { uTime: this.u.uTime, uK: { value: 1 }, uOwn: { value: 1 } };
    this.webu = { uScale: this.u.uScale, uNow: this.u.uNow, uK: { value: 1 } };
    this.gal = new THREE.Mesh(
      inst(MOST_GALAXIES + MOST_GUESTS, [
        ['iP', 4],
        ['iN', 4],
        ['iG', 4],
        ['iH', 4],
        ['iW', 3],
        ['iC', 3],
      ]),
      glowing({
        uniforms: this.gu,
        vertexShader:
          'uniform float uTime,uK,uOwn; attribute vec4 iP; attribute vec4 iN; attribute vec4 iG; attribute vec4 iH; attribute vec3 iW; attribute vec3 iC; varying vec2 vUv; varying vec4 vG; varying vec4 vH; varying vec3 vW; varying vec3 vCl; varying float vL; void main(){ vUv=position.xy; vG=iG; vH=iH; vW=iW; vCl=iC; vL=iH.x; vec4 c=modelViewMatrix*vec4(iP.xyz,1.); vec2 q=position.xy*iP.w; vec4 v; if(iG.x>1.5&&iG.x<2.5) v=c+vec4(q,0.,0.); else { vec3 n=normalize(iN.xyz),x=normalize(cross(n,vec3(.3,.2,.93))),y=cross(n,x); float a=iN.w+uTime*.01*sign(iG.z); vec2 k=mat2(cos(a),sin(a),-sin(a),cos(a))*q; v=modelViewMatrix*vec4(iP.xyz+x*k.x+y*k.y,1.); } vL*=smoothstep(120.,45.,-c.z)*smoothstep(.4,2.2,-c.z)*(iH.w>.5?uOwn:uK); gl_Position=projectionMatrix*v; if(vL<.002) gl_Position=vec4(2.,2.,2.,1.); }',
        fragmentShader: GALAXY,
      }),
    );
    this.gal.frustumCulled = false;
    this.gal.renderOrder = 2;
    this.deep.add(this.gal);
    this.web = new THREE.Points(
      new THREE.BufferGeometry(),
      glowing({
        uniforms: this.webu,
        vertexShader:
          'uniform float uScale,uNow,uK; attribute vec4 aW; varying vec3 vC; void main(){ vec4 v=modelViewMatrix*vec4(position,1.); float d=max(.5,-v.z),s=aW.x*uScale/d; gl_PointSize=clamp(s,1.,uScale*.14); vC=mix(vec3(.16,.22,.55),vec3(.55,.24,.5),aW.y)*aW.z*smoothstep(115.,30.,d)*smoothstep(.5,5.,d)*min(1.,s)*(1.15-.35*smoothstep(1000.,9000.,uNow))*uK; gl_Position=projectionMatrix*v; }',
        fragmentShader:
          'precision highp float; varying vec3 vC; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; gl_FragColor=vec4(vC*pow(1.-r,1.5),1.); }',
      }),
    );
    this.web.frustumCulled = false;
    this.web.renderOrder = 1;
    this.deep.add(this.web);
    const n = 1100,
      a = new Float32Array(n * 6),
      b = new Float32Array(n * 4);
    for (let i = 0; i < n; i++) {
      const t = Math.random() * 6.283,
        r = 1.2 + 22 * Math.random() ** 0.8,
        z = Math.random(),
        k = Math.random();
      a.set([Math.cos(t) * r, Math.sin(t) * r, z, Math.cos(t) * r, Math.sin(t) * r, z], i * 6);
      b.set([0, k, 1, k], i * 4);
    }

    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(a, 3));
    g.setAttribute('aE', new THREE.BufferAttribute(b, 2));
    this.wu = {
      uK: { value: 1 },
      uGo: { value: 0 },
      uLong: { value: 0 },
      uA: { value: new V3(0.6, 0.75, 1) },
      uB: { value: new V3(1, 0.62, 0.4) },
    };
    this.warp = new THREE.Scene();
    const lines = new THREE.LineSegments(
      g,
      glowing({
        uniforms: this.wu,
        vertexShader:
          'uniform float uGo,uLong,uK; uniform vec3 uA,uB; attribute vec2 aE; varying vec4 vC; void main(){ float z=-140.+mod(position.z*140.+uGo,140.); vec3 p=vec3(position.xy,z-aE.x*(.4+uLong*26.)); vC=vec4(mix(uA,uB,step(.62,aE.y)),(1.-aE.x)*smoothstep(-140.,-90.,z)*1.5*uK); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }',
        fragmentShader:
          'precision highp float; varying vec4 vC; void main(){ gl_FragColor=vec4(vC.rgb*vC.a,1.); }',
      }),
    );
    lines.frustumCulled = false;
    this.warp.add(lines);
    this.lines = lines;
  }

  open(cfg, here) {
    this.cfg = cfg;
    this.here = here;
    this.level = 'stars';
    this.enter(galaxyByKey(cfg, here.g), here);
    this.sel = here;
    this.dist = this.isShipOut ? this.nearest : 7;
    this.want = this.isShipOut ? OUT_OF_THE_SHIP : 26;
    this.isFollowing = this.isShipOut;
    this.trace();
    this.work(1e9);
  }

  get isShipOut() {
    return this.here.id === SHIP;
  }

  get nearest() {
    return this.isShipOut ? CLOSEST_TO_SHIP : CLOSEST;
  }

  get scale() {
    return this.level === 'universe' ? this.far.dist : this.dist;
  }

  heading(into) {
    return into
      .set(
        Math.cos(this.pitch) * Math.cos(this.yaw),
        Math.sin(this.pitch),
        Math.cos(this.pitch) * Math.sin(this.yaw),
      )
      .negate();
  }

  turn(aside, tilt) {
    this.yaw += aside;
    this.pitch = clamp(this.pitch + tilt, -STEEPEST, STEEPEST);
  }

  face(quat) {
    const ahead = new V3(0, 0, -1).applyQuaternion(quat);
    this.pitch = clamp(Math.asin(clamp(-ahead.y, -1, 1)), -STEEPEST, STEEPEST);
    this.yaw = Math.atan2(-ahead.z, -ahead.x);
  }

  follow(at, farAt) {
    this.goal.copy(at);
    this.farShip = farAt;
  }

  settle(galaxy) {
    this.g = this.gsel = galaxy;
    this.key = '';
    this.sel = this.here;
    this.goal.copy(this.here);
    this.center.copy(this.goal);
    this.trace();
  }

  leaveGalaxy() {
    this.setLevel('universe');
    this.isFollowing = true;
  }

  goToHere() {
    if (this.here.g !== this.g.key) {
      this.enter(galaxyByKey(this.cfg, this.here.g), this.here);
    }

    this.level = 'stars';
    this.select(this.here);
    this.want = this.nearest;
  }

  get isComingToHere() {
    return this.level === 'stars' && this.sel?.id === this.here.id && this.want === this.nearest;
  }

  get isAtHere() {
    return this.isComingToHere && this.dist < this.nearest * ARRIVED;
  }

  work(ms) {
    const stop = performance.now() + ms;
    for (const k in this.jobs) {
      while (performance.now() < stop) {
        if (this.jobs[k].next().done) {
          delete this.jobs[k];
          break;
        }
      }
    }
  }

  enter(g, at) {
    this.reach = REACH;
    this.g = g;
    this.gsel = g;
    this.key = '';
    this.goal.set(at.x, at.y, at.z);
    this.center.copy(this.goal);
    this.refill();
    this.build();
    if (!this.sel || this.sel.g !== g.key) {
      this.sel = this.closest();
    }

    this.trace();
  }

  closest(p = this.goal, now = this.u.uNow.value) {
    let b = null,
      bd = 1e9;
    for (const s of this.stars) {
      if (now < s.born - 260 || now > starEnd(s)) {
        continue;
      }

      const d = Math.hypot(s.x - p.x, s.y - p.y, s.z - p.z);
      if (d < bd) {
        bd = d;
        b = s;
      }
    }

    return b || this.stars[0] || this.here;
  }

  refill() {
    const now = this.u.uNow.value,
      key = `${[this.goal.x, this.goal.y / 0.6, this.goal.z]
        .map((v) => Math.floor(v / CELL))
        .join()}|${Math.floor(now / 130)}|${this.reach}`;
    if (key === this.key) {
      return;
    }

    this.key = key;
    this.stars = starsAround(this.cfg, this.g, this.goal, now, this.reach);
    if (
      !this.isShipOut &&
      this.here.g === this.g.key &&
      !this.stars.some((q) => q.id === this.here.id)
    ) {
      this.stars.push(this.here);
    }

    if (this.sel && this.sel.id !== SHIP && this.sel.g === this.g.key) {
      const same = this.stars.find((q) => q.id === this.sel.id);
      this.sel = same || this.closest(this.sel);
      if (!same) {
        this.stale = true;
      }
    }

    this.clouds = nebulaeAround(this.g, this.goal, 3)
      .sort(
        (a, b) =>
          Math.hypot(a.x - this.goal.x, a.z - this.goal.z) -
          Math.hypot(b.x - this.goal.x, b.z - this.goal.z),
      )
      .slice(0, 40);
    const n = this.stars.length,
      p = new Float32Array(n * 3),
      c = new Float32Array(n * 3),
      s = new Float32Array(n * 4),
      g = new THREE.BufferGeometry();
    this.stars.forEach((q, i) => {
      const k = starColor(TEMP[q.kind] || 5778 * Math.pow(q.mass, 0.75)),
        w =
          GIANT_MARK_SIZES[q.kind] ??
          (q.kind === 'giant'
            ? 1.7
            : q.kind === 'dwarf'
              ? 0.62
              : q.kind === 'hole'
                ? 1.5
                : q.kind === 'pulsar'
                  ? 0.9
                  : q.kind === 'twin'
                    ? 1.25
                    : 0.7 + 0.35 * q.mass);
      p.set([q.x, q.y, q.z], i * 3);
      c.set([k.x, k.y, k.z], i * 3);
      s.set([w, q.born, starEnd(q), KIND[q.kind] + (isAlone(q) ? 0 : HAS_PLANETS)], i * 4);
    });
    g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    g.setAttribute('aC', new THREE.BufferAttribute(c, 3));
    g.setAttribute('aS', new THREE.BufferAttribute(s, 4));
    this.points.geometry.dispose();
    this.points.geometry = g;
    const N = this.neb.geometry,
      A = N.attributes;
    this.clouds.forEach((q, i) => {
      A.iP.array.set([q.x, q.y, q.z, q.size], i * 4);
      A.iA.array.set(tone(q.hue, 0.85, 0.66), i * 3);
      A.iB.array.set(tone(q.hue2, 0.8, 0.64), i * 3);
      A.iS.array.set([q.seed, q.kind, 1, q.seed % 6.28], i * 4);
    });
    N.instanceCount = this.clouds.length;
    for (const k of ['iP', 'iA', 'iB', 'iS']) {
      A[k].needsUpdate = true;
    }
  }

  stateOf(galaxy) {
    if (!this.histories.has(galaxy)) {
      this.histories.set(galaxy, historyOf(galaxy));
    }

    return galaxyAt(galaxy, this.u.uNow.value, this.histories.get(galaxy));
  }

  glow({ light, size }) {
    return (0.3 + 0.7 * light) * size ** 2;
  }

  grow() {
    const state = this.stateOf(this.g);

    this.cu.uOrder.value = state.order;
    this.cu.uBlue.value = state.blue;
    this.cu.uR.value = this.g.R;
    this.cloud.scale.setScalar(state.size);

    this.placeGuest(state.guest);
    this.build();

    return state;
  }

  placeGuest(guest) {
    this.guest.visible = Boolean(guest);
    if (!guest) {
      return;
    }

    const { angle, size } = guest;
    const away = guest.away * this.g.R;

    this.guest.position.set(Math.cos(angle) * away, away * 0.18, Math.sin(angle) * away);
    this.guest.rotation.set(0.7, angle, 0.4);
    this.guest.scale.setScalar(size);
  }

  build() {
    const { type } = this.stateOf(this.g),
      key = `${this.g.key}|${this.g.seed}|${type}`;
    if (this.making === key) {
      return;
    }

    this.making = key;
    if (this.built !== this.g.key) {
      this.built = '';
    }

    this.jobs.cloud = this.scatter({ ...this.g, type, thick: this.thicknessAs(type) });
  }

  thicknessAs(type) {
    if (type === this.g.type) {
      return this.g.thick;
    }

    return type === SHAPE.round ? 0.7 : 0.05;
  }

  get galaxyInView() {
    if (this.level === 'stars') {
      return null;
    }

    return this.level === 'universe' ? this.gsel : this.g;
  }

  *scatter(G) {
    const r = new Rng(G.seed, 9),
      N = 62000,
      FOG = 5200,
      p = new Float32Array((N + FOG) * 3),
      c = new Float32Array((N + FOG) * 3),
      s = new Float32Array(N + FOG),
      warm = tone(G.warm, 0.7, 0.82),
      cool = tone(G.cool, 0.55, 0.78),
      pink = tone(0.95, 0.85, 0.66);
    let i = 0,
      tries = 0;
    while (i < N + FOG && tries++ < 1.6e6) {
      if (tries % 1500 === 0) {
        yield;
      }

      const fog = i >= N,
        a = r.next() * 6.28319,
        q = G.R * (r.next() < 0.3 ? 0.34 * r.next() ** 0.8 : Math.sqrt(r.next()) * 1.02),
        x = Math.cos(a) * q,
        z = Math.sin(a) * q,
        h = shapeAt(G, x, z),
        y =
          G.R *
          (r.gauss() *
            (G.type === 2
              ? 0.24 * G.thick * (1 - h.r * 0.5) + 0.02
              : lerp(0.075 * Math.exp(-h.r * 9), G.thick * 0.35, smooth(0.08, 0.25, h.r))));
      const d = h.bulge * (G.type === 2 ? 1.6 : 1.1) + h.disk * (0.14 + 1.8 * h.arm) + 0.004;
      if (r.next() > d * (fog ? 0.9 : 1.15)) {
        continue;
      }

      p.set([x, y, z], i * 3);
      const mixW = clamp(h.bulge * 2.2 + (1 - h.arm) * 0.35),
        col = r.next() < 0.07 * h.arm && !fog ? pink : null,
        k = fog ? 0.55 : 0.35 + 0.9 * r.next() ** 4;
      for (let j = 0; j < 3; j++) {
        c[i * 3 + j] = (col ? col[j] : lerp(cool[j], warm[j], mixW)) * k;
      }

      s[i] = fog ? G.R * 0.045 * (0.6 + r.next()) + 6.1 : 0.55 + 1.1 * r.next() ** 5;
      i++;
    }

    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(p.slice(0, i * 3), 3));
    g.setAttribute('aC', new THREE.BufferAttribute(c.slice(0, i * 3), 3));
    g.setAttribute('aP', new THREE.BufferAttribute(s.slice(0, i), 1));
    this.cloud.geometry.dispose();
    this.cloud.geometry = this.guest.geometry = g;
    this.built = G.key;
  }

  gpos(g) {
    return new V3(g.x, g.y, g.z).multiplyScalar(stretch(this.u.uNow.value));
  }

  fill(force) {
    const F = this.far,
      st = stretch(this.u.uNow.value),
      at = F.goal.clone().multiplyScalar(1 / st),
      key = `${[at.x, at.y, at.z].map((v) => Math.round(v / 11)).join() + this.cfg.seed}|${this.g.key}`,
      move = Math.abs(st - (this.st || 0)) > 0.004,
      timeStep = Math.floor(this.u.uNow.value / 8);
    if (key === this.gkey && !move && !force && timeStep === this.drawnTimeStep) {
      return;
    }

    if (key !== this.gkey) {
      this.galaxies = galaxiesAround(this.cfg, at, 4).slice(0, MOST_GALAXIES);
      this.gkey = key;
      if (!this.threads || this.webSeed !== this.cfg.seed || at.distanceTo(this.webAt) > 26) {
        this.webSeed = this.cfg.seed;
        this.webAt = at.clone();
        this.threads = this.threads || [];
        this.jobs.web = this.weave(at.clone());
      }
    }

    this.drawnTimeStep = timeStep;
    this.place(st);
    this.st = st;
    this.web.scale.setScalar(st);
  }

  place(spread) {
    const { geometry } = this.gal;
    const looks = galaxyLooks(this.galaxies, {
      stateOf: (galaxy) => this.stateOf(galaxy),
      spread,
      ownKey: this.g.key,
      mostGuests: MOST_GUESTS,
    });

    looks.forEach((look, i) => this.placeOne(geometry.attributes, look, i));
    geometry.instanceCount = looks.length;

    for (const name of ['iP', 'iN', 'iG', 'iH', 'iW', 'iC']) {
      geometry.attributes[name].needsUpdate = true;
    }
  }

  placeOne({ iP, iN, iG, iH, iW, iC }, look, i) {
    iP.array.set([...look.at, look.size], i * 4);
    iN.array.set([...look.n, look.seed % 6.28], i * 4);
    iG.array.set([look.type, look.arms, look.twist, look.order], i * 4);
    iH.array.set([look.light, look.quasar, look.seed % 997, look.own ? 1 : 0], i * 4);
    iW.array.set(tone(look.warm, 0.8, 0.8), i * 3);
    iC.array.set(tone(look.cool, 0.35 + 0.45 * look.blue, 0.74), i * 3);
  }

  *weave(at) {
    const base = seedFromText(this.cfg.seed),
      r = new Rng(base, 5),
      list = [];
    for (let t = 0; t < 170000 && list.length < 24000; t++) {
      if (t % 600 === 0) {
        yield;
      }

      const x = at.x + r.range(-52, 52),
        y = at.y + r.range(-52, 52),
        z = at.z + r.range(-52, 52),
        w = webAt(base, x, y, z);
      if (r.next() < w * w * 1.6) {
        list.push([x, y, z, w, r.next()]);
      }
    }

    this.threads = list;
    this.showThreads();
  }

  showThreads() {
    const T = this.threads,
      p = new Float32Array(T.length * 3),
      w = new Float32Array(T.length * 4);
    T.forEach((q, i) => {
      p.set([q[0], q[1], q[2]], i * 3);
      w.set([0.22 + 0.95 * q[4] ** 3, q[3] * q[4], 0.07 + 0.16 * q[3] ** 2, 0], i * 4);
    });
    const b = new THREE.BufferGeometry();
    b.setAttribute('position', new THREE.BufferAttribute(p, 3));
    b.setAttribute('aW', new THREE.BufferAttribute(w, 4));
    this.web.geometry.dispose();
    this.web.geometry = b;
  }

  setLevel(name) {
    if (name === this.level) {
      return;
    }

    const F = this.far;
    this.isFollowing = false;
    if (name === 'universe') {
      this.gsel = this.g;
      F.goal.copy(this.gpos(this.g));
      F.center.copy(F.goal);
      F.dist = 2.5;
      F.want = 26;
      this.fill(true);
    } else if (this.level === 'universe') {
      const g = this.gsel;
      if (g.key !== this.g.key) {
        this.sel = null;
        const r = g.type === 2 ? 0.3 : 0.5,
          a =
            g.type === 1
              ? Math.sign(g.twist) * 2.6 * Math.log(r / 0.36)
              : g.twist * Math.log(r + 0.12);
        this.enter(
          g,
          g.key === this.here.g
            ? this.here
            : { x: Math.cos(a) * r * g.R, y: 0, z: Math.sin(a) * r * g.R },
        );
      }

      this.dist = this.g.R * 3.4;
      this.want = name === 'galaxy' ? this.g.R * 1.9 : 28;
    } else {
      this.want = name === 'galaxy' ? this.g.R * 1.9 : 28;
    }

    this.level = name;
  }

  get isCloseToHere() {
    const { here, goal } = this;

    return (
      this.level === 'stars' &&
      this.want <= this.nearest &&
      here.g === this.g.key &&
      Math.hypot(here.x - goal.x, here.y - goal.y, here.z - goal.z) < 1
    );
  }

  zoom(k) {
    this.isFollowing &&= k < 1;
    if (this.level === 'universe') {
      const F = this.far;
      F.want *= k;
      if (F.want < 4.2 && k < 1) {
        this.setLevel('galaxy');
      }

      F.want = clamp(F.want, 4, 78);
      return;
    }

    this.want *= k;
    if (this.want > this.g.R * 3.3 && k > 1) {
      this.setLevel('universe');
      return;
    }

    this.want = clamp(this.want, this.nearest, this.g.R * 3.3);
    this.level = this.want > 95 ? 'galaxy' : 'stars';
  }

  select(star) {
    this.isFollowing = false;
    this.sel = star;
    this.goal.set(star.x, star.y, star.z);
    this.refill();
    this.trace();
  }

  dive(p) {
    this.goal.copy(p);
    this.goal.y = 0;
    this.refill();
    this.level = 'stars';
    this.want = 28;
    const s = this.closest();
    if (s) {
      this.select(s);
    }
  }

  selectGalaxy(g) {
    this.isFollowing = false;
    this.gsel = g;
    this.far.goal.copy(this.gpos(g));
    this.fill();
  }

  trace() {
    this.path.geometry.dispose();
    const ok = this.sel && this.sel.g === this.here.g && this.sel.id !== this.here.id;
    this.path.geometry = new THREE.BufferGeometry().setFromPoints(
      ok
        ? [
            new V3(this.here.x, this.here.y, this.here.z),
            new V3(this.sel.x, this.sel.y, this.sel.z),
          ]
        : [new V3(), new V3()],
    );
    this.path.visible = !!ok;
  }

  camera(dt, look) {
    this.yaw -= look.x * 0.005;
    this.pitch = clamp(this.pitch + look.y * 0.005, -STEEPEST, STEEPEST);
    const F = this.far,
      uni = this.level === 'universe',
      C = uni ? F : this;
    if (uni) {
      F.goal.copy(this.isFollowing ? this.farShip : this.gpos(this.gsel));
      this.fill();
    } else {
      if (this.level === 'stars') {
        this.refill();
        if (this.stale) {
          this.stale = false;
          this.trace();
        }
      }

      this.dist *= Math.pow(this.want / this.dist, clamp(dt * 3.2));
      this.center.lerp(
        this.goal
          .clone()
          .multiplyScalar(this.isFollowing ? 1 : 1 - smooth(110, this.g.R * 1.5, this.want)),
        clamp(dt * 3.4),
      );
    }

    if (uni) {
      F.dist *= Math.pow(F.want / F.dist, clamp(dt * 2.6));
      F.center.lerp(F.goal, clamp(dt * 3));
      this.yaw += this.isFollowing ? 0 : dt * 0.012;
    }

    const k = smooth(38, 130, this.dist);
    this.u.uK.value = 1 - k * 0.92;
    this.nu.uK.value = 1 - 0.75 * k;
    this.cu.uK.value = (0.05 + 0.95 * smooth(24, 130, this.dist)) * this.glow(this.grow());
    const pos = C.center.clone().addScaledVector(this.heading(new V3()), -C.dist);

    return {
      pos,
      quat: new THREE.Quaternion().setFromRotationMatrix(
        new THREE.Matrix4().lookAt(pos, C.center, new V3(0, 1, 0)),
      ),
    };
  }

  about(galaxy = this.gsel) {
    return describeGalaxy(this.stateOf(galaxy));
  }
}
