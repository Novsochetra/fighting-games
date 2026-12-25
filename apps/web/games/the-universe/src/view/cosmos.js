import * as THREE from '../vendor/three/three.module.min.js';
import { Rng, clamp, lerp, smooth, hashInt } from '../sim/core.js';
import { BLUE_GIANT, tintInShader } from '../art/star-tints.js';
import { NOISE } from './glsl.js';
import { GRAIN } from './grain.js';
import { starColor } from './planet.js';

const GAS = 9000,
  STARS = 26000,
  SHARDS = 14000,
  DISK = 16000;
export const cosmicTime = { bang: 0, dark: 120, stars: 220, nova: 820, birth: 1000 };

const pointMat = (vertexShader, u, soft) =>
  new THREE.ShaderMaterial({
    uniforms: u,
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.AdditiveBlending,
    vertexShader,
    fragmentShader: `precision highp float; varying vec4 vC; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; float a=${soft ? 'pow(1.-r,2.2)' : 'exp(-r*r*5.)'}; gl_FragColor=vec4(vC.rgb*vC.a*a,1.); }`,
  });

export class Cosmos {
  constructor(seed, star) {
    this.veil = 1;
    this.group = new THREE.Group();
    const r = new Rng(seed, 606),
      u = (this.u = {
        uT: { value: 0 },
        uFade: { value: 1 },
        uScale: { value: 600 },
        uGrain: GRAIN,
        uSunC: { value: starColor(star.temp0) },
        uTime: { value: 0 },
        uDim: { value: 1 },
        uMany: { value: 0.5 },
        uNova: { value: 820 },
      });
    const hubs = [];
    for (let i = 0; i < 46; i++) {
      const d = r.dir(),
        k = 90 + 900 * Math.pow(r.next(), 0.7);
      hubs.push([d[0] * k, d[1] * k, d[2] * k]);
    }

    const make = (n, fill, mat, order) => {
      const a = new Float32Array(n * 3),
        b = new Float32Array(n * 4),
        c = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) {
        fill(i, a, b, c);
      }

      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(a, 3));
      g.setAttribute('aR', new THREE.BufferAttribute(b, 4));
      g.setAttribute('aHub', new THREE.BufferAttribute(c, 3));
      const m = new THREE.Points(g, mat);
      m.frustumCulled = false;
      m.renderOrder = order;
      this.group.add(m);

      return m;
    };
    const spot = (i, a, b, c, near) => {
      const d = r.dir(),
        k = near + 1100 * Math.cbrt(r.next());
      const x = d[0] * k,
        y = d[1] * k,
        z = d[2] * k;
      let best = 0,
        bd = 1e9;
      hubs.forEach((h, j) => {
        const q = (h[0] - x) ** 2 + (h[1] - y) ** 2 + (h[2] - z) ** 2;
        if (q < bd) {
          bd = q;
          best = j;
        }
      });
      a.set([x, y, z], i * 3);
      c.set(hubs[best], i * 3);
      b.set([r.next(), r.next(), r.next(), r.next()], i * 4);
    };
    this.gas = make(
      GAS,
      (i, a, b, c) => spot(i, a, b, c, 5),
      pointMat(
        `
      uniform float uT,uFade,uScale; attribute vec4 aR; attribute vec3 aHub; varying vec4 vC;
      void main(){ float g=uT<=0.?0.:pow(uT/220.,.55); vec3 p=position*min(g,1.+max(0.,uT-220.)*.0002);
        float pull=smoothstep(130.,560.,uT)*.72; p=mix(p,aHub+(position-aHub)*.12*(1.+aR.x),pull*(.5+.5*aR.y));
        float hot=exp(-uT/16.); vec3 c=mix(mix(vec3(.5,.10,.16),vec3(.13,.16,.42),aR.z),vec3(1.,.62,.3),exp(-uT/70.)); c=mix(c,vec3(1.,.96,.9),hot);
        float a=.11*hot+.035*exp(-uT/120.)+.05*smoothstep(130.,420.,uT); a*=1.-smoothstep(560.,1000.,uT)*.82; a*=smoothstep(0.,1.2,uT);
        vec4 v=modelViewMatrix*vec4(p,1.); float d=max(1.,-v.z); float s=(46.+70.*aR.w)*mix(.12,1.,smoothstep(0.,40.,uT)); gl_PointSize=min(s*uScale/d,uScale*.5); vC=vec4(c,a*uFade*smoothstep(4.,40.,d)); gl_Position=projectionMatrix*v; }`,
        u,
        true,
      ),
      1,
    );
    this.stars = make(
      STARS,
      (i, a, b, c) => spot(i, a, b, c, 60),
      pointMat(
        `
      uniform float uT,uScale,uGrain,uTime,uDim,uMany; attribute vec4 aR; attribute vec3 aHub; varying vec4 vC;
      void main(){ vec3 p=mix(position,aHub+(position-aHub)*(.16+.3*aR.y),step(.42,aR.x)*.82); float on=smoothstep(0.,60.,uT-(150.+aR.z*520.));
        float k=pow(aR.w,9.); vec3 c=mix(vec3(1.,.62,.38),vec3(.62,.76,1.),smoothstep(.2,.85,aR.y)); c=mix(c,vec3(1.),.35);
        vec4 v=modelViewMatrix*vec4(p,1.); float flash=1.+3.*exp(-pow((uT-(150.+aR.z*520.))/30.-1.,2.)*2.);
        gl_PointSize=clamp((1.5+k*3.4)*uScale/uGrain/600.*flash,1.3,5.)*uGrain; vC=vec4(c,on*(.35+1.5*k+.25*aR.y)*uDim*(.85+.15*sin(uTime*2.+aR.x*90.))); gl_Position=projectionMatrix*v; if(uT>985.&&aR.z>uMany) gl_Position=vec4(2.,2.,2.,1.); }`,
        u,
      ),
      2,
    );
    this.shards = make(
      SHARDS,
      (i, a, b, c) => {
        const d = r.dir(),
          k = 0.55 + 0.45 * Math.cbrt(r.next());
        a.set([d[0] * k, d[1] * k, d[2] * k], i * 3);
        b.set([r.next(), r.next(), r.next(), r.next()], i * 4);
        c.set(r.dir(), i * 3);
      },
      pointMat(
        `
      uniform float uT,uFade,uScale,uNova; attribute vec4 aR; attribute vec3 aHub; varying vec4 vC; ${NOISE.replace(/highp/g, '')}
      void main(){ float t=(uT-uNova); float g=t<=0.?0.:1.-exp(-t/26.); float n=noise3(normalize(position)*2.6,7)+.5*noise3(normalize(position)*6.,8);
        vec3 p=position*g*(52.+46.*n)*(.72+.5*aR.x); float fall=uNova>900.?0.:smoothstep(75.,175.,t)*(.55+.45*aR.y); float an=fall*7./(0.35+aR.x); vec3 q=vec3(p.x*cos(an)-p.z*sin(an),p.y*(1.-fall*.96),p.x*sin(an)+p.z*cos(an)); p=q*(1.-fall*.86);
        vec3 c=mix(vec3(1.,.38,.2),vec3(.25,.75,.95),smoothstep(-.25,.35,n)); c=mix(c,vec3(1.,.85,.95),aR.z*.4); c=mix(c,vec3(1.),exp(-max(t,0.)/9.));
        float a=step(0.,t)*(.011+.06*exp(-t/14.))*(1.-smoothstep(140.,200.,t)); vec4 v=modelViewMatrix*vec4(p,1.); gl_PointSize=clamp((1.2+7.*aR.w*aR.w)*uScale/max(1.,-v.z)*1.6,1.,uScale*.12); vC=vec4(c,a*uFade); gl_Position=projectionMatrix*v; }`,
        u,
        true,
      ),
      3,
    );
    const glow = (order, frag) => {
      const m = new THREE.Mesh(
        new THREE.PlaneGeometry(2, 2),
        new THREE.ShaderMaterial({
          uniforms: u,
          transparent: true,
          depthTest: false,
          depthWrite: false,
          blending: THREE.AdditiveBlending,
          vertexShader:
            'varying vec2 vUv; void main(){ vUv=uv*2.-1.; vec4 v=modelViewMatrix*vec4(0.,0.,0.,1.); float s=length(modelMatrix[0].xyz); gl_Position=projectionMatrix*(v+vec4(position.xy*s,0.,0.)); }',
          fragmentShader: frag,
        }),
      );
      m.frustumCulled = false;
      m.renderOrder = order;
      this.group.add(m);

      return m;
    };
    this.giant = glow(
      4,
      `precision highp float; varying vec2 vUv; uniform float uT,uTime; void main(){ float r=length(vUv); float grow=smoothstep(700.,780.,uT)*(1.-step(820.,uT)); float a=.018/(r*r+.004)*smoothstep(1.,.2,r); float ray=pow(abs(cos(atan(vUv.y,vUv.x)*2.)),60.)*smoothstep(.8,0.,r)*.35; float shake=1.+.12*sin(uTime*9.)*smoothstep(740.,820.,uT); gl_FragColor=vec4(mix(vec3(.55,.72,1.),vec3(1.,.42,.2),smoothstep(620.,800.,uT))*(a+ray)*grow*shake,1.); }`,
    );
    this.flash = glow(
      5,
      `precision highp float; varying vec2 vUv; uniform float uT; void main(){ float r=length(vUv); float b=(uT>0.?.55*exp(-uT/8.):0.)+(uT>820.?.5*exp(-(uT-820.)/5.):0.); float a=(.05/(r*r+.012)+.4*exp(-r*2.5))*smoothstep(1.,.3,r); gl_FragColor=vec4(vec3(1.,.95,.88)*a*b*1.6,1.); }`,
    );
    this.giant.scale.setScalar(30);
    this.flash.scale.setScalar(420);
  }

  update(t, time, pixels, inSystem, dim) {
    const u = this.u;
    if (this.dome) {
      const k = smooth(700, 985, t) * dim * 0.72;
      this.dome.visible = k > 0.002;
      this.dome.material.uniforms.uK.value = k;
    }

    u.uT.value = t;
    u.uTime.value = time;
    u.uScale.value = pixels;
    u.uDim.value = dim * this.veil;
    u.uFade.value = lerp(1, 0.35, inSystem) * lerp(dim, 1, 1 - inSystem) * this.veil;
    const late = this.death && t > this.death - 1;
    u.uNova.value = late ? this.death : 820;
    if (late) {
      u.uFade.value = 1.5;
    }

    this.shards.visible = late ? t < this.death + 215 : t > 818 && t < 1030;
    this.giant.visible = t > 700 && t < 822;
    this.flash.visible = t < 60 || (t > 818 && t < 900);
  }
}

const DOME = `precision highp float; precision highp int; varying vec3 vP; ${NOISE}
uniform int uSeed; uniform vec3 uCore; uniform vec3 uBandN; uniform vec4 uBand; uniform vec3 uWarm; uniform vec3 uCool; uniform vec3 uA; uniform vec3 uB; uniform float uClouds;
float fbm(vec3 p,int s){ float a=.5,v=0.; for(int i=0;i<6;i++){ v+=a*noise3(p,s+i); p*=2.07; a*=.52; } return v; }
void main(){ vec3 d=normalize(vP); vec3 c=vec3(0.);
  float b=dot(d,uBandN),wob=b+.09*fbm(d*2.2,uSeed+50),lane=exp(-wob*wob*uBand.y),toward=max(0.,dot(d,uCore)); float grain=.55+.9*fbm(d*5.,uSeed+60); float dust=smoothstep(-.05,.45,fbm(d*4.3+3.,uSeed+70)+.35*exp(-wob*wob*uBand.y*7.)-.12);
  vec3 bandC=mix(uCool,uWarm,smoothstep(.1,.95,toward)); c+=bandC*lane*max(0.,grain)*uBand.x*.16*(1.-.8*dust); c+=uWarm*(pow(toward,10.)*.32+pow(toward,60.)*.7)*uBand.z*(1.-.65*dust*exp(-wob*wob*uBand.y*3.));
  vec3 q=d*1.35+vec3(fbm(d*1.7,uSeed+1),fbm(d*1.7+9.,uSeed+2),fbm(d*1.7-7.,uSeed+3))*1.25; float n=fbm(q,uSeed+10),m=fbm(q*2.1+4.,uSeed+20); float body=smoothstep(.12-.5*uClouds,.62-.4*uClouds,n+.1);
  float rim=pow(max(0.,1.-abs(m)*3.4),3.),deep=smoothstep(.02,.34,fbm(q*1.6-3.,uSeed+30)); vec3 hue=mix(uA,uB,smoothstep(-.22,.26,m)); vec3 neb=hue*(.12+.42*body*body+rim*.34*body)+mix(uB,vec3(1.,.86,.7),.55)*pow(body,3.)*rim*.75; neb*=1.-.86*deep*(1.-.5*rim); c+=neb*body*uClouds*.5;
  for(int i=0;i<6;i++){ vec3 g=normalize(vec3(rnd(ivec3(i,1,0),uSeed)-.5,rnd(ivec3(i,2,0),uSeed)-.5,rnd(ivec3(i,3,0),uSeed)-.5)); if(dot(g,d)<.9) continue; vec3 x=normalize(cross(g,vec3(.3,.9,.2))),y=cross(g,x); float a=rnd(ivec3(i,4,0),uSeed)*6.28,z=.012+.05*pow(rnd(ivec3(i,5,0),uSeed),3.); vec2 o=vec2(dot(d,x),dot(d,y)); o=vec2(o.x*cos(a)-o.y*sin(a),o.x*sin(a)+o.y*cos(a))/z; o.y/=.25+.7*rnd(ivec3(i,6,0),uSeed); float r=length(o); if(r<1.5){ float arm=.55+.45*cos(2.*(atan(o.y,o.x)-3.*log(r+.15))); c+=mix(vec3(.55,.68,1.),vec3(1.,.8,.55),exp(-r*4.))*(exp(-r*6.)*1.1+exp(-r*2.6)*.5*arm)*smoothstep(1.5,.7,r); } }
  gl_FragColor=vec4(c,1.); }`;

export class Dome {
  constructor(renderer) {
    this.r = renderer;
    this.cubes = [0, 1].map(
      () =>
        new THREE.WebGLCubeRenderTarget(768, {
          type: THREE.HalfFloatType,
          generateMipmaps: false,
          minFilter: THREE.LinearFilter,
          magFilter: THREE.LinearFilter,
        }),
    );
    this.eyes = this.cubes.map((c) => new THREE.CubeCamera(0.1, 10, c));
    this.front = 0;
    this.face = 6;
    this.mix = 0;
    this.stars = 0.5;
    const v = () => ({ value: new THREE.Vector3() });
    this.u = {
      uSeed: { value: 0 },
      uCore: v(),
      uBandN: v(),
      uBand: { value: new THREE.Vector4() },
      uWarm: v(),
      uCool: v(),
      uA: v(),
      uB: v(),
      uClouds: { value: 0 },
    };
    this.room = new THREE.Scene();
    this.room.add(
      new THREE.Mesh(
        new THREE.BoxGeometry(2, 2, 2),
        new THREE.ShaderMaterial({
          side: THREE.BackSide,
          depthTest: false,
          depthWrite: false,
          vertexShader:
            'varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
          fragmentShader: DOME,
          uniforms: this.u,
        }),
      ),
    );
    this.mesh = new THREE.Mesh(
      new THREE.BoxGeometry(2000, 2000, 2000),
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthTest: false,
        depthWrite: false,
        transparent: true,
        blending: THREE.AdditiveBlending,
        uniforms: {
          uSky: { value: null },
          uNext: { value: null },
          uMix: { value: 0 },
          uK: { value: 1 },
        },
        vertexShader:
          'varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*vec4(mat3(modelViewMatrix)*position,1.); }',
        fragmentShader:
          'precision highp float; uniform samplerCube uSky,uNext; uniform float uK,uMix; varying vec3 vP; void main(){ vec3 d=normalize(vP); d.x=-d.x; vec3 c=uMix<.999?texture(uSky,d).rgb:vec3(0.); if(uMix>.001) c=mix(c,texture(uNext,d).rgb,uMix); gl_FragColor=vec4(c*uK,1.); }',
      }),
    );
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 0;
    this.show();
  }

  get idle() {
    return this.face >= 6 && this.mix === 0;
  }

  show() {
    const u = this.mesh.material.uniforms;
    u.uSky.value = this.cubes[this.front].texture;
    u.uNext.value = this.cubes[1 - this.front].texture;
    u.uMix.value = smooth(0, 1, this.mix);
  }

  paint(sky, now) {
    if (this.mix > 0) {
      this.front = 1 - this.front;
      this.mix = 0;
    }

    const u = this.u,
      tone = (q, h, sat, l) => {
        const c = new THREE.Color().setHSL(((h % 1) + 1) % 1, sat, l, THREE.LinearSRGBColorSpace);
        q.value.set(c.r * c.r, c.g * c.g, c.b * c.b);
      };
    u.uSeed.value = sky.seed;
    u.uCore.value.set(...sky.core);
    const n =
      Math.abs(sky.core[1]) > 0.98 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0);
    u.uBandN.value.copy(n.addScaledVector(u.uCore.value, -n.dot(u.uCore.value)).normalize());
    u.uBand.value.set(sky.band, sky.thick, sky.coreGlow, 0);
    u.uClouds.value = sky.clouds;
    tone(u.uWarm, sky.warm, 0.75, 0.8);
    tone(u.uCool, sky.cool, 0.5, 0.76);
    tone(u.uA, sky.hue, 0.85, 0.62);
    tone(u.uB, sky.hue2, 0.8, 0.62);
    this.stars = sky.stars;
    this.face = 0;
    if (now) {
      while (this.face < 6) {
        this.work(0);
      }

      this.front = 1 - this.front;
      this.mix = 0;
      this.show();
    }
  }

  work(dt) {
    if (this.face < 6) {
      const r = this.r,
        i = 1 - this.front,
        eye = this.eyes[i],
        auto = r.autoClear;
      if (eye.coordinateSystem !== r.coordinateSystem) {
        eye.coordinateSystem = r.coordinateSystem;
        eye.updateCoordinateSystem();
      }

      eye.updateMatrixWorld();
      r.autoClear = true;
      r.setRenderTarget(this.cubes[i], this.face);
      r.render(this.room, eye.children[this.face]);
      r.setRenderTarget(null);
      r.autoClear = auto;
      this.face++;
      if (this.face === 6) {
        this.mix = 1e-4;
      }
    } else if (this.mix > 0) {
      this.mix += dt / 1.3;
      if (this.mix >= 1) {
        this.front = 1 - this.front;
        this.mix = 0;
      }
    }

    this.show();
  }
}

const HOLE_FRAG = `precision highp float; precision highp int; varying vec3 vP; varying vec3 vC; uniform float uR,uTime,uPower; uniform vec3 uN; ${NOISE}
vec4 disk(vec3 p,vec3 v,vec3 n){ float r=length(p); if(r<2.6||r>10.5) return vec4(0.); vec3 x=normalize(cross(n,vec3(.31,.87,.2))),y=cross(n,x); float a=atan(dot(p,y),dot(p,x)),w=a+uTime*2.6/pow(r,1.5)+9./r; float s=noise3(vec3(cos(w)*r*1.1,sin(w)*r*1.1,r*1.7),5)*.6+noise3(vec3(cos(w)*3.,sin(w)*3.,r*5.),6)*.5;
  float t=smoothstep(10.5,5.,r)*smoothstep(2.6,3.3,r),hot=pow(3./r,1.4); vec3 c=mix(vec3(1.,.24,.05),vec3(1.,.82,.55),clamp(hot*1.25,0.,1.)); c=mix(c,vec3(.8,.9,1.2),smoothstep(.75,1.1,hot)); float dop=1.+.62*dot(normalize(cross(n,p)),-v); return vec4(c*(1.1+s*1.5)*dop*dop*dop*(.5+2.6*hot),clamp(t*(.75+s*.8),0.,1.)); }
void main(){ vec3 v=normalize(vP),p=-vC/uR; float b=dot(p,v),far=dot(p,p)-b*b; if(far>170.) discard; float s0=-b-sqrt(max(0.,190.-far)); p+=v*max(0.,s0); vec3 h=cross(p,v); float h2=dot(h,h); vec3 col=vec3(0.); float see=1.,near=99.; vec3 n=normalize(uN); float side=dot(p,n);
  for(int i=0;i<130;i++){ float r=length(p); near=min(near,r); if(r<1.02){ see=0.; break; } if(r>14.5&&dot(p,v)>0.) break; float dt=max(.045,r*.075); v+=-1.5*h2*p/pow(r,5.)*dt; vec3 q=p+v*dt; float k=dot(q,n); if(k*side<0.){ vec3 m=mix(p,q,abs(side)/(abs(side)+abs(k)+1e-5)); vec4 d=disk(m,normalize(v),n); col+=see*d.rgb*d.a; see*=1.-d.a*.92; } side=k; p=q; }
  col+=vec3(1.,.72,.42)*exp(-abs(near-1.55)*9.)*.5*see; col+=vec3(1.,.55,.25)*.10*exp(-near*.55)*see; gl_FragColor=vec4(col*uPower,1.-see*(1.-smoothstep(.02,.0,0.))); gl_FragColor.a=1.-see; }`;

const BOILING = { red: 1, hyper: 1 };

export class StarView {
  constructor() {
    this.group = new THREE.Group();
    this.u = {
      uC: { value: new THREE.Vector3(1, 1, 1) },
      uTime: { value: 0 },
      uSwell: { value: 0 },
      uPower: { value: 1 },
      uBoil: { value: 0 },
    };
    this.ball = new THREE.Mesh(
      new THREE.IcosahedronGeometry(1, 12),
      new THREE.ShaderMaterial({
        uniforms: this.u,
        vertexShader:
          'varying vec3 vP; varying vec3 vN; void main(){ vP=position; vN=normalMatrix*position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
        fragmentShader: `precision highp float; precision highp int; uniform vec3 uC; uniform float uTime,uPower,uBoil; varying vec3 vP; varying vec3 vN; ${NOISE} void main(){ vec3 d=normalize(vP); float n=noise3(d*7.+uTime*.05,3)+.6*noise3(d*17.-uTime*.08,4)+.4*noise3(d*41.+uTime*.1,5); float m=pow(max(normalize(vN).z,0.),.55); vec3 calm=uC*(2.6+n*1.5)*(.35+.75*m); float cells=noise3(d*2.3+uTime*.02,9)+.55*noise3(d*5.5-uTime*.03,10)+n*.28; float heat=smoothstep(-.55,.75,cells); float blue=step(.5,uC.b); vec3 red=(uC*uC*mix(.12,1.15,heat)+uC*pow(heat,4.)*.55)*(.3+.85*m); float veins=pow(1.-abs(noise3(d*4.2+n*.12-uTime*.02,11)),5.); vec3 hot=mix(uC*uC*uC*${tintInShader(BLUE_GIANT.cool)},uC*${tintInShader(BLUE_GIANT.hot)},heat)+uC*veins*heat*1.1; hot+=uC*${tintInShader(BLUE_GIANT.rim)}*pow(1.-m,2.5); vec3 boiling=mix(red,hot,blue); gl_FragColor=vec4(mix(calm,boiling,uBoil)*uPower,1.); }`,
      }),
    );
    this.halo = new THREE.Mesh(
      new THREE.PlaneGeometry(2, 2),
      new THREE.ShaderMaterial({
        uniforms: this.u,
        transparent: true,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
        vertexShader:
          'varying vec2 vUv; void main(){ vUv=uv*2.-1.; vec4 v=modelViewMatrix*vec4(0.,0.,0.,1.); float s=length(modelMatrix[0].xyz); gl_Position=projectionMatrix*(v+vec4(position.xy*s,0.,0.)); }',
        fragmentShader:
          'precision highp float; uniform vec3 uC; uniform float uPower,uBoil,uTime; varying vec2 vUv; void main(){ float r=length(vUv); float a=(.007/(r*r+.006)+.07*exp(-r*5.))*smoothstep(1.,.35,r); float angle=atan(vUv.y,vUv.x),rays=.5+.5*sin(angle*5.+2.*sin(angle*3.+uTime*.05))*sin(angle*13.-uTime*.04+r*6.); a*=mix(1.,(.28+.5*rays*smoothstep(.1,.3,r))*(1.+2.2*step(.5,uC.b)),uBoil); a+=uBoil*step(.5,uC.b)*.55*exp(-max(0.,r-.11)*26.); gl_FragColor=vec4(uC*a*uPower,1.); }',
      }),
    );
    this.halo.frustumCulled = false;
    this.halo.renderOrder = 3;
    this.group.add(this.ball, this.halo);
  }

  setKind(def) {
    this.kind = def.kind;
    this.u.uBoil.value = BOILING[def.kind] ?? 0;
    this.extra?.removeFromParent();
    this.extra = new THREE.Group();
    this.group.add(this.extra);
    this.ball.visible = this.halo.visible = true;
    this.second = this.beams = this.hole = null;
    this.ball.position.set(0, 0, 0);
    this.halo.position.set(0, 0, 0);
    if (def.twin) {
      const u = {
          uC: { value: starColor(def.twin.temp) },
          uTime: this.u.uTime,
          uSwell: { value: 0 },
          uPower: this.u.uPower,
          uBoil: this.u.uBoil,
        },
        a = new THREE.Mesh(this.ball.geometry, this.ball.material.clone()),
        b = new THREE.Mesh(this.halo.geometry, this.halo.material.clone());
      a.material.uniforms = b.material.uniforms = u;
      b.frustumCulled = false;
      b.renderOrder = 3;
      a.scale.setScalar(def.twin.size);
      b.scale.setScalar(def.twin.size * 9);
      this.second = new THREE.Group();
      this.second.add(a, b);
      this.extra.add(this.second);
    }

    if (def.kind === 'pulsar') {
      const g = new THREE.ConeGeometry(1, 1, 24, 1, true);
      g.translate(0, -0.5, 0);
      const m = new THREE.ShaderMaterial({
        transparent: true,
        depthWrite: false,
        side: THREE.DoubleSide,
        blending: THREE.AdditiveBlending,
        uniforms: this.u,
        vertexShader:
          'varying float vT; varying vec3 vN; void main(){ vT=-position.y; vec3 q=normalMatrix*normal; vN=q/max(length(q),1e-6); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
        fragmentShader:
          'precision highp float; varying float vT; varying vec3 vN; uniform float uTime,uPower; void main(){ float k=clamp(1.-vT,0.,1.),z=clamp(abs(vN.z),0.,1.); float a=k*k*k*z*z*(.75+.25*sin(vT*60.-uTime*30.)); gl_FragColor=vec4(vec3(.35,.62,1.3)*a*.42*uPower,1.); }',
      });
      this.beams = new THREE.Group();
      for (const s of [1, -1]) {
        const c = new THREE.Mesh(g, m);
        c.scale.set(5200, 70000 * s, 5200);
        c.frustumCulled = false;
        c.renderOrder = 3;
        this.beams.add(c);
      }

      this.beams.rotation.z = 0.55;
      const spin = new THREE.Group();
      spin.add(this.beams);
      this.spin = spin;
      this.extra.add(spin);
    }

    if (def.kind === 'hole') {
      this.ball.visible = this.halo.visible = false;
      this.hu = {
        uR: { value: def.size0 },
        uTime: this.u.uTime,
        uPower: this.u.uPower,
        uN: { value: new THREE.Vector3(0, 1, 0) },
      };
      this.hole = new THREE.Mesh(
        new THREE.PlaneGeometry(2, 2),
        new THREE.ShaderMaterial({
          transparent: true,
          depthWrite: false,
          premultipliedAlpha: true,
          blending: THREE.CustomBlending,
          blendSrc: THREE.OneFactor,
          blendDst: THREE.OneMinusSrcAlphaFactor,
          uniforms: this.hu,
          vertexShader:
            'varying vec3 vP; varying vec3 vC; uniform float uR; void main(){ vec4 c=modelViewMatrix*vec4(0.,0.,0.,1.); vC=c.xyz; vP=c.xyz+vec3(position.xy*uR*13.2*length(c.xyz)/sqrt(max(1.,dot(c.xyz,c.xyz)-174.*uR*uR)),0.); gl_Position=projectionMatrix*vec4(vP,1.); }',
          fragmentShader: HOLE_FRAG,
        }),
      );
      this.hole.frustumCulled = false;
      this.hole.renderOrder = 4;
      this.extra.add(this.hole);
    }
  }

  move(time, frame, view) {
    if (this.second) {
      const a = time * 0.05,
        d = new THREE.Vector3(Math.cos(a), 0.12 * Math.sin(a), Math.sin(a)).applyQuaternion(frame);
      this.ball.position.copy(d).multiplyScalar(-5200);
      this.halo.position.copy(this.ball.position);
      this.second.position.copy(d).multiplyScalar(7000);
    }

    if (this.spin) {
      this.spin.quaternion
        .copy(frame)
        .multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), time * 1.7));
    }

    if (this.hole) {
      this.hu.uN.value
        .set(0.16, 1, 0.1)
        .normalize()
        .applyQuaternion(frame)
        .applyQuaternion(view.clone().invert());
    }
  }

  update(star, time, power) {
    if (this.kind === 'dwarf') {
      power *= 0.42;
    }

    power *= lerp(1, 0.24, star.swell || 0);
    this.u.uC.value.copy(starColor(star.temp));
    this.u.uTime.value = time;
    this.u.uSwell.value = star.swell;
    this.u.uPower.value = power;
    this.ball.scale.setScalar(star.size);
    this.halo.scale.setScalar(star.size * (this.kind === 'pulsar' ? 26 : 9));
  }
}

export function makeBelt(seed, dist, width, n) {
  const r = new Rng(seed, 818, Math.round(dist)),
    a = new Float32Array(n * 3),
    b = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const q = r.range(0, 6.28319),
      k = dist * (1 + r.gauss() * width);
    a.set([Math.cos(q) * k, r.gauss() * dist * 0.012, Math.sin(q) * k], i * 3);
    b.set([40 + 190 * r.next() ** 6, 0.4 + 0.6 * r.next(), r.next()], i * 3);
  }

  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(a, 3));
  g.setAttribute('aB', new THREE.BufferAttribute(b, 3));
  const m = new THREE.Points(
    g,
    new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: true,
      uniforms: {
        uScale: { value: 600 },
        uGrain: GRAIN,
        uC: { value: new THREE.Vector3(1, 1, 1) },
      },
      vertexShader:
        'uniform float uScale,uGrain; attribute vec3 aB; varying vec2 vB; varying vec3 vL; void main(){ vB=aB.yz; vec4 v=modelViewMatrix*vec4(position,1.); vL=normalize(normalMatrix*-position); float seen=uScale/uGrain,s=aB.x*seen/max(1.,-v.z)*1.6; gl_PointSize=clamp(s,1.3,seen*.2)*uGrain; vB.x*=clamp(s,.35,1.); gl_Position=projectionMatrix*v; }',
      fragmentShader:
        'precision highp float; uniform vec3 uC; varying vec2 vB; varying vec3 vL; void main(){ vec2 p=gl_PointCoord*2.-1.; p.y=-p.y; float r=length(p*vec2(1.,1.25+.4*sin(vB.y*30.)))+.12*sin(atan(p.y,p.x)*5.+vB.y*40.); if(r>1.) discard; vec3 n=normalize(vec3(p,sqrt(max(0.,1.-r*r)))); gl_FragColor=vec4(mix(vec3(.34,.27,.22),vec3(.42,.42,.46),vB.y)*uC*(.22+.95*max(0.,dot(n,vL)))*vB.x*1.5,1.); }',
    }),
  );
  m.frustumCulled = false;

  return m;
}

export function makeDisk(seed) {
  const r = new Rng(seed, 717),
    a = new Float32Array(DISK * 3),
    b = new Float32Array(DISK * 4);
  for (let i = 0; i < DISK; i++) {
    a.set([Math.pow(r.next(), 0.6), r.next() * 6.2832, r.gauss() * 0.02], i * 3);
    b.set([r.next(), r.next(), r.next(), r.next()], i * 4);
  }

  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(a, 3));
  g.setAttribute('aR', new THREE.BufferAttribute(b, 4));
  const u = {
    uSize: { value: 300000 },
    uTime: { value: 0 },
    uA: { value: 0 },
    uScale: { value: 600 },
    uC: { value: new THREE.Vector3(1, 0.7, 0.4) },
  };
  const m = new THREE.Points(
    g,
    pointMat(
      `uniform float uSize,uTime,uA,uScale; uniform vec3 uC; attribute vec4 aR; varying vec4 vC;
    void main(){ float q=.06+position.x*.94; float an=position.y+uTime*.12/pow(q,1.5)*.4; float gap=.55+.45*sin(q*44.+aR.x); vec3 p=vec3(cos(an),position.z*(1.+q),sin(an))*q*uSize; vec4 v=modelViewMatrix*vec4(p,1.);
    gl_PointSize=clamp((800.+3600.*aR.w*aR.w)*uScale/max(1.,-v.z),1.,uScale*.08); vC=vec4(mix(uC,vec3(.45,.35,.6),q),uA*gap*(.10+.35*aR.y*aR.y)); gl_Position=projectionMatrix*v; }`,
      u,
      true,
    ),
  );
  m.frustumCulled = false;
  m.renderOrder = 2;
  m.userData.u = u;

  return m;
}
export { clamp, smooth, hashInt };
