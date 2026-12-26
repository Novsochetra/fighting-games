import * as THREE from '../vendor/three/three.module.min.js';

const VERT = 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }';

export class Post {
  constructor(renderer) {
    this.r = renderer;
    this.film = null;
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.scene = new THREE.Scene();
    this.nothing = new THREE.Scene();
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
    this.quad.frustumCulled = false;
    this.scene.add(this.quad);
    const mat = (frag, u) =>
      new THREE.ShaderMaterial({
        uniforms: u,
        vertexShader: VERT,
        fragmentShader: `precision highp float; varying vec2 vUv; ${frag}`,
        depthTest: false,
        depthWrite: false,
      });
    this.bright = mat(
      'uniform sampler2D a; uniform vec2 px; void main(){ vec3 c=vec3(0.); for(int i=0;i<4;i++){ vec2 o=(vec2(float(i&1),float(i>>1))-.5)*2.; c+=min(texture2D(a,vUv+o*px).rgb,vec3(12.)); } c*=.25; float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*smoothstep(.75,1.7,l),1.); }',
      { a: { value: null }, px: { value: new THREE.Vector2() } },
    );
    this.blur = mat(
      'uniform sampler2D a; uniform vec2 px; void main(){ vec3 c=texture2D(a,vUv).rgb*.227; c+=(texture2D(a,vUv+px*1.38).rgb+texture2D(a,vUv-px*1.38).rgb)*.316; c+=(texture2D(a,vUv+px*3.23).rgb+texture2D(a,vUv-px*3.23).rgb)*.07; gl_FragColor=vec4(c,1.); }',
      { a: { value: null }, px: { value: new THREE.Vector2() } },
    );
    this.final = mat(
      `uniform sampler2D a,b,c; uniform float bloom,exposure,fade,warm,under,time; void main(){ vec2 uv=vUv; if(under>.01) uv+=vec2(sin(uv.y*18.+time*1.6),cos(uv.x*15.+time*1.3))*.0035*under;
      vec3 x=texture2D(a,uv).rgb+(texture2D(b,uv).rgb*.55+texture2D(c,uv).rgb*.8)*bloom; if(under>.01) x=mix(x,x*vec3(.25,.7,.85)+vec3(.0,.035,.05),under*.85); x*=exposure;
      x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); x=pow(clamp(x,0.,1.),vec3(1./2.2)); float v=length(vUv-.5); x*=1.-v*v*.42; x+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.; gl_FragColor=vec4(x*fade,1.); }`,
      {
        a: { value: null },
        b: { value: null },
        c: { value: null },
        bloom: { value: 1 },
        exposure: { value: 1 },
        fade: { value: 1 },
        warm: { value: 0 },
        under: { value: 0 },
        time: { value: 0 },
      },
    );
  }

  // light spreads as wide in a big picture as on the screen when both blur it at the screen's size
  resize(w, h, samples, glow = { w, h }) {
    this.dispose();
    const rt = (x, y, o = {}) =>
      new THREE.WebGLRenderTarget(Math.max(1, x | 0), Math.max(1, y | 0), {
        type: THREE.HalfFloatType,
        minFilter: THREE.LinearFilter,
        magFilter: THREE.LinearFilter,
        depthBuffer: false,
        ...o,
      });
    this.sharp = rt(w, h, { depthBuffer: true, samples });
    this.soft = rt(w, h);
    this.samples = samples;
    this.main = this.sharp;
    this.a = [rt(glow.w / 4, glow.h / 4), rt(glow.w / 4, glow.h / 4)];
    this.b = [rt(glow.w / 16, glow.h / 16), rt(glow.w / 16, glow.h / 16)];
  }

  dispose() {
    if (this.main) {
      for (const t of [this.sharp, this.soft, ...this.a, ...this.b]) {
        t.dispose();
      }
    }
  }

  start({ isSoft }) {
    this.main = isSoft ? this.soft : this.sharp;
    this.aim();
    this.r.setClearColor(0x000000, 1);
    this.r.clear();
  }

  // Three copies a picture with smooth edges out after everything drawn into it, and a phone pays
  // for each copy. A picture that says it has none is copied once, by finish().
  aim() {
    this.sharp.samples = this.samples;
    this.r.setRenderTarget(this.main);
    this.sharp.samples = 0;
  }

  finish() {
    this.sharp.samples = this.samples;
    this.r.setRenderTarget(this.main);
    this.r.render(this.nothing, this.cam);
  }

  pass(m, target) {
    this.quad.material = m;
    this.r.setRenderTarget(target);
    this.r.render(this.scene, this.cam);
  }

  run() {
    this.finish();

    const { bright, blur, final, main, a, b } = this;
    bright.uniforms.a.value = main.texture;
    bright.uniforms.px.value.set(0.25 / a[0].width, 0.25 / a[0].height);
    this.pass(bright, a[0]);
    const go = (pair, n) => {
      for (let i = 0; i < n; i++) {
        blur.uniforms.a.value = pair[0].texture;
        blur.uniforms.px.value.set(1 / pair[0].width, 0);
        this.pass(blur, pair[1]);
        blur.uniforms.a.value = pair[1].texture;
        blur.uniforms.px.value.set(0, 1 / pair[0].height);
        this.pass(blur, pair[0]);
      }
    };
    go(a, 2);
    blur.uniforms.a.value = a[0].texture;
    blur.uniforms.px.value.set(1 / a[0].width, 0);
    this.pass(blur, b[0]);
    go(b, 3);
    final.uniforms.a.value = main.texture;
    final.uniforms.b.value = a[0].texture;
    final.uniforms.c.value = b[0].texture;
    this.pass(final, this.film);
  }
}
