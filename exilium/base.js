/* Exilium · base: matemáticas, ruido, materiales, partículas y posproceso */
const T = THREE;
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const lim = (v, a, b) => Math.max(a, Math.min(b, v)), mez = (a, b, t) => a + (b - a) * t;
const suave = (a, b, x) => { x = lim((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x) };
const azar = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a);
const elige = a => a[Math.random() * a.length | 0];
function semilla(s) { return () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } }
const TACTIL = window.VERSION ? VERSION == 'celular' : matchMedia('(pointer:coarse)').matches;

/* Ruido de valor en 3D */
const hash3 = (x, y, z) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296 };
function ruido(x, y, z) {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z); x -= i; y -= j; z -= k;
  x = x * x * (3 - 2 * x); y = y * y * (3 - 2 * y); z = z * z * (3 - 2 * z);
  const f = (a, b) => mez(hash3(i, j + a, k + b), hash3(i + 1, j + a, k + b), x);
  return mez(mez(f(0, 0), f(1, 0), y), mez(f(0, 1), f(1, 1), y), z);
}
const fbm = (x, y, z, o = 4) => { let s = 0, a = .5, t = 0; for (let i = 0; i < o; i++) { s += a * ruido(x, y, z); t += a; a *= .5; x = x * 2.03 + 11; y = y * 2.03 + 5; z = z * 2.03 + 7 } return s / t };

/* Marco local: X derecha, Y arriba, Z adelante */
const _x = V(), _y = V(), _z = V(), _m = new T.Matrix4();
function marco(q, arriba, frente) {
  _y.copy(arriba).normalize(); _x.crossVectors(_y, frente);
  if (_x.lengthSq() < 1e-6) _x.crossVectors(_y, Math.abs(_y.x) < .9 ? V(1, 0, 0) : V(0, 0, 1));
  _x.normalize(); _z.crossVectors(_x, _y); return q.setFromRotationMatrix(_m.makeBasis(_x, _y, _z));
}
function marcoFrente(q, frente, arriba) { // conserva el frente exacto
  _z.copy(frente).normalize(); _x.crossVectors(arriba, _z);
  if (_x.lengthSq() < 1e-6) _x.crossVectors(V(0.3, 1, 0.2), _z);
  _x.normalize(); _y.crossVectors(_z, _x); return q.setFromRotationMatrix(_m.makeBasis(_x, _y, _z));
}
const aplana = (v, up) => v.addScaledVector(up, -v.dot(up));

/* Texturas propias repetibles: RG = normal, B = altura. Mientras llegan, un gris neutro */
const TEX = {}; { const g = new T.TextureLoader, a = new Uint8Array([128, 128, 128, 255]); for (const n of ['roca', 'grava', 'arena', 'placas']) { const d = new T.DataTexture(a, 1, 1); d.needsUpdate = true; const u = TEX[n] = { value: d }; g.load(`tex/${n}.webp`, t => { t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = TACTIL ? 2 : 6; u.value = t }) } }
const TRI = 'float trH(sampler2D t,vec3 p,vec3 b){vec3 X=dFdx(p),Y=dFdy(p);b=max(b-.08,0.);b/=b.x+b.y+b.z;float h=0.;if(b.x>0.)h+=b.x*textureGrad(t,p.zy,X.zy,Y.zy).b;if(b.y>0.)h+=b.y*textureGrad(t,p.xz,X.xz,Y.xz).b;if(b.z>0.)h+=b.z*textureGrad(t,p.xy,X.xy,Y.xy).b;return h;}vec4 trN(sampler2D t,vec3 p,vec3 b,vec3 X,vec3 Y,float k){X*=k;Y*=k;vec4 r=vec4(0.);if(b.x>0.){vec3 x=textureGrad(t,p.zy,X.zy,Y.zy).rgb;x.rg=x.rg*2.-1.;r+=vec4(0.,x.g,x.r,x.b)*b.x;}if(b.y>0.){vec3 y=textureGrad(t,p.xz,X.xz,Y.xz).rgb;y.rg=y.rg*2.-1.;r+=vec4(y.r,0.,y.g,y.b)*b.y;}if(b.z>0.){vec3 z=textureGrad(t,p.xy,X.xy,Y.xy).rgb;z.rg=z.rg*2.-1.;r+=vec4(z.r,z.g,0.,z.b)*b.z;}return r;}';
let PLACA = 0; // las piezas creadas con PLACA=1 llevan paneles, remaches y rayones
/* Un solo material para los modelos. Atributos: gl = brillo propio; mt = 0 mate … 1 metal, 2 nácar, 3 resina con celdas de luz, 4 planta que se mece, 5 piel, 6 cabello, 7 húmedo, 8 tela */
const uMoja = { value: 0 }, uT = { value: 0 }, uLuzC = { value: 1 }, uSolI = { value: 4 }, uCel = { value: 1 };
const RUIDO = 'float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}float f3(vec3 p){return n3(p)*.5+n3(p*2.03+3.)*.27+n3(p*4.1+7.)*.15+n3(p*8.3+1.)*.08;}';
/* Oleaje: suma de trenes de olas que cumplen la dispersión de aguas profundas, ω² = g·k */
const OLAS = 'float olas(vec2 p,float t){float h=0.,a=.5;vec2 d=vec2(1.,.3);p+=.6*vec2(sin(p.y*.23+t*.21),cos(p.x*.19-t*.17));for(int i=0;i<7;i++){float k=.42*pow(1.62,float(i));float f=dot(normalize(d),p)*k+t*sqrt(9.8*k)*.42+float(i)*1.7;h+=a*(pow(.5+.5*sin(f),1.7)*2.-.8);a*=.60;d=vec2(d.x*.36-d.y*.93,d.x*.93+d.y*.36);}return h;}';
const RELIEVE = 'vec3 relieve(vec3 N,float h,vec3 vp){vec3 a=dFdx(vp),b=dFdy(vp),r1=cross(b,N),r2=cross(N,a);float d=dot(a,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*N-g);}';
const MAT = new T.MeshStandardMaterial({ vertexColors: true, flatShading: true, envMapIntensity: 1 });
MAT.onBeforeCompile = s => {
  s.uniforms.uT = uT; s.uniforms.uL = uLuzC; s.uniforms.uS = uSolI; s.uniforms.uCel = uCel; s.uniforms.tR = TEX.roca; s.uniforms.tP = TEX.placas;
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float gl,mt;varying float vGl,vMt,vPl;varying vec3 vP;uniform float uT;').replace('#include <begin_vertex>', `#include <begin_vertex>
vGl=gl;vPl=floor(mt*.1+.001);vMt=mt-10.*vPl;vP=position;if(mt>3.5&&mt<4.5){float k=0.;
#ifdef USE_INSTANCING
k=dot(instanceMatrix[3].xyz,vec3(.31,.17,.23));
#endif
transformed.xz+=vec2(sin(uT*1.6+k),cos(uT*1.3+k*1.7))*position.y*position.y*.05;}`);
  s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vGl,vMt,vPl;varying vec3 vP;uniform float uT,uL,uS,uCel;uniform sampler2D tR,tP;' + RUIDO + RELIEVE + TRI)
    .replace('#include <roughnessmap_fragment>', 'float mt=vMt;float roughnessFactor=mt<1.5?mix(.78,.22,clamp(mt,0.,1.)):mt<2.5?.3:mt<4.5?.72:mt<5.5?.5:mt<6.5?.46:mt<7.5?.05:.86;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=vMt<1.5?vMt*.85:0.;')
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
float ze=length(vViewPosition),ce=1.-smoothstep(5.,26.,ze);vec3 ve=normalize(vViewPosition);
vec3 brillo=vColor.rgb*vGl;vec3 bo=pow(abs(normalize(cross(dFdx(vP),dFdy(vP)))+1e-4),vec3(6.));bo/=bo.x+bo.y+bo.z;
if(vPl>1.5){vec2 h=vP.xz*1.15,r=vec2(1.,1.732),a=mod(h,r)-r*.5,b=mod(h-r*.5,r)-r*.5,g=dot(a,a)<dot(b,b)?a:b,id=h-g;vec2 q=abs(g);float bo2=max(q.x,dot(q,r*.5)),jn=smoothstep(.5,.455,bo2);float w=h31(vec3(floor(id*2.+.5),3.)),v2=f3(vec3(vP.xz*2.3+w*20.,1.));diffuseColor.rgb*=mix(.34,(.72+.5*w)*(.8+.4*v2),jn);normal=relieve(normal,jn*.012*ce,-vViewPosition);roughnessFactor=mix(.8,.10+.25*v2,jn);}
if(vPl>.5&&vPl<1.5&&vGl<.05){float h=trH(tP,vP*.36,bo),h2=trH(tP,vP*1.9+.37,bo);float cl=1.-smoothstep(5.,34.,ze);normal=relieve(normal,(h*.0085+h2*.0012*ce)*cl,-vViewPosition);diffuseColor.rgb*=mix(1.,.5+.92*h,.85)*(.94+.12*h2);roughnessFactor=clamp(roughnessFactor+(.5-h)*.35+(h2-.5)*.2,.34,1.);}
if(vMt>1.5&&vMt<2.5){float f=1.-abs(dot(normalize(vViewPosition),normal));float q=n3(vP*7.)*.5;diffuseColor.rgb*=.72+.6*(.5+.5*cos(6.283*(f*1.1+q+vec3(0.,.33,.62))));}
if(vMt>2.5&&vMt<3.5){float e=length(vViewPosition);normal=relieve(normal,f3(vP*vec3(1.1,.35,1.1))*.55*(1.-smoothstep(60.,170.,e)),-vViewPosition);vec2 g=vec2(atan(vP.x,vP.z)*5.,vP.y*.42);g.x+=step(1.,mod(g.y,2.))*.5;vec2 i=floor(g),f=fract(g)-.5;float r=h31(vec3(i,3.)),c=1.-smoothstep(.2,.29,length(f*vec2(1.,1.25)));c*=step(.6,r)*step(3.,vP.y);diffuseColor.rgb*=mix(.72+.5*f3(vP*.9),.2,c);brillo+=c*mix(vec3(1.7,.62,.16),vec3(.2,1.3,1.05),step(.88,r))*(.6+.4*sin(uT*.7+r*40.))*uL;}
if(vMt<.5&&vMt>.04){float q=f3(vP*2.3);diffuseColor.rgb*=.86+.24*q;normal=relieve(normal,q*.012*ce,-vViewPosition);roughnessFactor+=(q-.5)*.3;}
if(vMt<.04&&vGl<.05){float q=f3(vP*1.3),h=trH(tR,vP*.42,bo),h2=trH(tR,vP*1.7,bo);diffuseColor.rgb*=(.62+.55*h+.18*h2)*(.8+.4*q);normal=relieve(normal,(h*.11+h2*.026)*ce,-vViewPosition);roughnessFactor=clamp(roughnessFactor+(.5-h)*.25,.3,1.);}
if(vMt>.5&&vMt<1.5){float q=n3(vP*vec3(3.,14.,3.));roughnessFactor=clamp(roughnessFactor+(q-.5)*.25,.08,1.);diffuseColor.rgb*=.88+.24*n3(vP*5.);}
if(vMt>4.5&&vMt<5.5){float q=n3(vP*420.),m=f3(vP*26.);diffuseColor.rgb*=vec3(.95,.9,.88)+vec3(.1,.16,.18)*m;normal=relieve(normal,q*.00004*ce,-vViewPosition);float f=pow(1.-max(dot(ve,normal),0.),2.5);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.2,.84,.76),f*.6);brillo+=diffuseColor.rgb*vec3(.10,.028,.018)*f*uL;roughnessFactor=mix(.44,.6,m);}
if(vMt>5.5&&vMt<6.5){float h=n3(vec3(atan(vP.x,vP.z)*46.,vP.y*7.,1.)),k=n3(vec3(atan(vP.x,vP.z)*120.,vP.y*16.,4.));float ma=n3(vec3(atan(vP.x,vP.z)*13.,vP.y*3.,8.));diffuseColor.rgb*=(.62+.42*h+.2*k)*mix(.62,1.25,smoothstep(.42,.5,ma));normal=relieve(normal,(h*.0016+k*.0006)*ce,-vViewPosition);roughnessFactor=.42+.3*k;}
if(vMt>8.5){float r=length(vP.xz),l=.5+.5*sin(atan(vP.x,vP.z)*64.);brillo*=(.16+.95*pow(l,1.6))*mix(1.25,.5,smoothstep(.3,1.95,r));normal=relieve(normal,l*.03*ce,-vViewPosition);}
if(vMt>7.5&&vMt<8.5){float t=sin(vP.x*620.)*sin(vP.y*620.)*.5+.5,q=f3(vP*8.),w=f3(vP*vec3(19.,7.,19.));diffuseColor.rgb*=.8+.24*q+.05*t*ce;normal=relieve(normal,(t*.00014+w*.010)*ce,-vViewPosition);}
totalEmissiveRadiance+=brillo;`).replace('#include <opaque_fragment>', `if((vMt>4.5&&vMt<6.5)||(vMt>7.5&&vMt<8.5)){vec3 K=vec3(.3,.6,.1);float ld=dot(reflectedLight.directDiffuse,K)*3.1416/max(dot(diffuseColor.rgb,K)*max(uS,.6),1e-3),b=smoothstep(.03,.09,ld)*.30+smoothstep(.27,.36,ld)*.42+smoothstep(.68,.77,ld)*.28,k=clamp(mix(1.,b/max(ld,.03),.74*uCel),0.,2.4);
outgoingLight+=reflectedLight.directDiffuse*(k-1.);if(vMt<5.5)outgoingLight*=.80;outgoingLight+=diffuseColor.rgb*vec3(.075,.012,.12)*(1.-b)*min(uS,1.6);float nv=max(dot(ve,normalize(vNormal)*(gl_FrontFacing?1.:-1.)),0.);outgoingLight*=mix(1.,.22+.78*smoothstep(.08,.24,nv),ce*uCel);}
#include <opaque_fragment>
#ifdef OPAQUE
if(vPl>1.5)gl_FragColor.a=.5;
#endif`);
};
const caja = (w, h, d) => new T.BoxGeometry(w, h, d), cil = (a, b, h, n = 10) => new T.CylinderGeometry(a, b, h, n), esf = (r, n = 10) => new T.SphereGeometry(r, n, Math.max(6, n * .7 | 0)), ico = (r, d = 0) => new T.IcosahedronGeometry(r, d);
/* pieza([[geometría, color, {p:[x,y,z], r:[x,y,z], s:[x,y,z]|n, g:brillo}], …]) → una sola geometría */
function pieza(partes) {
  const P = [], N = [], C = [], G = [], Q = [], c = new T.Color(), m = new T.Matrix4(), e = new T.Euler();
  for (const [g0, col, o = {}] of partes) {
    const g = g0.index ? g0.toNonIndexed() : g0.clone(), s = o.s ?? 1, S = Array.isArray(s) ? s : [s, s, s];
    m.compose(V(...(o.p || [0, 0, 0])), new T.Quaternion().setFromEuler(e.set(...(o.r || [0, 0, 0]))), V(...S)); g.applyMatrix4(m); if (typeof col != 'function') c.set(col);
    const p = g.attributes.position, n = g.attributes.normal;
    for (let i = 0; i < p.count; i++) { P.push(p.getX(i), p.getY(i), p.getZ(i)); N.push(n.getX(i), n.getY(i), n.getZ(i)); if (typeof col == 'function') c.set(col(p.getX(i), p.getY(i), p.getZ(i))); C.push(c.r, c.g, c.b); G.push(o.g || 0); Q.push((o.m || 0) + (o.x ? o.x * 10 : PLACA && o.m > .04 && o.m < 1.5 ? 10 : 0)) }
  }
  const g = new T.BufferGeometry, a = (k, v, n) => g.setAttribute(k, new T.Float32BufferAttribute(v, n));
  a('position', P, 3); a('normal', N, 3); a('color', C, 3); a('gl', G, 1); a('mt', Q, 1); return g;
}
const malla = (g, sombra = true) => { const m = new T.Mesh(g, MAT); m.castShadow = m.receiveShadow = sombra; return m };
function lienzo(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t }

/* Sombras suaves por contacto: primero se busca a qué distancia está lo que tapa la luz y con eso se abre la penumbra */
if (!TACTIL) T.ShaderChunk.shadowmap_pars_fragment = T.ShaderChunk.shadowmap_pars_fragment.replace('float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowBias, float shadowRadius, vec4 shadowCoord ) {', `float penumbra(sampler2D m,vec2 tz,vec3 c){vec2 px=1./tz;vec3 X=dFdx(c),Y=dFdy(c);float dt=X.x*Y.y-X.y*Y.x;vec2 pl=abs(dt)>1e-12?vec2(X.z*Y.y-Y.z*X.y,Y.z*X.x-X.z*Y.x)/dt:vec2(0.);pl=clamp(pl,-1.6,1.6);
vec2 g=c.xy*tz-.5,b0=floor(g)-2.;float L[36];float b=0.,n=0.;for(int j=0;j<6;j++)for(int i=0;i<6;i++){vec2 q=b0+vec2(i,j),o=q-g;float z=unpackRGBAToDepth(texture2D(m,(q+.5)*px)),zr=c.z+dot(o*px,pl),l=smoothstep(-.0009,-.0003,z-zr);L[j*6+i]=l;float w=max(0.,1.-abs(o.x)/3.)*max(0.,1.-abs(o.y)/3.)*(1.-l);b+=max(zr-z,0.)*w;n+=w;}
if(n<.0005)return 1.;float R0=clamp(b/n*419.*.035/124.*tz.x,1.15,2.9),s=0.,t=0.;for(int j=0;j<6;j++)for(int i=0;i<6;i++){vec2 o=abs(b0+vec2(i,j)-g)/R0;float w=max(0.,1.-o.x)*max(0.,1.-o.y);s+=L[j*6+i]*w;t+=w;}return smoothstep(0.,1.,s/max(t,1e-4));}
float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowBias, float shadowRadius, vec4 shadowCoord ) {`).replace(/#elif defined\( SHADOWMAP_TYPE_PCF_SOFT \)[\s\S]*?#elif defined\( SHADOWMAP_TYPE_VSM \)/, '#elif defined( SHADOWMAP_TYPE_PCF_SOFT )\nshadow=penumbra(shadowMap,shadowMapSize,shadowCoord.xyz);\n#elif defined( SHADOWMAP_TYPE_VSM )');

/* Escena */
const R = new T.WebGLRenderer({ canvas: document.getElementById('c'), antialias: false, powerPreference: 'high-performance' });
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
const S = new T.Scene, cam = new T.PerspectiveCamera(60, 1, .2, 9000); S.add(cam);
S.fog = new T.FogExp2(0x000000, 0);
const sol = new T.DirectionalLight(0xffe3bd, 3); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -62, right: 62, top: 62, bottom: -62, near: 1, far: 420 }); sol.shadow.bias = -.0005; sol.shadow.normalBias = .07; const brilloG = new T.DirectionalLight(0xd8b8e8, .3); S.add(brilloG, brilloG.target);
const cielo = new T.HemisphereLight(0xffffff, 0x886655, 1); S.add(sol, sol.target, cielo);

/* Partículas */
const NP = 900, fx = { i: 0, p: new Float32Array(NP * 3).fill(1e7), c: new Float32Array(NP * 3), t: new Float32Array(NP), v: [...Array(NP)].map(() => V()), l: new Float32Array(NP), L: new Float32Array(NP).fill(1), s: new Float32Array(NP) };
{ const g = new T.BufferGeometry; g.setAttribute('position', new T.BufferAttribute(fx.p, 3)); g.setAttribute('c', new T.BufferAttribute(fx.c, 3)); g.setAttribute('t', new T.BufferAttribute(fx.t, 1));
  const m = new T.Points(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: { h: { value: 600 } }, vertexShader: 'attribute vec3 c;attribute float t;varying vec3 k;uniform float h;void main(){k=c;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(t*h/max(-p.z,.1),260.);}', fragmentShader: 'varying vec3 k;void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;float a=(1.-d)*(1.-d);gl_FragColor=vec4(k*a*1.6,a);}' }));
  m.frustumCulled = false; m.renderOrder = 20; S.add(m); fx.m = m }
const _c = new T.Color;
function chispa(p, v, col, tam, vida) { const i = fx.i = (fx.i + 1) % NP; fx.p[i * 3] = p.x; fx.p[i * 3 + 1] = p.y; fx.p[i * 3 + 2] = p.z; fx.v[i].copy(v); _c.set(col); fx.c[i * 3] = _c.r; fx.c[i * 3 + 1] = _c.g; fx.c[i * 3 + 2] = _c.b; fx.l[i] = fx.L[i] = vida; fx.s[i] = tam }
const _d = V();
function estalla(p, tam = 1, cols = ['#fff1c9', '#ffb23e', '#ff5a2a', '#ff2e55']) {
  for (let i = 0; i < 14 + tam * 8 && i < 70; i++) { _d.randomDirection().multiplyScalar(azar(2, 9) * tam); chispa(p, _d, elige(cols), azar(.5, 1.6) * tam, azar(.35, 1)) }
  chispa(p, _d.set(0, 0, 0), '#fff3d0', 7 * tam, .16);
}
function pasoFx(dt) {
  for (let i = 0; i < NP; i++) if (fx.l[i] > 0) { fx.l[i] -= dt; const v = fx.v[i], k = Math.max(0, fx.l[i] / fx.L[i]); fx.p[i * 3] += v.x * dt; fx.p[i * 3 + 1] += v.y * dt; fx.p[i * 3 + 2] += v.z * dt; v.multiplyScalar(1 - 1.6 * dt); fx.t[i] = fx.s[i] * (.3 + .7 * k) * (fx.l[i] > 0 ? 1 : 0); }
  const a = fx.m.geometry.attributes; a.position.needsUpdate = a.c.needsUpdate = a.t.needsUpdate = true;
}

/* Humo y vapor: columnas que se animan solas en la tarjeta gráfica. fuentes: [[punto, altura, tamaño, color, brillo], …] */
function columnas(fu, por = 9) { const n = fu.length * por, P = [], U = [], D = [], C = [], c = new T.Color; for (const [p, h, t, col, b = 0] of fu) { const u = V().copy(p).normalize(); c.set(col); for (let i = 0; i < por; i++) { P.push(p.x, p.y, p.z); U.push(u.x, u.y, u.z); D.push(i / por + Math.random() * .08, h * azar(.8, 1.2), t * azar(.7, 1.3), b); C.push(c.r, c.g, c.b) } } const g = new T.BufferGeometry, a = (k, v, q) => g.setAttribute(k, new T.Float32BufferAttribute(v, q)); a('position', P, 3); a('w', U, 3); a('e', D, 4); a('c', C, 3);
  const m = new T.Points(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: uT, h: fx.m.material.uniforms.h, luz: { value: 1 } }, vertexShader: 'attribute vec3 w,c;attribute vec4 e;uniform float t,h;varying vec4 k;varying float r;void main(){float f=fract(t*.09*(6./(e.y*.3+4.))+e.x),s=e.x*43.;vec3 a=normalize(cross(w,vec3(.3,.2,1.))),b=cross(w,a);vec3 p=position+w*e.y*f+(a*sin(s+f*3.+t*.2)+b*cos(s*1.7+f*2.5))*e.z*(.12+f*.75)+a*f*f*e.y*.35;vec4 q=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*q;float z=-q.z;gl_PointSize=min(e.z*(.35+f*1.5)*h/max(z,.3),420.);k=vec4(c*(1.+e.w*(1.-f)*(1.-f)*5.),smoothstep(0.,.12,f)*(1.-f)*(1.-f)*.5*smoothstep(1.5,6.,z));r=s;}', fragmentShader: 'varying vec4 k;varying float r;uniform float luz,t;' + RUIDO + 'void main(){vec2 u=gl_PointCoord-.5;float d=length(u)*2.;if(d>1.)discard;float n=f3(vec3(u*3.5+r,t*.12+r));float a=(1.-d*d)*smoothstep(.28,.72,n+(1.-d)*.25)*k.a;gl_FragColor=vec4(k.rgb*luz*(.55+.7*n+(-u.y)*.35),a);}' })); m.frustumCulled = false; m.renderOrder = 18; return m }

/* Posproceso: oclusión ambiental, rayos de luz, resplandor, tono, nitidez y viñeta */
const CAL = { ao: 1, rayos: 1, mov: 1, lente: 1, esc: 1, sombra: 2048 };
const POS = (() => {
  const esc = new T.Scene, oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), q = new T.Mesh(new T.PlaneGeometry(2, 2)); q.frustumCulled = false; esc.add(q); const v2 = () => ({ value: new T.Vector2 }), tx = () => ({ value: null });
  const vs = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', mk = (fs, un) => new T.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: un, depthTest: false, depthWrite: false }), op = { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter };
  const A = new T.WebGLRenderTarget(4, 4, { ...op, samples: TACTIL ? 0 : 4, depthTexture: new T.DepthTexture(4, 4) }), B = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(() => new T.WebGLRenderTarget(4, 4, { ...op, depthBuffer: false }));
  const NH = 6, brillo = mk('varying vec2 u;uniform sampler2D t,hm;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(float(i%2)*2.-1.,float(i/2)*2.-1.);vec4 h=texture2D(hm,u+o*p);c+=min(texture2D(t,u+o*p).rgb*(1.-h.a)+h.rgb,vec3(12.));}c*=.25;float m=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(1.,2.4,m),1.);}', { t: tx(), hm: tx(), p: v2() });
  const borra = mk('varying vec2 u;uniform sampler2D t;uniform vec2 p;void main(){vec3 c=texture2D(t,u).rgb*.227;c+=(texture2D(t,u+p*1.385).rgb+texture2D(t,u-p*1.385).rgb)*.316;c+=(texture2D(t,u+p*3.231).rgb+texture2D(t,u-p*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}', { t: tx(), p: v2() });
  const ao = mk(`varying vec2 u;uniform sampler2D d;uniform mat4 ip;uniform vec2 p;uniform float k;vec3 P(vec2 c){vec4 q=ip*vec4(vec3(c,texture2D(d,c).r)*2.-1.,1.);return q.xyz/q.w;}
   void main(){vec3 o=P(u);float z=-o.z;if(z>150.){gl_FragColor=vec4(1.);return;}vec3 a=P(u+vec2(p.x,0.))-o,a2=o-P(u-vec2(p.x,0.)),b=P(u+vec2(0.,p.y))-o,b2=o-P(u-vec2(0.,p.y));if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 n=normalize(cross(a,b));float r=mix(.16,3.2,smoothstep(1.,55.,z)),R=min(r*k/z,.16),f=fract((mod(floor(gl_FragCoord.x),4.)*4.+mod(floor(gl_FragCoord.y),4.))*.618034)*6.283,s=0.;
   for(int i=0;i<14;i++){float t=(float(i)+.5)/14.;vec2 w=vec2(cos(f+float(i)*2.4),sin(f+float(i)*2.4))*R*sqrt(t);w.x*=p.x/p.y;vec3 v=P(u+w)-o;float e=dot(v,v);s+=max(dot(v,n)-.012*z*.12-.004,0.)/(e+.012*r)*smoothstep(r*r*2.6,r*r*.6,e)*r;}
   gl_FragColor=vec4(vec3(mix(pow(max(1.-s/14.*1.5,0.),1.35),1.,smoothstep(70.,150.,z))),1.);}`, { d: { value: A.depthTexture }, ip: { value: new T.Matrix4 }, p: v2(), k: { value: 1 } });
  const suav = mk('varying vec2 u;uniform sampler2D t,d;uniform vec2 p;float L(vec2 c){float z=texture2D(d,c).r;return .24/(1.00003-z);}void main(){float z=L(u),s=0.,w=0.;for(int x=-2;x<2;x++)for(int y=-2;y<2;y++){vec2 c=u+(vec2(x,y)+.0)*p;float e=exp(-abs(L(c)-z)/z*18.);s+=texture2D(t,c).r*e;w+=e;}gl_FragColor=vec4(vec3(s/w),1.);}', { t: tx(), d: { value: A.depthTexture }, p: v2() });
  const rayo = mk('varying vec2 u;uniform sampler2D t,d;uniform vec2 s;uniform float k;void main(){vec2 v=(s-u)/30.,c=u;float f=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));c+=v*f;vec3 a=vec3(0.);float w=1.;for(int i=0;i<30;i++){float z=step(.99999,texture2D(d,c).r);a+=min(texture2D(t,c).rgb,vec3(3.))*z*w;w*=.955;c+=v;}gl_FragColor=vec4(a/30.*k*smoothstep(1.1,.0,length((s-u)*vec2(1.6,1.))),1.);}', { t: tx(), d: { value: A.depthTexture }, s: v2(), k: { value: 0 } });
  /* Luz volumétrica: se recorre cada rayo de la cámara preguntándole al mapa de sombras si ese punto del aire está iluminado; las lámparas suman su halo con una integral exacta */
  const NL = 10, vol = mk(`varying vec2 u;uniform sampler2D d,sm;uniform mat4 ip,iv,mm;uniform vec3 cp,sd,sc;uniform float k,R,tt,hay;uniform vec4 lp[${NL}];uniform vec3 lc[${NL}];uniform vec4 hp[${NH}],hd[${NH}];uniform vec3 hc[${NH}];float hs(vec3 p){return .62+.38*sin(p.x*1.3+tt*.5+sin(p.z*1.1)*2.)*sin(p.y*1.2-tt*.4);}
   float dz(vec2 c){return dot(texture2D(sm,c),vec4(1.,1./256.,1./65536.,1./16777216.)*(255./256.));}
   void main(){float zd=texture2D(d,u).r;vec4 q=ip*vec4(u*2.-1.,zd*2.-1.,1.);vec3 vp=q.xyz/q.w;float L=length(vp);vec3 rd=normalize((iv*vec4(vp,0.)).xyz);if(zd>.99999)L=400.;vec3 c=vec3(0.);float f=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));
   if(k>.001&&hay>.5){float M=min(L,62.),st=M/22.,s=0.;for(int i=0;i<22;i++){vec3 p=cp+rd*(float(i)+f)*st;vec4 a=mm*vec4(p,1.);vec3 e=a.xyz/a.w;float l=(e.x<0.||e.x>1.||e.y<0.||e.y>1.)?1.:step(e.z-.0009,dz(e.xy));float al=length(p)-R;s+=l*exp(-max(al,0.)/16.)*(.72+.28*sin(p.x*.23+tt*.21+sin(p.z*.19)*2.)*sin(p.y*.21-tt*.13));}float m=max(dot(rd,sd),0.);c+=sc*s*st*k*(.16+.34*m*m+1.5*pow(m,12.));}
   for(int i=0;i<${NL};i++){if(lp[i].w<=0.)continue;vec3 o=cp-lp[i].xyz;float b=dot(rd,o),h=1./sqrt(max(dot(o,o)-b*b,.012)),a=(atan((min(L,120.)+b)*h)-atan(b*h))*h;c+=lc[i]*a*lp[i].w;}for(int i=0;i<${NH};i++){if(hp[i].w<=0.)continue;vec3 o=hp[i].xyz-cp;float tc=dot(o,rd),dm=length(o-rd*tc);if(dm>17.)continue;float a0=max(tc-15.,.1),a1=min(tc+15.,L);if(a1<=a0)continue;float st=(a1-a0)/14.,s=0.;for(int j=0;j<14;j++){vec3 x=cp+rd*(a0+(float(j)+f)*st),v=x-hp[i].xyz;float l=length(v),q=dot(v/max(l,.01),hd[i].xyz);s+=smoothstep(hd[i].w,mix(hd[i].w,1.,.55),q)*smoothstep(17.,6.,l)/(1.+l*l*.16)*hs(x);}c+=hc[i]*s*st*hp[i].w;}gl_FragColor=vec4(min(c,vec3(3.)),1.);}`, { hp: { value: [...Array(NH)].map(() => new T.Vector4(0, 0, 0, 0)) }, hd: { value: [...Array(NH)].map(() => new T.Vector4(0, 0, 1, 1)) }, hc: { value: [...Array(NH)].map(() => new T.Color) }, d: { value: A.depthTexture }, sm: tx(), ip: { value: new T.Matrix4 }, iv: { value: new T.Matrix4 }, mm: { value: new T.Matrix4 }, cp: { value: V() }, sd: { value: V() }, sc: { value: new T.Color }, k: { value: 0 }, R: { value: 600 }, tt: uT, hay: { value: 0 }, lp: { value: [...Array(NL)].map(() => new T.Vector4(0, 0, 0, 0)) }, lc: { value: [...Array(NL)].map(() => new T.Color) } });
  const fin = mk(`varying vec2 u;vec2 U_;uniform float ca;uniform vec4 pj;uniform mat4 mb;uniform float mk;uniform sampler2D hm,an;void lente(){vec2 d=u-.5;U_=.5+d*(1.+ca*10.*(dot(d,d)-.5));}
#define u U_
${OLAS}uniform mat4 pm,vm;uniform sampler2D vo;uniform vec3 gS,gL,e1,e2;uniform float con,sat,RR;uniform sampler2D t,b,b2,o,ra,d;uniform vec2 p;uniform float dano,vel,negro,blanco,kao,seg,foco,aper,nie,fl,tt;uniform mat4 ip,iv;uniform vec3 nc,sc,sd,cp;uniform vec2 sp;
   float h21(vec2 q){return fract(sin(dot(q,vec2(12.9,78.2)))*43758.5);}float zl(vec2 c){vec4 q=ip*vec4(c*2.-1.,texture2D(d,c).r*2.-1.,1.);return -q.z/q.w;}float coc(float z){return clamp(abs(1./foco-1./max(z,.02))*aper,0.,1.);}
   vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
   vec3 vpos(vec2 c){vec4 q=ip*vec4(c*2.-1.,texture2D(d,c).r*2.-1.,1.);return q.xyz/q.w;}
   vec3 espejo(vec3 c,float a){vec3 P=vpos(u);vec3 w=(iv*vec4(P,1.)).xyz,U=normalize(w),N=U;float ru=0.;if(a<.35){vec2 l=vec2(dot(w,e1),dot(w,e2));float E=.12,h=olas(l,tt),k=smoothstep(90.,6.,length(P))*.05;N=normalize(U-(e1*(olas(l+vec2(E,0.),tt)-h)+e2*(olas(l+vec2(0.,E),tt)-h))/E*k);}
    vec3 n=normalize((vm*vec4(N,0.)).xyz),v=normalize(P),rr=reflect(v,n);if(rr.z>.6)return c;float F=mix(a<.35?.05:.10,1.,pow(1.-max(dot(-v,n),0.),a<.35?4.:3.));float s=.07;vec3 q=P;vec3 res=c;float hit=0.;vec2 uvh=vec2(0.);for(int i=0;i<56;i++){float t0=s;q+=rr*t0;s=min(s*1.085,2.6);vec4 e=pm*vec4(q,1.);vec2 k=e.xy/e.w*.5+.5;if(e.w<0.||k.x<0.||k.x>1.||k.y<0.||k.y>1.)break;float z=vpos(k).z,df=z-q.z;if(df>0.&&df<t0*1.8+.12+length(q)*.012){for(int m=0;m<6;m++){q-=rr*t0*.5;t0*=.5;vec4 g=pm*vec4(q,1.);vec2 kk=g.xy/g.w*.5+.5;if(vpos(kk).z>q.z){k=kk;}else q+=rr*t0;}uvh=k;hit=1.;break;}}
    if(hit>.5){vec2 b=abs(uvh-.5)*2.;float f=smoothstep(1.,.75,max(b.x,b.y));vec3 h=min(texture2D(t,uvh).rgb,vec3(6.));if(a>.35){h=h*.4+.2*(texture2D(t,uvh+vec2(0.,.006)).rgb+texture2D(t,uvh-vec2(0.,.006)).rgb+texture2D(t,uvh+vec2(.003,0.)).rgb);}res=mix(c,h*(a<.35?vec3(.86,.97,1.):vec3(1.)),F*f*.92*smoothstep(.6,.1,rr.z)*smoothstep(60.,30.,length(q-P)));}return res;}
   void main(){lente();vec2 dc=u-.5;float r=dot(dc,dc);vec4 c4=texture2D(t,u);vec3 c=c4.rgb;if(c4.a<.7&&c4.a>.1&&texture2D(d,u).r<.9999&&con>0.)c=espejo(c,c4.a);float cc=0.;if(aper>0.){float z0=zl(u);cc=coc(z0);vec3 a=c;float w=1.,g=h21(gl_FragCoord.xy)*6.28,asp=p.x/p.y;for(int i=0;i<26;i++){float q=sqrt((float(i)+.5)/26.),an=float(i)*2.4+g*.35;vec2 o=vec2(cos(an)*asp,sin(an))*q*.021;vec2 k=u+o*max(cc,.55);float z=zl(k),e=coc(z);float m=z>z0+.05?smoothstep(0.,.25,min(e,cc)):smoothstep(q*.5,q*.5+.2,e*(cc>.05?1.:.7));vec3 x=min(texture2D(t,k).rgb,vec3(9.));m*=1.+dot(x,vec3(.12));a+=x*m;w+=m;}c=a/w;}vec3 n=(texture2D(t,u+vec2(p.x,0.)).rgb+texture2D(t,u-vec2(p.x,0.)).rgb+texture2D(t,u+vec2(0.,p.y)).rgb+texture2D(t,u-vec2(0.,p.y)).rgb)*.25;c=max(c+clamp(c-n,-.25,.25)*.45*(1.-smoothstep(.0,.15,cc)),0.);{vec2 mv=vec2(0.);if(mk>.0){vec3 P=vpos(u);vec4 q=mb*vec4(P,1.);mv=(u-(q.xy/q.w*.5+.5))*mk;float cu=length((P-pj.xyz)*vec3(1.,.62,1.));mv*=smoothstep(pj.w*.75,pj.w*1.25,cu);float l=length(mv);mv*=min(1.,.030/max(l,1e-5));}mv+=dc*.030*vel;if(dot(mv,mv)>1e-6&&cc<.2){float j=h21(gl_FragCoord.xy)-.5,w9=1.;vec3 s=c;for(int i=0;i<9;i++){vec2 k=u+mv*((float(i)+.5+j)/9.-.5);vec3 Q=vpos(k);float y=smoothstep(pj.w*.8,pj.w,length((Q-pj.xyz)*vec3(1.,.62,1.)));s+=min(texture2D(t,k).rgb,vec3(14.))*y;w9+=y;}c=s/w9;}if(ca>.0001){vec2 o=dc*r*ca*1.6;c.r+=texture2D(t,u+o).r-c4.r;c.b+=texture2D(t,u-o).b-c4.b;c=max(c,0.);}}
   float l=max(c.r,max(c.g,c.b));c*=mix(1.,mix(texture2D(o,u).r,1.,smoothstep(1.,2.6,l)),kao);
   if(nie>.001){float zd=texture2D(d,u).r;vec4 q=ip*vec4(u*2.-1.,zd*2.-1.,1.);vec3 vp=q.xyz/q.w;float L=length(vp);vec3 rd=normalize((iv*vec4(vp,0.)).xyz);L=min(L,zd>.99999?520.:900.);vec3 wp=cp+rd*L;float a0=length(cp)-RR-3.,a1=length(wp)-RR-3.;float H=7.5,x0=exp(-clamp(a0,-9.,200.)/H),x1=exp(-clamp(a1,-9.,200.)/H),am=length(cp+rd*L*.5)-RR-3.,xm=exp(-clamp(am,-9.,200.)/H);float on=.72+.5*sin(wp.x*.021+tt*.05+sin(wp.z*.033-tt*.03)*1.7)*sin(wp.z*.017-tt*.04);float f=1.-exp(-L*(x0+4.*xm+x1)/6.*nie*mix(1.,on,smoothstep(25.,90.,L))*smoothstep(3.,40.,L));float m=max(dot(rd,sd),0.);c=mix(c,nc+sc*(pow(m,6.)*.55+pow(m,40.)*.9),f*.86);}
   {vec4 h=texture2D(hm,u);c=c*(1.-h.a)+h.rgb;}c+=texture2D(ra,u).rgb+texture2D(vo,u).rgb;{vec3 a=texture2D(an,u).rgb;c+=a*vec3(.30,.52,1.)*ca*60.;}c+=texture2D(b,u).rgb*.42+texture2D(b2,u).rgb*.5*(1.+ca*70.*smoothstep(.52,.8,.5+.5*sin(u.x*37.+sin(u.y*29.)*3.)*sin(u.y*41.+sin(u.x*23.)*2.)));if(fl>.01){vec2 a=vec2(p.y/p.x,1.),q=(u-sp)*a;float v=0.;for(int i=0;i<5;i++)v+=step(.99999,texture2D(d,clamp(sp+vec2(float(i-2)*.004,float(i%2)*.006),0.,1.)).r);v=(sp.x<-.05||sp.x>1.05||sp.y<-.05||sp.y>1.05)?0.:v*.2;v=mix(v,1.,step(1.5,fl))*min(fl,1.6);
    c+=sc*v*(exp(-abs(q.y)*150.)*exp(-abs(q.x)*2.4)*.55*vec3(.55,.75,1.25)+exp(-abs(q.y)*600.)*exp(-abs(q.x)*1.1)*.6);vec2 e=(vec2(.5)-sp)*a;for(int i=0;i<5;i++){float k=float(i)*.42+.55,w=.022+.035*fract(float(i)*2.7);float x=length(q-e*k);c+=v*(smoothstep(w,w*.5,x)*.012+smoothstep(.006,.0,abs(x-w))*.012)*mix(vec3(1.,.55,.3),vec3(.35,.9,1.),fract(float(i)*.37));}c+=v*smoothstep(.02,0.,abs(length(q)-.34))*.018*vec3(1.,.6,.35);}
   c=aces(c*.96);c=pow(c,vec3(1./2.2));
   float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g),c,sat);c=mix(c,c*c*(3.-2.*c),abs(con));{float so=1.-smoothstep(0.,.5,g),lu=smoothstep(.42,1.,g);c=c*(1.+gL*lu*.55)+gS*so*(.35+g);c=max(c,0.);}c*=1.-r*.7;c+=(fract(sin(dot(gl_FragCoord.xy+seg,vec2(12.9,78.2)))*43758.5)-.5)*.009;c=mix(c,vec3(.75,.04,.10),dano*smoothstep(.08,.5,r));c=mix(c,vec3(1.,.97,.92),blanco);gl_FragColor=vec4(c*(1.-negro),1.);}`, { hm: tx(), an: tx(), ca: { value: .006 }, mk: { value: 0 }, pj: { value: new T.Vector4(0, 0, 0, 1) }, mb: { value: new T.Matrix4 }, t: tx(), b: tx(), b2: tx(), o: tx(), ra: tx(), p: v2(), dano: { value: 0 }, vel: { value: 0 }, negro: { value: 0 }, blanco: { value: 0 }, d: { value: A.depthTexture }, foco: { value: 4 }, aper: { value: 0 }, nie: { value: 0 }, fl: { value: 0 }, tt: uT, ip: { value: new T.Matrix4 }, iv: { value: new T.Matrix4 }, nc: { value: new T.Color }, sc: { value: new T.Color('#ffd9ae') }, sd: { value: V(0, 1, 0) }, cp: { value: V() }, sp: v2(), pm: { value: cam.projectionMatrix }, vm: { value: cam.matrixWorldInverse }, vo: tx(), gS: { value: new T.Color(-.01, .01, .04) }, gL: { value: new T.Color(.05, .02, -.04) }, con: { value: .35 }, sat: { value: 1.16 }, RR: { value: 600 }, e1: { value: V(1, 0, 0) }, e2: { value: V(0, 0, 1) }, kao: { value: 1 }, seg: { value: 0 } });
  const pinta = (m, dst) => { q.material = m; R.setRenderTarget(dst); R.render(esc, oc) }, sp = V(), pd = V();
  return { u: fin.uniforms, vol: vol.uniforms, NL, kVol: 1, escala: 1, sol: V(0, 1, 0), fza: 0, brilloSol: 0, flP: null, flK: 0,
    medir() { const w = innerWidth, h = innerHeight, k = Math.min(devicePixelRatio || 1, TACTIL ? 1.5 : 2) * this.escala * CAL.esc; R.setPixelRatio(k); R.setSize(w, h, false); const W = Math.max(8, w * k | 0), H = Math.max(8, h * k | 0), S2 = (i, d) => B[i].setSize(Math.max(1, W / d | 0), Math.max(1, H / d | 0)); A.setSize(W, H); S2(0, 4); S2(1, 4); S2(2, 16); S2(3, 16); S2(4, 2); S2(5, 2); S2(6, 4); S2(7, 3); S2(8, 3); S2(9, TACTIL ? 4 : 2); S2(10, 4); S2(11, 4); cam.aspect = w / h; cam.updateProjectionMatrix(); fx.m.material.uniforms.h.value = H * .8 },
    pinta() {
      R.setRenderTarget(A); R.render(S, cam); const px = (m, r) => m.uniforms.p.value.set(1 / r.width, 1 / r.height);
      fin.uniforms.kao.value = CAL.ao; if (CAL.ao) { ao.uniforms.ip.value.copy(cam.projectionMatrixInverse); px(ao, B[4]); ao.uniforms.k.value = cam.projectionMatrix.elements[5] * .5; pinta(ao, B[4]); suav.uniforms.t.value = B[4].texture; px(suav, B[4]); pinta(suav, B[5]) } fin.uniforms.o.value = B[5].texture;
      cam.getWorldDirection(pd); const f = pd.dot(this.sol); sp.copy(cam.position).addScaledVector(this.sol, 500).project(cam); rayo.uniforms.k.value = f > .1 && CAL.rayos ? this.fza * suave(.1, .55, f) : 0; rayo.uniforms.t.value = A.texture; rayo.uniforms.s.value.set(sp.x * .5 + .5, sp.y * .5 + .5); pinta(rayo, B[6]); fin.uniforms.ra.value = B[6].texture;
      { const U = vol.uniforms, sh = sol.shadow.map; if (CAL.rayos) { U.ip.value.copy(cam.projectionMatrixInverse); U.iv.value.copy(cam.matrixWorld); U.cp.value.copy(cam.position); U.sd.value.copy(this.sol); U.sm.value = sh ? sh.texture : null; U.hay.value = sh ? 1 : 0; U.mm.value.copy(sol.shadow.matrix); pinta(vol, B[7]); borra.uniforms.t.value = B[7].texture; borra.uniforms.p.value.set(1 / B[7].width, 0); pinta(borra, B[8]); borra.uniforms.t.value = B[8].texture; borra.uniforms.p.value.set(0, 1 / B[7].height); pinta(borra, B[7]) } else { R.setRenderTarget(B[7]); R.clear() } fin.uniforms.vo.value = B[7].texture }
      { const F = fin.uniforms; F.ip.value.copy(cam.projectionMatrixInverse); F.iv.value.copy(cam.matrixWorld); F.cp.value.copy(cam.position); F.sd.value.copy(this.sol); let fl = this.brilloSol; if (this.flP) { sp.copy(this.flP).project(cam); fl = pd.dot(_d.copy(this.flP).sub(cam.position)) > 0 ? this.flK : 0 } else fl *= suave(.05, .4, f); F.sp.value.set(sp.x * .5 + .5, sp.y * .5 + .5); F.fl.value = fl; if (!CAL.rayos) F.aper.value = 0 }
      { const hay = typeof HUMOS != 'undefined' && HUMOS.pinta(A, B[9]); fin.uniforms.hm.value = brillo.uniforms.hm.value = B[9].texture } brillo.uniforms.t.value = A.texture; px(brillo, A); pinta(brillo, B[0]); const bl = (a, b, src) => { borra.uniforms.t.value = src.texture; borra.uniforms.p.value.set(1 / a.width, 0); pinta(borra, b); borra.uniforms.t.value = b.texture; borra.uniforms.p.value.set(0, 1 / a.height); pinta(borra, a) };
      { let s = B[0]; for (const [k, d] of [[2, 10], [7, 11], [20, 10]]) { borra.uniforms.t.value = s.texture; borra.uniforms.p.value.set(k / B[0].width, 0); pinta(borra, B[d]); s = B[d] } fin.uniforms.an.value = B[10].texture } { const F = fin.uniforms, m = this.pv ||= new T.Matrix4, h = this.p0 ||= cam.position.clone(), d0 = this.d0 ||= pd.clone(), n = performance.now(), dt = Math.min(.1, (n - (this.t0 || n)) / 1000); this.t0 = n; const vp = new T.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); if (CAL.mov && dt > .002 && h.distanceTo(cam.position) < 4 && d0.dot(pd) > .85) { F.mb.value.multiplyMatrices(m, cam.matrixWorld); F.mk.value = lim(.0125 / dt, 0, 1) } else F.mk.value = 0; m.copy(vp); h.copy(cam.position); d0.copy(pd); F.ca.value = CAL.lente ? .006 : 0; if (window.J?.up) { const c = _d.copy(J.pos).addScaledVector(J.up, .85).applyMatrix4(cam.matrixWorldInverse); F.pj.value.set(c.x, c.y, c.z, J.cine ? .01 : J.modo == 'moto' ? 3.2 : 1.55) } } bl(B[0], B[1], B[0]); bl(B[2], B[3], B[0]); bl(B[2], B[3], B[2]); bl(B[2], B[3], B[2]); fin.uniforms.t.value = A.texture; fin.uniforms.b.value = B[0].texture; fin.uniforms.b2.value = B[2].texture; px(fin, A); fin.uniforms.seg.value = performance.now() % 997; pinta(fin, null) } };
})();
