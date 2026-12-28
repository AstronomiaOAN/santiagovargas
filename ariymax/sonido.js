/* Música grabada (archivos m_*.mp3) con bucles sin corte. Si un archivo no carga, suena la versión sintetizada de abajo. */
{const L={"casa": 80.0, "final": 96.0, "triste": 43.63636, "espacio": 60.0, "viaje": 27.82609, "lucerna": 34.28571, "cindara": 51.42857, "kai": 30.0, "pyros": 36.92308, "helena": 39.18367, "lumex": 48.0, "voidan": 49.65517, "apertura": 0},B=new Map,pend=new Map;
window.traeTema=n=>{if(B.has(n))return Promise.resolve(B.get(n));if(!pend.has(n))pend.set(n,fetch((window.BASE||'')+'m_'+n+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new(window.OfflineAudioContext||window.webkitOfflineAudioContext)(2,1,44100).decodeAudioData(a)).then(b=>{B.set(n,b);if(B.size>4){for(const k of B.keys())if(k!=n&&k!='casa'){B.delete(k);break}}pend.delete(n);return b}).catch(e=>{pend.delete(n);throw e}));return pend.get(n)};
window.crearAudio=ac=>{const mas=ac.createGain();mas.gain.value=.8;mas.connect(ac.destination);let act=null,cur=null,syn=null,vol=.8,carga=0,falla=0,luegoT=0;
 const baja=(c,s)=>{if(!c)return;c.fin=1;const t=ac.currentTime;c.g.gain.cancelScheduledValues(t);c.g.gain.setTargetAtTime(0,t,s);setTimeout(()=>{try{c.s.stop()}catch(e){}try{c.s.disconnect();c.g.disconnect()}catch(e){}},s*6000)};
 const pon=(b,n,una)=>{const s=ac.createBufferSource(),g=ac.createGain(),t=ac.currentTime,v=cur;s.buffer=b;if(!una){s.loop=true;s.loopStart=.3;s.loopEnd=Math.min(b.duration,.3+L[n])}g.gain.setValueAtTime(una?1:.0001,t);if(!una)g.gain.linearRampToValueAtTime(1,t+1.4);s.connect(g).connect(mas);s.start(0,una?0:.3);cur={s,g,n};const c=cur;s.onended=()=>{if(cur==c)cur=null};baja(v,una?.15:.55)};
 /* Pide un tema y lo pone en cuanto llega. Si falla, suena la versión sintetizada y se vuelve a intentar más tarde. */
 const pide=(n,una)=>{const k=++carga;return traeTema(n).then(b=>{if(act!=n||k!=carga)return;carga=0;falla=0;syn?.mudo(true);pon(b,n,una)}).catch(()=>{if(act!=n||k!=carga)return;carga=0;falla=Date.now();if(L[n]){syn??=crearMusica(ac);syn.mudo(vol==0);syn.tema(n);baja(cur,.5);cur=null}})};
 const A={get act(){return act},get suena(){return!!cur||!!falla},tema(n){if(n==act&&(cur?.n==n||carga||falla))return;clearTimeout(luegoT);act=n;pide(n)},
  una(n,luego){clearTimeout(luegoT);act=n;pide(n,1);luegoT=setTimeout(()=>{if(act==n)A.tema(luego)},14200)},
  volumen(v){vol=v;mas.gain.cancelScheduledValues(ac.currentTime);mas.gain.setTargetAtTime(v,ac.currentTime,.06);syn?.mudo(v==0||!falla)},
  /* Vigila que siempre suene lo que toca */
  vigila(){if(!act||ac.state!='running'||carga)return;if(!cur&&!falla)L[act]?pide(act):0;else if(falla&&Date.now()-falla>15000)pide(act)}};
 const reloj=setInterval(()=>ac.state=='closed'?clearInterval(reloj):A.vigila(),2000);return A}}
/* Versión sintetizada de respaldo */
window.crearMusica=ac=>{
 const mas=ac.createGain(),com=ac.createDynamicsCompressor();mas.gain.value=1.15;mas.connect(com).connect(ac.destination);
 const rev=ac.createConvolver(),L=ac.sampleRate*3.2|0,bf=ac.createBuffer(2,L,ac.sampleRate);for(let c=0;c<2;c++){const d=bf.getChannelData(c);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,2.6)}rev.buffer=bf;const rg=ac.createGain();rg.gain.value=.55;rev.connect(rg).connect(mas);
 const eco=ac.createDelay(1),fb=ac.createGain();eco.delayTime.value=.42;fb.gain.value=.38;eco.connect(fb).connect(eco);eco.connect(rev);eco.connect(mas);
 const rui=ac.createBuffer(1,ac.sampleRate,ac.sampleRate),rd=rui.getChannelData(0);for(let i=0;i<rd.length;i++)rd[i]=Math.random()*2-1;
 const hz=m=>440*2**((m-69)/12);let S=null;
 const env=(o,t,a,v,d,ec=0)=>{const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+d);o.connect(g).connect(S.g);if(ec){const e=ac.createGain();e.gain.value=ec;g.connect(e).connect(S.e)}};
 const osc=(ty,f,t,d,de=0)=>{const o=ac.createOscillator();o.type=ty;o.frequency.value=f;o.detune.value=de;o.start(t);o.stop(t+d+.1);return o};
 const I={
  pad(ms,t,d,v=.05,fc=900,ty='sawtooth'){const f=ac.createBiquadFilter(),g=ac.createGain();f.type='lowpass';f.frequency.setValueAtTime(fc*.5,t);f.frequency.linearRampToValueAtTime(fc,t+d*.5);f.frequency.linearRampToValueAtTime(fc*.5,t+d);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+d*.35);g.gain.linearRampToValueAtTime(.0001,t+d*1.25);for(const m of ms)for(const x of[-7,7])osc(ty,hz(m),t,d*1.25,x).connect(f);f.connect(g).connect(S.g)},
  caja(m,t,v=.09,d=1.5){env(osc('sine',hz(m),t,d),t,.004,v,d,.35);env(osc('sine',hz(m)*3.01,t,.4),t,.002,v*.22,.35)},
  pulsa(m,t,v=.07,d=.35,ty='triangle',ec=.25){env(osc(ty,hz(m),t,d),t,.006,v,d,ec)},
  piano(m,t,v=.1,d=1.8){env(osc('triangle',hz(m),t,d),t,.006,v,d,.12);env(osc('sine',hz(m)*2,t,d*.6),t,.004,v*.3,d*.6)},
  bajo(m,t,v=.13,d=.4){env(osc('triangle',hz(m),t,d),t,.012,v,d);env(osc('sine',hz(m),t,d),t,.012,v*.7,d)},
  bombo(t,v=.28,f0=120){const o=ac.createOscillator();o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(38,t+.16);o.start(t);o.stop(t+.5);env(o,t,.003,v,.32)},
  brisa(t,d,v=.02,fc=700){const s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=rui;s.loop=true;f.type='bandpass';f.Q.value=1.4;f.frequency.setValueAtTime(fc,t);f.frequency.linearRampToValueAtTime(fc*2.4,t+d*.5);f.frequency.linearRampToValueAtTime(fc,t+d);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+d*.5);g.gain.linearRampToValueAtTime(.0001,t+d);s.connect(f).connect(g).connect(S.g);s.start(t);s.stop(t+d)},
  hoja(t,v=.03){const s=ac.createBufferSource(),f=ac.createBiquadFilter();s.buffer=rui;f.type='highpass';f.frequency.value=7000;s.connect(f);s.start(t,Math.random()*.5);s.stop(t+.1);env(f,t,.002,v,.05)}
 },az=a=>a[Math.random()*a.length|0];
 /* cada tema: s = segundos por paso, n = pasos por compás, f(paso, compás, tiempo) */
 const T={
  casa:{s:.3,n:6,f(p,c,t){const A=[[48,64,67,71],[45,60,64,67],[53,57,60,64],[43,59,62,65]][c%4],m=[[76,0,79,0,84,83],[79,0,76,0,72,0],[77,0,81,0,79,77],[74,0,79,0,0,0],[76,0,79,0,84,86],[88,0,84,0,79,0],[77,0,76,0,74,72],[71,0,74,0,0,0]][c%8][p];if(p==0){I.piano(A[0],t,.11);I.pad(A.slice(1),t,1.8,.012,900,'triangle')}else if(p%2==0)for(const x of A.slice(1))I.piano(x,t,.028,.9);if(m)I.caja(m,t,.07)}},
  triste:{s:.42,n:8,f(p,c,t){const A=[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]][c%4];if(p==0)I.pad(A.slice(1),t,3.4,.016,700,'triangle');if(p%2==0)I.piano(A[[0,1,2,3][p/2]],t,.075,2.4);const m=[[0,0,0,0,76,0,74,0],[72,0,0,0,0,0,69,0],[0,0,0,0,72,0,71,0],[67,0,0,0,0,0,0,0]][c%4][p];if(m)I.caja(m,t,.05,2)}},
  espacio:{s:.5,n:16,f(p,c,t){const A=[[36,55,59,64,66],[33,52,57,60,67],[41,57,60,64,71],[38,54,57,62,69]][c%4];if(p==0){I.pad(A.slice(1),t,8.4,.017,1100);I.pad([A[0]],t,8.4,.06,260,'triangle');I.brisa(t,7,.012)}if(Math.random()<.3)I.caja(az([76,79,83,86,88,91]),t+Math.random()*.2,.028,2.6)}},
  viaje:{s:.115,n:16,f(p,c,t){const A=[[48,60,64,67,71],[50,62,66,69,74],[53,65,69,72,76],[55,67,71,74,79]][c%4];if(p==0){I.pad(A.slice(1),t,1.9,.02,2200);I.brisa(t,1.8,.02,1200)}I.pulsa(A[1+[0,2,1,3][p%4]]+(p>7?12:0),t,.045,.25);if(p%4==0){I.bajo(A[0]-12,t,.12,.22);I.bombo(t,.2)}}},
  lucerna:{s:.145,n:16,f(p,c,t){const A=[[48,64,67,72,76],[43,62,67,71,74],[45,60,64,69,72],[41,60,65,69,72]][c%4];if(p==0)I.pad(A.slice(1,4),t,2.4,.012,1800);I.pulsa(A[1+[0,1,2,3,2,1,3,2][p%8]]+12,t,.032,.3,'sine',.4);if(p%8==0)I.bajo(A[0]-12,t,.13,.6);if(p%8==4)I.hoja(t,.02);const m={0:84,6:83,8:79,14:81}[p];if(m&&c%2)I.caja(m,t,.05)}},
  cindara:{s:.36,n:6,f(p,c,t){const A=[[41,60,65,69],[46,58,62,65],[48,58,64,67],[41,57,60,65]][c%4],m=[[81,0,0,77,0,0],[74,0,77,0,0,0],[79,0,0,76,0,0],[77,0,0,0,0,0]][c%4][p];if(p==0){I.pad(A.slice(1),t,2.3,.02,600,'triangle');I.bajo(A[0],t,.07,1.4)}else if(p==2||p==4)I.pulsa(A[p/2+1],t,.03,.8,'sine');if(m)I.caja(m,t,.06,2.4)}},
  kai:{s:.13,n:16,f(p,c,t){const A=[[45,60,64,69],[41,60,65,69],[48,60,64,67],[43,59,62,67]][c%4];if(p%4==0)I.bombo(t,.22);if(p%4==2)I.hoja(t,.035);if([0,3,6,8,11,14].includes(p))I.bajo(A[0]-(p==11?0:12),t,.13,.2);I.pulsa(A[1+p%3]+12,t,.026,.2,'triangle',.35);const m=c%8>3&&[[81,0,0,79,0,0,76,0,0,0,79,0,81,0,0,0],[84,0,0,81,0,0,77,0,0,0,76,0,77,0,0,0],[79,0,0,76,0,0,84,0,0,0,83,0,79,0,0,0],[78,0,0,79,0,0,83,0,0,0,0,0,0,0,0,0]][c%4][p];if(m)I.pulsa(m,t,.055,.5,'triangle',.4)}},
  pyros:{s:.2,n:12,f(p,c,t){const A=[[38,57,62,65],[36,55,60,63],[34,53,58,62],[33,52,57,61]][c%4];if([0,3,7,9].includes(p))I.bombo(t,p?.17:.3,p?170:110);if([2,5,10].includes(p))I.bombo(t,.07,320);if(p==0){I.pad(A.slice(1),t,2.6,.018,800);I.bajo(A[0],t,.17,.9)}if(p==4&&c%2)I.brisa(t,1.6,.03,300);const m=[[0,0,74,0,0,77,0,76,0,74,0,0],[0,0,72,0,0,75,0,74,0,72,0,0]][c%2][p];if(m&&c%4>1)I.pulsa(m,t,.05,.5,'square',.4)}},
  helena:{s:.15,n:16,f(p,c,t){const A=[[45,64,67,72],[50,65,69,72],[43,62,67,71],[48,64,67,71]][c%4];if(p%4==0)I.bajo(A[0]-(p==8?0:12),t,.1,.25);if(p%2)I.hoja(t,.014);if([0,3,5,8,10,13].includes(p))I.pulsa(A[1+(p*7+c)%3]+12,t,.026,.12,'square',.45);if(p==0)I.pad(A.slice(1),t,2.5,.012,1500)}},
  lumex:{s:.55,n:8,f(p,c,t){const A=[[36,60,64,67],[43,59,62,67],[45,60,64,69],[41,60,65,69]][c%4];if(p==0){I.pad(A.slice(1),t,4.6,.026,1300);I.pad([A[0],A[0]+7],t,4.6,.045,300,'triangle');I.caja(A[3]+12,t,.06,4)}if(p==4)I.caja(A[2]+12,t,.04,3);if(p==6&&c%2)I.caja(A[1]+24,t,.03,3)}},
  voidan:{s:.5,n:8,f(p,c,t){if(p==0){I.pad([[26,38],[25,37]][c%2],t,4.4,.09,210);I.pad([[53,56],[52,55]][c%2],t,4.4,.012,700);I.brisa(t,3.8,.025,180)}if(p%4==0||p%4==1)I.bombo(t+(p%4?-.18:0),p%4?.13:.24,70);if(p==5)I.pulsa(az([65,68,72,73]),t,.03,1.6,'sine',.7)}},
  final:{s:.27,n:8,f(p,c,t){const A=[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,57,60,65]][c%4],m=[[76,0,0,79,0,0,84,0],[83,0,0,79,0,0,0,0],[81,0,0,84,0,0,88,0],[86,0,84,0,81,0,79,0]][c%4][p];if(p==0)I.pad(A.slice(1),t,2.3,.022,1300,'triangle');I.piano(A[[0,1,2,3,2,3,2,1][p]],t,p?.045:.1,1.3);if(m)I.caja(m,t,.075,2)}}
 };
 let act=null,nx=0,p=0,c=0,mudo=false;
 function tic(){if(!act||ac.state!='running')return;const t=T[act];if(nx<ac.currentTime)nx=ac.currentTime+.05;while(nx<ac.currentTime+.35){t.f(p,c,nx);nx+=t.s;if(++p>=t.n){p=0;c++}}}
 setInterval(tic,90);
 return{T,I,ac,get act(){return act},tema(n){if(n==act||!T[n])return;const t=ac.currentTime;if(S){const v=S;for(const g of[v.g,v.e]){g.gain.setTargetAtTime(0,t,.5)}setTimeout(()=>{v.g.disconnect();v.e.disconnect()},4500)}
   const g=ac.createGain(),e=ac.createGain(),r=ac.createGain();g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+1.6);e.gain.value=1;r.gain.value=.5;g.connect(mas);g.connect(r).connect(rev);e.connect(eco);S={g,e};act=n;p=c=0;nx=t+.1},
  mudo(v){mudo=v;mas.gain.setTargetAtTime(v?0:1.15,ac.currentTime,.05)}}};
