/* UMBRA · motor de luz: cada lámina guarda su color, su forma y su distancia; la luz se calcula en vivo */
window.MOTOR = (() => {
  const cv = document.getElementById('lienzo'), gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' }); if (!gl) return null;
  const A = 16 / 9, VS = `#version 300 es
in vec2 p;out vec2 s;void main(){s=p;gl_Position=vec4(p,0.,1.);}`, FS = `#version 300 es
precision highp float;in vec2 s;out vec4 col;
uniform sampler2D tF,tC,tD,tE,tK;uniform vec2 uH,uPan;uniform float uT,uTan,uFade,uDia,uLam,uAlc,uCer,uModo,uLluvia,uPul,uHaz,uCielo,uRes,uRayo,uAk,uAgua,uAur,uNie,uEm,uFue;uniform vec3 uO,uL,uAim,uDd,uUp,uEx,uEy,uAs;uniform vec3 uHa[3],uHb[3],uPa[3],uPc[3];uniform float uHr[3];uniform int uHn;
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*ns(p);p=p*2.03+7.1;a*=.5;}return v;}
vec2 uvd(vec3 p){vec2 q=p.xy/max(-p.z,.02)/uTan;return vec2(q.x/${A.toFixed(5)},q.y)*.5+.5;}
float dep(vec2 u){return textureLod(tD,vec2(u.x,1.-u.y),0.).r;}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 cielo(vec3 d){if(uAgua>.5)d.z=abs(d.z);float al=smoothstep(-.05,.65,d.z);vec2 c=d.xy/max(.10,d.z+.16)*1.3;float n=fb(c*.9+vec2(uT*.010,uT*.004)),n2=fb(c*3.1+n*2.2-uT*.006);float nu=smoothstep(.34,.82,n*.70+n2*.36);
 vec3 no=mix(vec3(.030,.034,.050),vec3(.006,.009,.018),al),di=mix(vec3(.80,.72,.62),vec3(.20,.38,.66),pow(al,.7));vec3 k=mix(no,di*1.05,clamp(uDia*2.,0.,1.));
 vec3 nn=mix(vec3(.052,.050,.060),vec3(.92,.90,.88),clamp(uDia*2.,0.,1.))*(.55+.75*n2);k=mix(k,nn,nu*.85);
 float es=smoothstep(.992,1.,hs(floor(d.xy/max(.2,d.z)*190.)))*step(.05,d.z);k+=es*(1.-nu)*(1.-clamp(uDia*6.,0.,1.))*vec3(.8,.85,1.)*.5;
 float an=fb(vec2(d.x*2.6+uT*.02,d.z*.7+uT*.01)),cu=smoothstep(.34,.86,an)*smoothstep(-.02,.22,d.z)*smoothstep(1.05,.25,d.z);k+=uAur*cu*(1.-nu*.75)*mix(vec3(.06,.26,.16),vec3(.34,.030,.050),smoothstep(.02,.20,d.z))*(.72+.28*sin(d.x*11.+an*7.+uT*.25));
 k+=uRayo*(.25+1.4*nu)*vec3(.62,.70,1.);
 if(uAk>.001){float an=acos(clamp(dot(d,normalize(uAs)),-1.,1.));float dis=smoothstep(.062,.054,an);k+=uAk*(vec3(1.,.72,.38)*.95*exp(-an*4.2)+vec3(1.,.86,.62)*.30*exp(-pow((an-.384)/.018,2.))+vec3(1.,.93,.78)*dis*5.);}
 return k*uCielo;}
void main(){
 vec2 q=s*uH+uPan;vec3 r=normalize(vec3(q.x*uTan*${A.toFixed(5)},q.y*uTan,-1.));
 float t0=0.,t=dep(q*.5+.5);vec3 P;{float a=1./.28,b=1./225.,ta=.28;for(int i=1;i<=14;i++){float k=float(i)/14.;t=1./mix(a,b,1.-pow(1.-k,1.8));P=uO+r*t;t0=ta;if(length(P)>=dep(uvd(P)))break;ta=t;}for(int i=0;i<7;i++){float m=(t0+t)*.5;P=uO+r*m;if(length(P)>=dep(uvd(P)))t=m;else t0=m;}P=uO+r*t;}
 vec2 u=uvd(P);vec2 tu=vec2(u.x,1.-u.y);float borde=smoothstep(0.,.012,min(min(u.x,1.-u.x),min(u.y,1.-u.y)));
 vec3 f=texture(tF,tu).rgb;vec2 nx=f.rg*2.-1.;vec3 N=vec3(nx,sqrt(max(0.,1.-dot(nx,nx))));N=normalize(N);float D=length(P);vec3 al=pow(texture(tC,tu,-.4).rgb,vec3(2.2));float tie=smoothstep(.35,.65,f.b);
 float nu=N.x*uEx.z+N.y*uEy.z+N.z*uUp.z;vec4 K=texture(tK,tu);al*=1.-K.b*.6;
 vec3 l=uL-P;float rr=length(l);l/=rr;float nl=max(dot(N,l),0.);
 float ang=dot(-l,normalize(uAim-uL));float cono=smoothstep(uCer,mix(uCer,1.,.72),ang);cono*=.80+.20*smoothstep(.965,.995,ang)+.05*sin(ang*150.);float hal=smoothstep(-.2,1.,ang);
 float som=1.;if(tie>.02&&cono+hal>.02){float j=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy)+floor(fract(uT)*8.)*5.588,vec2(.06711056,.00583715))));vec3 S0=P+N*.02;float oc=0.;for(int i=0;i<16;i++){float k=(float(i)+.25+.5*j)/16.;k=k*k*.94+.012;vec3 S=mix(S0,uL,k);if(S.z>-.05)break;vec2 us=uvd(S);if(us.x<0.||us.x>1.||us.y<0.||us.y>1.)break;float ds=dep(us),ls=length(S);oc=max(oc,smoothstep(.02,.16,ls-ds-.014*ls)*(1.-smoothstep(.22,.75,ls-ds)));}som=1.-oc*.90;}
 float at=1./(1.+rr*rr*uAlc),lz=uLam*uPul*(cono*3.4+hal*.13)*at;
 vec3 tin=uModo<.5?vec3(1.,.80,.54):uModo<1.5?vec3(1.,.10,.05):uModo<2.5?vec3(.24,.10,.85):vec3(.82,.92,1.);
 vec3 h=normalize(l-normalize(P));float br=pow(max(dot(N,h),0.),42.)*(.18+.9*uLluvia*smoothstep(.6,.95,nu));
 vec3 L=tin*lz*som*(nl*.92+.08+0.*rr);
 float ho=nu*.5+.5;vec3 nocheA=mix(vec3(.026,.024,.028),vec3(.040,.050,.078),ho)*uFue;L+=nocheA*(1.-clamp(uDia*1.6,0.,1.));
 L+=uDia*(mix(vec3(.30,.27,.24),vec3(.52,.62,.76),ho)*1.15+vec3(1.25,1.08,.84)*max(dot(N,uDd),0.)*1.15);
 L+=uAur*vec3(.040,.008,.013)*ho;
 for(int i=0;i<3;i++){if(uPc[i].r<=0.)continue;vec3 a=uPa[i]-P;float d=length(a);a/=d;L+=uPc[i]*(max(dot(N,a),0.)*.85+.15)/(1.+d*d*.35);}
 L+=uRayo*vec3(.60,.72,1.)*(.18+.95*max(dot(N,normalize(uEy+vec3(.3,.2,.5))),0.));
 float hz=0.,mancha=0.;if(uHaz>.001){for(int h=0;h<3;h++){if(h>=uHn)break;vec3 A=uHa[h],B=uHb[h];float rh=uHr[h];vec3 ab=B-A;float Lg=length(ab);ab/=Lg;vec3 w=uO-A;float b=dot(r,ab),d=dot(r,w),e=dot(ab,w);float den=max(1e-4,1.-b*b),tc=(b*e-d)/den,sc=(e-b*d)/den;sc=clamp(sc,0.,Lg);tc=max(dot(A+ab*sc-uO,r),0.);tc=min(tc,length(P-uO));float di=length(uO+r*tc-A-ab*sc);float R=rh*(.22+.55*sc/Lg);hz+=uHaz*exp(-di*di/(R*R))*(.55+.45*ns(vec2(sc*3.-uT*.12,di*30.)));if(h==uHn-1){vec3 v=P-B;v-=ab*dot(v,ab)*.1;mancha=uHaz*(1.-smoothstep(rh*.82,rh*1.08,length(v)));L+=vec3(1.,.86,.62)*(mancha*5.+uHaz*1.1*exp(-dot(P-B,P-B)*.38)*max(0.,.3+dot(N,normalize(B-P))+.4));}}}
 vec3 c=al*L+tin*lz*som*br*.55;
 c+=pow(texture(tE,tu).rgb,vec3(2.2))*3.*uEm;
 {float ne=1.-exp(-max(0.,D-4.)*uNie);vec3 cn=mix(vec3(.020,.024,.036),vec3(.62,.66,.70),clamp(uDia*1.7,0.,1.))+uRayo*vec3(.12,.14,.2)+uAur*vec3(.016,.004,.006);c=mix(c,cn,ne*tie);}
 if(tie<.99){vec3 dir=normalize(uEx*r.x+uEy*r.y+uUp*r.z);c=mix(cielo(dir),c,tie);}
 float uvv=uModo>1.5&&uModo<2.5?K.r*clamp(cono*uLam*1.6/(1.+rr*rr*.12),0.,1.):0.;c=mix(c,vec3(.10,1.25,.55),uvv*.9)+vec3(.02,.20,.09)*uvv;
 c+=vec3(1.,.55,.16)*K.g*(.85+.15*sin(uT*3.1)*sin(uT*7.3));
 {vec3 ap=normalize(uAim-uL);vec3 w=uO-uL;float acc=0.;float mx=min(length(P-uO),9.);for(int i=0;i<6;i++){float k=(float(i)+hs(gl_FragCoord.xy+9.+fract(uT)*31.))/6.*mx;vec3 S=uO+r*k-uL;float d=length(S);acc+=smoothstep(uCer,1.,dot(S/d,ap))/(1.+d*d*.5);}c+=tin*acc/6.*uLam*uPul*(.030+.05*uLluvia)*(.7+.6*ns(s*3.+uT*.1));}
 c+=vec3(1.,.80,.46)*hz*.95+vec3(1.,.88,.62)*mancha*.6;
 for(int i=0;i<3;i++){float k=float(i);vec2 z=(s*vec2(uRes,1.)+uPan*.6)*(7.+k*6.)+vec2(sin(uT*.13+k)*.5,uT*(.10+k*.05));vec2 id=floor(z),fr=fract(z)-.5;float h=hs(id+k*17.);vec2 of=vec2(h-.5,fract(h*7.7)-.5)*.7;float d=length(fr-of);float b=step(.78,h)*smoothstep(.06,.0,d)*(.5+.5*sin(uT*(.7+h)+h*40.));c+=tin*b*(cono*uLam*.05+hz*.9)*(1.-uLluvia);}
 if(uLluvia>0.){vec2 ma=(uvd(uAim)*2.-1.-uPan)/uH;for(int i=0;i<4;i++){float k=float(i);vec2 z=s*vec2(uRes,1.)*(4.+k*3.6);z.x+=z.y*.09;z.y+=uT*(19.-k*2.6);z.y*=.14;vec2 id=floor(z*vec2(7.,1.));float h=hs(id+k*7.);vec2 fr=fract(z*vec2(7.,1.));float gota=step(.86,h)*smoothstep(.13,.0,abs(fr.x-.5))*smoothstep(0.,.35,fr.y)*smoothstep(.8,.3,fr.y);c+=mix(vec3(.62,.70,.85),tin,.4)*gota*uLluvia*(.022+.16*exp(-dot(s-ma,s-ma)*2.2)+uRayo*.12+uDia*.05);}}
 c*=uFade;c*=1.25;c=aces(c);c=pow(c,vec3(1./2.2));
 float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g),c,.94);c=mix(c,c*c*(3.-2.*c),.30);c+=vec3(-.008,.002,.014)*(1.-smoothstep(0.,.4,g))*uFade;
 float vi=1.-.50*smoothstep(.55,1.55,length(s*vec2(1.,.92)));c*=vi*mix(1.,borde,.9);c+=(hs(gl_FragCoord.xy+fract(uT*1.7)*99.)-.5)*.020;
 col=vec4(max(c,0.),1.);}`;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(o)); return o };
  let pr, U; const arma = () => { pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(pr)); gl.useProgram(pr); U = {}; const n = gl.getProgramParameter(pr, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(pr, i); U[a.name] = gl.getUniformLocation(pr, a.name) } const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const l = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);['tF', 'tC', 'tD', 'tE', 'tK'].forEach((k, i) => gl.uniform1i(U[k], i)) };
  arma(); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  const tex = mip => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); return t };
  const img = u => new Promise((ok, no) => { const i = new Image; i.onload = () => ok(i); i.onerror = () => no(Error('falta ' + u)); i.src = u });
  const fb = new Float32Array(1), ib = new Uint32Array(fb.buffer), half = v => { fb[0] = v; const x = ib[0]; return ((x >> 16) & 0x8000) | Math.max(0, ((x >> 13) & 0x3ffff) - 0x1c000) };
  const LAM = {}; let uso = 0;
  const carga = n => LAM[n] ||= (async () => { const V = VISTAS[n], [a, b, d, e] = await Promise.all([img(`v/${n}_f.webp`), img(`v/${n}_c.webp`), img(`v/${n}_d.png`), V.luz ? img(`v/${n}_e.webp`) : null]), o = { n, V, tan: Math.tan(V.fov * Math.PI / 360) };
    o.F = tex(true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, a); gl.generateMipmap(gl.TEXTURE_2D); o.C = tex(true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, b); gl.generateMipmap(gl.TEXTURE_2D); o.E = tex(); e ? gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, e) : gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, 1, 1, 0, gl.RGB, gl.UNSIGNED_BYTE, new Uint8Array(3));
    const c = document.createElement('canvas'); c.width = d.width; c.height = d.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(d, 0, 0); const p = x.getImageData(0, 0, c.width, c.height).data, N = c.width * c.height, h = new Uint16Array(N); o.dw = c.width; o.dh = c.height; o.dd = new Float32Array(N); for (let i = 0; i < N; i++) { const q = (p[i * 4] * 256 + p[i * 4 + 1] + 8) / 65535; o.dd[i] = q * q * 220; h[i] = half(o.dd[i]) } o.D = tex(); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, c.width, c.height, 0, gl.RED, gl.HALF_FLOAT, h);
    o.K = tex(); o.kc = document.createElement('canvas'); o.kc.width = 1280; o.kc.height = 720; marca(o, null); return o })().catch(e => { delete LAM[n]; throw e });
  const marca = (o, f) => { const c = o.kc.getContext('2d'); c.globalCompositeOperation = 'source-over'; c.fillStyle = '#000'; c.fillRect(0, 0, 1280, 720); c.globalCompositeOperation = 'lighter'; f && f(c, P => { const q = pro(o, P); return [(q[0] * .5 + .5) * 1280, (.5 - q[1] * .5) * 720] }); gl.bindTexture(gl.TEXTURE_2D, o.K); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, o.kc) };
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cam = (o, P) => { const e = P.map((v, i) => v - o.V.ojo[i]); return o.V.ejes.map(x => dot(e, x)) }, pro = (o, P, O = [0, 0, 0]) => { const c = cam(o, P).map((v, i) => v - O[i]); return [c[0] / -c[2] / o.tan / A, c[1] / -c[2] / o.tan, -c[2]] };
  const M = { cv, gl, LAM, carga, marca, act: null, o: [0, 0, 0], pan: [0, 0], aim: [0, 0], ap: [0, 0], modo: 0, dia: 0, lam: 1, alc: .20, cer: .80, fade: 0, lluvia: 0, pul: 1, haz: 0, dd: [.4, -.5, .7], rayos: [], ola: 0, rayo: 0, sol: 0, solD: [0, 1, .2], agua: 0, cielo: 1, aur: 0, nie: 0, em: 1, amb: 1, luces: [], zoom: 1.10, esc: 1, H: [1, 1] };
  let W = 0, H = 0; M.mide = () => { const d = Math.min(devicePixelRatio || 1, 2), w = innerWidth, h = innerHeight; let e = Math.min(d, 1920 / Math.max(w, h * A)) * M.esc; cv.width = W = Math.max(2, Math.round(w * e)); cv.height = H = Math.max(2, Math.round(h * e)); gl.viewport(0, 0, W, H) }; addEventListener('resize', M.mide); M.mide();
  M.marco = () => { const as = innerWidth / innerHeight, k = Math.max(1, as / A), hy = 1 / (k * M.zoom); M.H = [as / A * hy, hy]; return [1 - M.H[0], 1 - M.H[1]] };
  /* de pantalla a lámina y de regreso */
  M.aLam = (x, y) => [(x / innerWidth * 2 - 1) * M.H[0] + M.pan[0], (1 - y / innerHeight * 2) * M.H[1] + M.pan[1]];
  M.pant = P => { const q = pro(M.act, P, M.o); return [((q[0] - M.pan[0]) / M.H[0] * .5 + .5) * innerWidth, (.5 - (q[1] - M.pan[1]) / M.H[1] * .5) * innerHeight, q[2]] };
  M.hondo = (u, v) => { const o = M.act, x = Math.min(o.dw - 1, Math.max(0, (u * .5 + .5) * o.dw | 0)), y = Math.min(o.dh - 1, Math.max(0, (.5 - v * .5) * o.dh | 0)); return o.dd[y * o.dw + x] };
  let hz = null; const v3 = (k, v) => gl.uniform3f(U[k], v[0], v[1], v[2]);
  M.pinta = (t, dt) => { const o = M.act; if (o) o.cer ||= (() => { const s = Float32Array.from(o.dd).sort(); return s[s.length * .12 | 0] })(); if (!o || gl.isContextLost()) return; const d = Math.min(M.hondo(...M.aim), 30), r = [M.aim[0] * o.tan * A, M.aim[1] * o.tan, -1], n = Math.hypot(...r), Pa = r.map(v => v / n * d); M.Pa = hz = hz && M.sig !== o ? Pa : hz ? hz.map((v, i) => v + (Pa[i] - v) * Math.min(1, dt * 9)) : Pa; M.sig = o;
    const L = [M.o[0] + .20 + M.ap[0] * .28, M.o[1] - .16 + M.ap[1] * .22, M.o[2] + .06];
    if (M.ciego) return; ['F', 'C', 'D', 'E', 'K'].forEach((k, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, o[k]) }); const E = o.V.ejes, dir = v => E.map(x => dot(v, x)), dn = Math.hypot(...M.dd);
    let dA = Math.min(...[[0, 0], [.14, 0], [-.14, 0], [0, .2], [0, -.2], [.3, .1], [-.3, .1]].map(([i, j]) => M.hondo(M.aim[0] + i, M.aim[1] + j))); M.dA = dA = M.dA ? M.dA + (dA - M.dA) * Math.min(1, dt * 4) : dA; const gan = Math.min(M.top || 6, (1 + dA * dA * M.alc) * .46); gl.uniform2f(U.uH, ...M.H); gl.uniform2f(U.uPan, ...M.pan); for (const [k, v] of [['uT', t % 1000], ['uTan', o.tan], ['uFade', M.fade], ['uDia', M.dia], ['uLam', M.lam * gan], ['uAlc', M.alc], ['uCer', M.cer], ['uModo', M.modo], ['uLluvia', M.lluvia], ['uPul', M.pul], ['uHaz', M.haz], ['uAur', M.aur], ['uNie', M.nie], ['uEm', M.em], ['uFue', M.amb], ['uRayo', M.rayo], ['uAk', M.sol], ['uAgua', M.agua], ['uCielo', M.cielo], ['uRes', innerWidth / innerHeight]]) gl.uniform1f(U[k], v);
    v3('uO', M.o); v3('uL', L); v3('uAim', hz); v3('uDd', dir(M.dd.map(v => v / dn))); { const Q = M.rayos; gl.uniform1i(U['uHn'], Q.length); if (Q.length) { gl.uniform3fv(U['uHa[0]'], Q.flatMap(q => cam(o, q[0]))); gl.uniform3fv(U['uHb[0]'], Q.flatMap(q => cam(o, q[1]))); gl.uniform1fv(U['uHr[0]'], Q.map(q => q[2])) } } v3('uAs', M.solD); { const a = [], c = []; for (let i = 0; i < 3; i++) { const q = M.luces[i]; a.push(...(q ? cam(o, q[0]) : [0, 0, 0])); c.push(...(q ? q[1].map(v => v * (q[2] ?? 1) * (q[3] ? .9 + .1 * Math.sin(t * 11 + i) * Math.sin(t * 7.3) : 1)) : [0, 0, 0])) } gl.uniform3fv(U['uPa[0]'], a); gl.uniform3fv(U['uPc[0]'], c) } v3('uEx', E[0]); v3('uEy', E[1]); v3('uUp', E[2]); gl.drawArrays(gl.TRIANGLES, 0, 3) };
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); M.perdido && M.perdido() }); cv.addEventListener('webglcontextrestored', () => location.reload());
  return M
})();
