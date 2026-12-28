/* ===== TEXTOS: bitácora, preguntas y conversaciones. Todo lo que se lee se cambia aquí. ===== */
window.CAPS=[
 {id:'lucerna',n:'Lucerna',s:'La fábrica de elementos',m:'m_lucerna',ok:1},
 {id:'cindara',n:'Cindara',s:'La guardería de estrellas',m:'m_cindara',ok:1},
 {id:'kai',n:'Kai',s:'El viaje en cometa',m:'m_kai',ok:1},
 {id:'pyros',n:'Pyros',s:'El planeta extremo',m:'m_pyros'},
 {id:'helena',n:'Helena',s:'La estación espacial',m:'m_helena'},
 {id:'lumex',n:'Lumex',s:'La primera estrella',m:'m_lumex'},
 {id:'voidan',n:'Voidan',s:'El agujero negro',m:'m_voidan'}
];
window.BITACORA={
 fusion:{c:'lucerna',t:'Fusión nuclear',d:'Si los núcleos de los átomos chocan con muchísima fuerza, se unen y forman uno nuevo. Al unirse sueltan energía: por eso brillan las estrellas.',x:'El helio se arma en varios pasos. En el juego los juntamos en uno solo.'},
 elementos:{c:'lucerna',t:'Fábrica de elementos',d:'El carbono y el oxígeno se hacen dentro de las estrellas. El oxígeno que respiras se formó en una estrella antes de que existiera la Tierra.',x:'Los átomos del agua que tomas también son antiquísimos: su hidrógeno viene del comienzo del universo.'},
 equilibrio:{c:'lucerna',t:'El tira y afloja',d:'La gravedad aprieta a la estrella hacia adentro. La energía del centro empuja hacia afuera. Mientras empatan, la estrella se mantiene estable.',x:'Nuestro Sol lleva unos 4600 millones de años en este empate.'},
 supernova:{c:'lucerna',t:'Más allá del hierro',d:'Fusionar hierro ya no le da energía a la estrella. Elementos más pesados, como el oro, nacen sobre todo en sucesos muy violentos, como choques de estrellas de neutrones y algunas explosiones de estrellas.',x:'El oro de un anillo se formó en el espacio antes de llegar a la Tierra.'},
 infrarrojo:{c:'cindara',t:'Luz infrarroja',d:'El polvo tapa la luz que ven tus ojos. La luz infrarroja lo atraviesa mejor, así que con ella se puede mirar dentro de las nubes.',x:'El telescopio espacial James Webb observa en infrarrojo, como las gafas de Ari.'},
 proto:{c:'cindara',t:'Estrellas bebé',d:'Una parte de la nube se aprieta por su propia gravedad y se calienta. Así nace una protoestrella, que todavía no fusiona hidrógeno en su centro.',x:'Una estrella como el Sol tarda decenas de millones de años en crecer.'},
 color:{c:'cindara',t:'El color de las estrellas',d:'Las estrellas azules son las más calientes y las rojas, las más frías. ¡Al revés que en la llave del agua!',x:'Las azules gastan rápido su combustible. Las rojas y pequeñas pueden vivir muchísimo más que el Sol.'},
 nieve:{c:'cindara',t:'La línea de nieve',d:'Cerca de la estrella hace tanto calor que solo quedan granos de roca y metal: ahí crecen mundos rocosos. Más lejos el agua se congela, hay más material y pueden crecer los gigantes.',x:'En nuestro sistema solar, esa línea quedó entre Marte y Júpiter.'},
 cometa:{c:'kai',t:'Bola de nieve sucia',d:'Un cometa es hielo, polvo y roca que sobraron cuando se formaron los planetas. Por eso guarda pistas de esa época.',x:'El cometa Halley nos visita cada 76 años, más o menos. Volverá en 2061.'},
 rayos:{c:'kai',t:'Rayos cósmicos',d:'No son rayos de luz: son partículas diminutas con muchísima energía que viajan casi tan rápido como la luz.',x:'El aire y el campo magnético de la Tierra nos protegen de casi todos.'},
 colas:{c:'kai',t:'Dos colas',d:'Cerca de una estrella, el hielo del cometa se vuelve gas y suelta polvo. La cola de gas es azul y recta; la de polvo es más ancha y curva.',x:'Las colas apuntan lejos de la estrella. ¡A veces el cometa viaja con la cola por delante!'},
 ladrillos:{c:'kai',t:'Ladrillos para la vida',d:'Los cometas llevan agua y moléculas con carbono. Al chocar con un planeta joven, podrían dejarle ingredientes útiles para la vida.',x:'En el cometa 67P, la sonda Rosetta encontró glicina, un aminoácido.'}
};
window.PREGUNTAS={
 lucerna:[{q:'¿Por qué brilla una estrella como Lucerna?',o:['Porque está ardiendo, como una fogata','Porque en su centro se unen núcleos y sueltan energía','Porque refleja la luz de otras estrellas'],r:1,e:'En el espacio no hay aire para una fogata. ¡Es fusión!'},
  {q:'¿Qué pasaría si Lucerna dejara de fusionar?',o:['La gravedad ganaría y su centro se apretaría','Saldría volando','No cambiaría nada'],r:0,e:'Sin el empuje de la energía, la gravedad gana el tira y afloja.'}],
 cindara:[{q:'¿Cuál de estas estrellas es la más caliente?',o:['La roja','La amarilla','La azul'],r:2,e:'Las azules son las más calientes, y las rojas, las más frías.'},
  {q:'¿Dónde es más fácil que crezca un planeta gigante?',o:['Muy pegado a la estrella','Lejos, donde el agua se congela','En cualquier parte da igual'],r:1,e:'Más allá de la línea de nieve hay más material para crecer.'}],
 kai:[{q:'¿Hacia dónde apunta la cola de un cometa?',o:['Siempre hacia atrás, como el humo de un tren','Lejos de la estrella','Hacia el planeta más cercano'],r:1,e:'La luz y el viento de la estrella la empujan.'},
  {q:'¿De qué está hecho Kai?',o:['De fuego','De queso','De hielo, polvo y roca'],r:2,e:'¡Es una bola de nieve sucia!'}]
};
window.CHARLAS={
 inicio:{l:[['Ari','Max… mi abuela Tita está en el hospital. ¿Por qué las estrellas tienen que apagarse?'],['Max','No se apagan del todo, Ari. Solo cambian.'],['Ari','¿¡Max!? ¿¡Puedes hablar!?'],['Max','Siempre he podido. Soy un viajero de otro planeta. ¡Y tengo muchos amigos que presentarte!'],['Max','Ponte estas gafas y lleva una bitácora. Anotaremos todo lo que descubramos, para contárselo a Tita.','gafas'],['Ari','Entonces, ¿a dónde vamos primero?']]},
 lucerna:{h:'lucerna',l:[['Lucerna','¡Max, querido! ¿Y quién es esta pequeña luz que te acompaña?'],['Ari','Hola… soy Ari. ¿De qué están hechas las cosas?'],['Lucerna','De elementos, cariño. ¡Y muchos se fabrican aquí, en mi centro! Pasen, mis obreros les muestran.'],['Hidrógeno','¡Yo soy Hidrógeno! Soy el más sencillo y el más abundante del universo.','h'],['Helio','Y yo soy Helio. Para hacerme se necesitan cuatro hidrógenos. ¡Únelos con el dedo!','he']]},
 lucerna2:{h:'lucerna',l:[['Lucerna','¡Qué buen trabajo! Mira todo lo que hiciste solo con hidrógeno.'],['Ari','¿También puedes hacer oro, Lucerna?'],['Lucerna','Eso no, cariño. Para el oro hacen falta sucesos mucho más violentos, como choques entre estrellas muy densas.'],['Max','El oxígeno que respiras, Ari, se hizo en una estrella que ya no existe.'],['Ari','Entonces… ¿llevo pedacitos de estrella dentro?']]},
 cindara:{h:'cindara',l:[['Ari','¡Achús! Max, no veo nada. ¡Cuánto polvo!'],['Cindara','Bienvenidos, pequeños. Soy Cindara, una nube de gas y polvo. Hablen bajito: mis estrellas bebé están durmiendo.'],['Ari','¿Dónde están? Todo está oscuro.'],['Max','El polvo tapa la luz que ven tus ojos. ¡Pero tus gafas ven la luz infrarroja!','gafas'],['Cindara','Busca a mis cinco bebés. Mira a cada una con calma, sin despertarla.']]},
 cindara2:{h:'cindara',l:[['Cindara','¡Las encontraste a todas! Fíjate en esta: tiene un disco de gas y polvo a su alrededor.'],['Ari','¿Y para qué sirve el disco?'],['Cindara','De ahí nacen los planetas. Los granitos se juntan, como grumos en una sopa.'],['Max','¡Hagamos planetas! Lleva el grumo por el disco para que crezca. Fíjate si estás cerca o lejos de la estrella.']]},
 cindara3:{h:'cindara',l:[['Ari','¡Hicimos un sistema de planetas! Y todos salieron distintos.'],['Cindara','Depende de dónde nacen, pequeña. Cerca hace calor; lejos hay hielo de sobra.'],['Ari','Todo empezó con un granito de polvo…'],['Max','Las cosas pequeñas también pueden crecer y volverse increíbles.']]},
 kai:{h:'kaicara',l:[['Kai','¡Max! Tiempo sin verte, viejo amigo. ¿Y esta pequeñita?'],['Ari','Hola, soy Ari. ¿Tú eres una estrella fugaz?'],['Kai','¡No, no! Soy un cometa: hielo, polvo y algo de roca. Voy hacia Pyros, ¿los llevo?'],['Max','¡Sí! En el camino juntaremos las moléculas que flotan cerca.']]}
};

/* ===== CAPÍTULO LUCERNA: unir núcleos ===== */
window.HACER={};
HACER.lucerna=J=>{
 const {T,R,rnd,pick,lim,mez,V,lienzo,brillo,nota,PENTA}=J,S=new T.Scene,cam=new T.PerspectiveCamera(45,1,.1,200);
 S.add(new T.HemisphereLight(0xffffff,0x6fa8d8,2.6));const l=new T.DirectionalLight(0xffffff,1.6);l.position.set(3,6,10);S.add(l);
 const ruido='float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}';
 const mF=new T.ShaderMaterial({depthWrite:false,uniforms:{t:{value:0},r:{value:5},b:{value:0}},vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec2 p;uniform float t,r,b;${ruido}void main(){float d=length(p),a=atan(p.y,p.x);vec2 q=p*.55;float f=n(q+vec2(t*.12,-t*.1))*.6+n(q*2.3-t*.2)*.3+n(p*6.)*.12;
  float k=d/r+(f-.5)*.16;vec3 c=mix(vec3(.60,.86,.98),vec3(.17,.60,.86),smoothstep(.0,.9,k+(f-.5)*.35));c=mix(c,vec3(.93,.98,1.),smoothstep(.75,.1,k)*(.32+b*.4));
  vec3 o=mix(vec3(.02,.27,.45),vec3(.07,.07,.23),smoothstep(1.,2.3,d/r));float s=a*26./6.28318+13.,id=floor(s),u=fract(s)-.5,g=h(vec2(id,2.)),z=fract(d*.2-t*.16-g*5.),an=mix(.16,.3,h(vec2(id,5.)));float tr=smoothstep(an,an*.45,abs(u)*(1.+.7*z)+(n(p*7.)-.5)*.16)*smoothstep(.06,.16,z)*smoothstep(.62,.45,z);
  o=mix(o,g>.62?vec3(.42,.27,.62):vec3(.27,.58,.84),tr*.85*smoothstep(1.06,1.3,k));
  c=mix(c,o,smoothstep(.97,1.0,k));c+=vec3(.75,.95,1.)*exp(-abs(k-1.)*22.)*(.45+b*.5);gl_FragColor=vec4(pow(c,vec3(2.2)),1.);\n#include <colorspace_fragment>\n}`});
 const fon=new T.Mesh(new T.PlaneGeometry(70,70),mF);fon.position.z=-1.6;S.add(fon);
 const REC=[{de:{H:4},da:'He'},{de:{He:3},da:'C'},{de:{C:1,He:1},da:'O'}],RAD={H:.62,He:.82,C:1.0,O:1.12};
 let tex={},res;const listo=Promise.all([J.carga(J.ART.h),J.carga(J.ART.he)]).then(([a,b])=>{tex.H=a;tex.He=b});
 const burb=(c)=>lienzo(160,160,g=>{const r=g.createRadialGradient(80,80,20,80,80,76);r.addColorStop(0,c+'22');r.addColorStop(.8,c+'77');r.addColorStop(1,c+'cc');g.fillStyle=r;g.beginPath();g.arc(80,80,75,0,7);g.fill();g.strokeStyle='#ffffffdd';g.lineWidth=4;g.beginPath();g.arc(80,80,73,0,7);g.stroke();g.strokeStyle='#ffffff99';g.lineWidth=7;g.lineCap='round';g.beginPath();g.arc(80,80,60,3.6,4.5);g.stroke()});
 const tB={H:burb('#1d5c78'),He:burb('#7a2a63'),C:burb('#2c3360'),O:burb('#8d2b27')},tSel=lienzo(160,160,g=>{g.strokeStyle='#ffd25a';g.lineWidth=12;g.beginPath();g.arc(80,80,72,0,7);g.stroke()});
 const cara=(s,c)=>lienzo(256,256,g=>{for(const[x,r]of[[88,33],[166,31]]){g.fillStyle='#fff';g.strokeStyle='#1c2747';g.lineWidth=6;g.beginPath();g.arc(x,88,r,0,7);g.fill();g.stroke();g.fillStyle='#14182c';g.beginPath();g.arc(x+3,91,r*.55,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+9,83,r*.17,0,7);g.fill()}
  g.fillStyle='#14182c';g.beginPath();g.moveTo(98,134);g.quadraticCurveTo(128,140,158,134);g.quadraticCurveTo(152,166,128,166);g.quadraticCurveTo(104,166,98,134);g.fill();g.font='800 70px Grandstander,"Comic Sans MS",sans-serif';g.textAlign='center';g.lineWidth=12;g.lineJoin='round';g.strokeStyle=c;g.strokeText(s,128,234);g.fillStyle='#fff';g.fillText(s,128,234)});
 const tC={C:cara('C','#2c3360'),O:cara('O','#8d2b27')},gB=new T.SphereGeometry(1,18,12),mP={C:[0x6673b8,0x3d477f],O:[0xf0695a,0xb93a36]};for(const k in mP)mP[k]=mP[k].map(c=>new T.MeshLambertMaterial({color:c}));
 const spr=(m,s,z=0,o=0)=>{const x=new T.Sprite(new T.SpriteMaterial({map:m,transparent:true,depthWrite:false,depthTest:false}));x.scale.set(s,s,1);x.position.z=z;x.renderOrder=o;return x};
 let orden=10;
 function nuc(k,x,y){const o=new T.Group,r=RAD[k];orden+=5;o.add(spr(tB[k],r*2.1,0,orden));
  if(tex[k]){const i=tex[k].image,s=spr(tex[k],1,0,orden+2);s.scale.set(r*1.62*i.width/i.height,r*1.62,1);o.add(s)}
  else{const g=new T.Group,n=k=='C'?12:16;for(let i=0;i<n;i++){const m=new T.Mesh(gB,mP[k][i%2]),y1=1-(i+.5)/n*2,q=Math.sqrt(1-y1*y1),a=i*2.4;m.position.set(Math.cos(a)*q,y1,Math.sin(a)*q).multiplyScalar(r*.5);m.scale.setScalar(r*.29);m.renderOrder=orden+1;g.add(m)}o.add(g);o.gira=g;o.add(spr(tC[k],r*1.5,r,orden+3))}
  const an=spr(tSel,r*2.35,0,orden+4);an.visible=false;o.add(an);o.position.set(x,y,0);o.scale.setScalar(.01);S.add(o);
  const a=rnd(0,7),b={k,o,an,r,x,y,vx:Math.cos(a)*.8,vy:Math.sin(a)*.8,e:0};N.push(b);return b}
 const N=[],sel=[],enl=[...Array(4)].map(()=>{const m=new T.Mesh(new T.PlaneGeometry(1,.16),new T.MeshBasicMaterial({color:0xffd25a,depthTest:false,transparent:true}));m.visible=false;m.renderOrder=9;S.add(m);return m});
 const onda=[...Array(5)].map(()=>{const m=new T.Mesh(new T.RingGeometry(.9,1,56),new T.MeshBasicMaterial({color:0xffffff,transparent:true,depthWrite:false,depthTest:false}));m.visible=false;m.renderOrder=3;S.add(m);return m});let io=0;
 const luz=[...Array(46)].map(()=>{const s=spr(J.tPunto,.2,0,4000);s.visible=false;S.add(s);return{s,l:0,x:0,y:0}});let il=0;
 const MIS=[{k:'He',n:4,t:'Une 4 hidrógenos y haz helio',q:'H + H + H + H = He'},{k:'C',n:2,t:'Une 3 helios y haz carbono',q:'He + He + He = C'},{k:'O',n:2,t:'Une carbono con helio y haz oxígeno',q:'C + He = O'}];
 let Rc,mi,cu,t,dn,b,sp,avis,fus=[],tot,ptr=null,hint,TOP=0;
 const cont=a=>a.reduce((c,x)=>(c[x.k]=(c[x.k]||0)+1,c),{}),cabe=a=>{const c=cont(a);return REC.some(r=>Object.keys(c).every(k=>c[k]<=(r.de[k]||0)))},comp=a=>{const c=cont(a);return REC.find(r=>Object.keys(r.de).every(k=>r.de[k]===c[k])&&Object.keys(c).length==Object.keys(r.de).length)};
 const meta=()=>{const m=MIS[mi];m?J.meta(m.t,cu,m.n,m.q):J.meta('¡Lucerna brilla más que nunca!',1,1,'')};
 function soltar(){for(const x of sel)x.an.visible=false;sel.length=0;ptr=null}
 function tocar(p){let m,d=1e9;for(const x of N){if(x.f||sel.includes(x))continue;const q=Math.hypot(x.x-p.x,x.y-p.y)-x.r;if(q<d){d=q;m=x}}if(m&&d<.12&&cabe([...sel,m])){sel.push(m);m.an.visible=true;nota(PENTA[sel.length-1]/1.0,.12,'sine',.07);const r=comp(sel);if(r)fusion(r)}
  else if(m&&d<-.15&&sel.length&&!cabe([...sel,m])&&!avis.no){avis.no=1;J.di('Max','Esos dos no se unen aquí. ¡Mira la receta de arriba!',1)}}
 function fusion(r){const a=[...sel];for(const x of a){x.f=1;x.an.visible=false}sel.length=0;ptr=null;fus.push({a,r,t:0,x:a.reduce((s,q)=>s+q.x,0)/a.length,y:a.reduce((s,q)=>s+q.y,0)/a.length})}
 function pum(f){for(const x of f.a){S.remove(x.o);N.splice(N.indexOf(x),1)}const n=nuc(f.r.da,f.x,f.y);tot++;Rc=Math.min(5,Rc+(f.r.da=='He'?.62:.5));b=1;const o=onda[io++%5];o.position.set(f.x,f.y,0);o.visible=true;o.t=0;
  for(let i=0;i<16;i++){const q=luz[il++%46],a=i/16*6.28;q.l=1;q.s.visible=true;q.s.material.color.set(pick(['#fff3b0','#ffd25a','#ffffff']));q.s.position.set(f.x,f.y,0);q.x=Math.cos(a)*rnd(5,9);q.y=Math.sin(a)*rnd(5,9)}
  for(const x of N)if(x!=n){const dx=x.x-f.x,dy=x.y-f.y,d=Math.hypot(dx,dy)||1;x.vx+=dx/d*5/(1+d);x.vy+=dy/d*5/(1+d)}
  nota({He:523,C:659,O:784}[f.r.da],.5,'triangle',.12);nota({He:784,C:988,O:1175}[f.r.da],.7,'sine',.08);
  if(tot==1){J.di('Helio','¡Aquí estoy! Y al unirnos soltamos energía. ¡Por eso brilla Lucerna!',1);J.apunta('fusion')}
  if(f.r.da=='C'&&!avis.c){avis.c=1;J.di('Max','¡Carbono! Está en los lápices, en las plantas y en ti.',1)}
  if(f.r.da=='O'&&!avis.o){avis.o=1;J.di('Ari','¡Oxígeno! Eso es lo que respiramos.',1);J.apunta('elementos')}
  if(avis.g==1&&Rc>3.9){avis.g=2;J.di('Lucerna','¡Uf, gracias! Tu energía volvió a empujar hacia afuera.',1);J.apunta('equilibrio')}
  const m=MIS[mi];if(m&&f.r.da==m.k&&++cu>=m.n){mi++;cu=0;const s=MIS[mi];if(s){J.rotulo(s.k=='C'?'Ahora, carbono':'Ahora, oxígeno',s.q,3)}else{dn=0;J.rotulo('¡Lo lograste!','La fábrica está completa',3)}}meta();hint=0}
 return {listo,N,cam,
  medir(w,h){const a=w/h;cam.aspect=a;const m=5.5,k=Math.tan(22.5*Math.PI/180);const vertical=a<1?0:.9;cam.position.set(0,vertical?.35:.1,Math.max((m+vertical*.2)/k,(m-.05)/(k*a)));cam.updateProjectionMatrix();cam.lookAt(0,cam.position.y,0);cam.updateMatrixWorld()},
  entrar(){for(const x of N)S.remove(x.o);N.length=fus.length=0;soltar();Rc=5;mi=cu=t=b=sp=tot=hint=0;dn=-1;avis={};for(let i=0;i<9;i++)nuc('H',rnd(-3,3),rnd(-3,3));meta();J.rotulo('El centro de Lucerna','Arrastra de un hidrógeno a otro hasta unir cuatro',4)},
  puntero(q,x,y){if(q=='baja'){soltar();ptr=J.rayo(cam,x,y,0);if(ptr)tocar(ptr)}else if(q=='mueve'&&ptr){const a=ptr,z=J.rayo(cam,x,y,0);if(!z)return;const n=Math.ceil(Math.hypot(z.x-a.x,z.y-a.y)/.35)||1;ptr=z;for(let i=1;i<=n&&ptr;i++)tocar({x:mez(a.x,z.x,i/n),y:mez(a.y,z.y,i/n)})}else if(q=='sube')soltar()},
  prueba(){for(const r of(mi==0?[REC[0]]:mi==1?[REC[1],REC[0]]:[REC[2],REC[1],REC[0]])){const a=[];for(const k in r.de){const f=N.filter(x=>x.k==k&&!x.f&&x.e>.9).slice(0,r.de[k]);if(f.length<r.de[k]){a.length=0;break}a.push(...f)}if(a.length){soltar();sel.push(...a);fusion(r);return 1}}return 0},
  cuadro(dt){t+=dt;b=Math.max(0,b-dt*.8);if(dn<0&&dt)Rc=Math.max(3.25,Rc-dt*.075);J.tira(lim((Rc-3.25)/1.75,0,1));
   if(Rc<3.55&&!avis.g){avis.g=1;J.di('Lucerna','¡Ay, la gravedad me aprieta! Fusiona más para empujar hacia afuera.',1)}
   hint+=dt;if(hint>14&&mi<3&&dn<0){hint=0;J.di(mi==0?'Hidrógeno':'Max',mi==0?'Toca a uno de los míos y arrastra hasta otros tres, sin soltar.':'La receta es: '+MIS[mi].q+'. Si te falta algo, ¡fabrícalo!',1)}
   sp-=dt;if(sp<0&&dt){sp=.55;if(N.filter(x=>x.k=='H').length<9&&N.length<15&&dn<0){const a=rnd(0,7);nuc('H',Math.cos(a)*(Rc-1),Math.sin(a)*(Rc-1))}}
   const vel=.95*5/Rc;
   for(const x of N){x.e=Math.min(1,x.e+dt*3.2);if(!x.f){x.vx+=rnd(-1,1)*dt*4;x.vy+=rnd(-1,1)*dt*4;const v=Math.hypot(x.vx,x.vy)||1,m=(sel.includes(x)?.25:vel);const k=1+(m/v-1)*Math.min(1,dt*2.4);x.vx*=k;x.vy*=k;x.x+=x.vx*dt;x.y+=x.vy*dt;
     const d=Math.hypot(x.x,x.y),L=Rc*.94-x.r;if(d>L){const nx=x.x/d,ny=x.y/d,p=x.vx*nx+x.vy*ny;if(p>0){x.vx-=1.8*p*nx;x.vy-=1.8*p*ny}x.x+=(nx*L-x.x)*Math.min(1,dt*9);x.y+=(ny*L-x.y)*Math.min(1,dt*9)}}}
   for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){const p=N[i],q=N[j];if(p.f||q.f)continue;const dx=q.x-p.x,dy=q.y-p.y,d=Math.hypot(dx,dy)||.01,s=(p.r+q.r)*1.04;if(d<s){const u=(s-d)*Math.min(.5,dt*7),nx=dx/d,ny=dy/d;p.x-=nx*u;p.y-=ny*u;q.x+=nx*u;q.y+=ny*u;const z=(q.vx-p.vx)*nx+(q.vy-p.vy)*ny;if(z<0){p.vx+=z*nx;p.vy+=z*ny;q.vx-=z*nx;q.vy-=z*ny}}}
   for(let i=fus.length;i--;){const f=fus[i];f.t+=dt/.38;for(const x of f.a){const k=Math.min(1,f.t)**2;x.x+=(f.x-x.x)*k;x.y+=(f.y-x.y)*k}if(f.t>=1){fus.splice(i,1);pum(f)}}
   for(const x of N){const s=x.e*(2-x.e)*(1+Math.sin(t*3+x.r*9+x.vx)*.02);x.o.scale.setScalar(Math.max(.01,s));x.o.position.set(x.x,x.y,0);if(x.o.gira){x.o.gira.rotation.y+=dt*.7}}
   enl.forEach((m,i)=>{const p=sel[i],q=sel[i+1];m.visible=!!(p&&q);if(m.visible){m.position.set((p.x+q.x)/2,(p.y+q.y)/2,0);m.scale.x=Math.hypot(q.x-p.x,q.y-p.y);m.rotation.z=Math.atan2(q.y-p.y,q.x-p.x)}});
   if(sel.length&&ptr){const p=sel[sel.length-1],m=enl[3];m.visible=true;m.position.set((p.x+ptr.x)/2,(p.y+ptr.y)/2,0);m.scale.x=Math.hypot(ptr.x-p.x,ptr.y-p.y);m.rotation.z=Math.atan2(ptr.y-p.y,ptr.x-p.x)}
   for(const o of onda)if(o.visible){o.t+=dt*1.5;o.scale.setScalar(.6+o.t*6);o.material.opacity=Math.max(0,.8-o.t);if(o.t>.8)o.visible=false}
   for(const q of luz)if(q.l>0){q.l-=dt*1.3;q.s.position.x+=q.x*dt;q.s.position.y+=q.y*dt;q.s.material.opacity=q.l;if(q.l<=0)q.s.visible=false}
   mF.uniforms.t.value=t;mF.uniforms.r.value=Rc;mF.uniforms.b.value+=((dn>=0?.6:b*.45)-mF.uniforms.b.value)*Math.min(1,dt*3);
   if(dn>=0){dn+=dt;Rc=Math.min(5.3,Rc+dt*.4);if(dn>3){dn=-9e9;if(avis.g!=2)J.apunta('equilibrio');J.charla('lucerna2',()=>{J.apunta('supernova');J.fin({cap:'lucerna',foto:'f_lucerna',pos:'center 12%',t:'¡La fábrica no para!',r:`Uniste núcleos ${tot} veces y convertiste hidrógeno en helio, carbono y oxígeno, los mismos elementos que hay en ti.`})})}}
   R.render(S,cam)}}};

/* ===== CAPÍTULO CINDARA: gafas infrarrojas y planetas ===== */
HACER.cindara=J=>{
 const {T,R,rnd,pick,lim,mez,V,lienzo,brillo,nota,PENTA}=J;let parte=1,t=0,W=1,H=1,dn=-1,av={};
 /* --- parte 1: la nube --- */
 const S=new T.Scene,cam=new T.PerspectiveCamera(45,1,.1,200);cam.position.z=14;let hx=6,hy=5.8;
 const plIR=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:0xffffff}));plIR.position.z=-1;S.add(plIR);
 const mD=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},a:{value:new T.Vector3(0,0,1)},b:{value:new T.Vector3(3,0,1)},f:{value:1},e:{value:[0,0,0,0,0].map(()=>new T.Vector4(0,0,0,0))}},vertexShader:'varying vec2 p;void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xy;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:`varying vec2 p;uniform float t,f;uniform vec3 a,b;uniform vec4 e[5];float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec2 q=p*.32;float w=n(q+t*.03),v=n(q*1.7+w*2.+vec2(t*.04,0.))*.6+n(q*4.+w)*.28+n(p*9.)*.1;vec3 c=mix(vec3(.045,.03,.07),vec3(.20,.12,.19),v);float A=.985-.1*smoothstep(.62,.9,v);
  float d=min(length(p-a.xy)-a.z,length(p-b.xy)-b.z);A*=smoothstep(-.05,.03,d);for(int i=0;i<5;i++){float r=length(p-e[i].xy);A*=1.-e[i].z*smoothstep(1.35,.5,r+(v-.5)*.5);c+=vec3(.5,.28,.3)*e[i].w*exp(-r*r*2.5);}
  gl_FragColor=vec4(pow(c,vec3(1.6)),A*f);\n#include <colorspace_fragment>\n}`});
 const velo=new T.Mesh(new T.PlaneGeometry(60,60),mD);velo.position.z=.6;velo.renderOrder=5;S.add(velo);
 const TIPO=[{c:'#ff7a5c',g:'rgba(255,110,80,',r:.52,n:'Roja'},{c:'#ffd46b',g:'rgba(255,205,100,',r:.66,n:'Amarilla'},{c:'#8fd0ff',g:'rgba(120,190,255,',r:.88,n:'Azul'},{c:'#ff7a5c',g:'rgba(255,110,80,',r:.46,n:'Roja'},{c:'#ffb066',g:'rgba(255,165,90,',r:.58,n:'Anaranjada'}];
 const carab=(c,dor)=>lienzo(256,256,g=>{const r=g.createRadialGradient(108,100,10,128,128,112);r.addColorStop(0,'#fff8e6');r.addColorStop(.45,c);r.addColorStop(1,c);g.fillStyle=r;g.beginPath();g.arc(128,128,112,0,7);g.fill();g.strokeStyle='#3a1f3c';g.fillStyle='#3a1f3c';g.lineWidth=8;g.lineCap='round';
   for(const x of[88,168]){g.beginPath();if(dor)g.arc(x,122,17,.3,2.84);else g.arc(x,122,8,0,7),g.fill();g.stroke()}g.beginPath();g.arc(128,152,dor?9:17,dor?0:.2,dor?7:2.94);g.stroke();g.fillStyle='rgba(240,90,110,.35)';for(const x of[64,192]){g.beginPath();g.arc(x,150,16,0,7);g.fill()}});
 const E=TIPO.map((k,i)=>{const o=new T.Group,gl=new T.Sprite(new T.SpriteMaterial({map:brillo(k.g+'.95)',k.g+'.45)'),transparent:true,depthWrite:false})),s=new T.Sprite(new T.SpriteMaterial({map:carab(k.c,1),transparent:true,depthWrite:false})),d=new T.Mesh(new T.RingGeometry(1.25,2.05,48),new T.MeshBasicMaterial({color:k.c,transparent:true,opacity:.45,side:T.DoubleSide,depthWrite:false}));gl.scale.setScalar(k.r*5);s.scale.setScalar(k.r*2);d.scale.setScalar(k.r);d.rotation.x=1.15;d.rotation.y=.3;d.visible=i%2==1;s.renderOrder=2;o.add(gl,d,s);S.add(o);return{o,s,k,p:0,ok:0}});
 const ani=new T.Mesh(new T.RingGeometry(1,1.13,48,1,0,.01),new T.MeshBasicMaterial({color:0xffd25a,transparent:true,depthTest:false}));ani.renderOrder=8;S.add(ani);let anT=-1;
 const gaf=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({transparent:true,depthTest:false}));gaf.renderOrder=9;S.add(gaf);const G={x:0,y:0,tx:0,ty:0,w:7};let cuantas=0,qui=0,pista=-1;
 /* --- parte 2: el disco --- */
 const S2=new T.Scene,cam2=new T.PerspectiveCamera(45,1,.1,300),LN=4.15,RM=8;S2.add(new T.HemisphereLight(0xffe9d8,0x9a6a9a,1.7));const pl=new T.PointLight(0xffdca0,190,0,1.7);pl.position.y=.8;S2.add(pl);
 const mG=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{t:{value:0}},vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec2 p;uniform float t;float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){float r=length(p),a=atan(p.y,p.x)+t*1.3/pow(max(r,1.),1.2)*.35;vec2 q=vec2(cos(a),sin(a));float v=n(vec2(r*2.6,3.)+q*1.8)*.6+n(vec2(r*7.,9.)+q*4.)*.4;vec3 c=mix(vec3(1.,.55,.28),vec3(.80,.28,.38),smoothstep(1.2,4.2,r));c=mix(c,vec3(.33,.34,.66),smoothstep(3.8,6.6,r));float A=(.28+v*.5)*smoothstep(1.,1.7,r)*(1.-smoothstep(7.2,8.9,r+v*.6));
  float s=abs(r-${LN.toFixed(2)});float ln=(1.-smoothstep(.03,.065,s))*step(.45,fract(atan(p.y,p.x)*7.));c=mix(c,vec3(.85,.97,1.),ln);A=max(A,ln*.95);gl_FragColor=vec4(pow(c,vec3(1.7)),A);\n#include <colorspace_fragment>\n}`});
 const gas=new T.Mesh(new T.PlaneGeometry(19,19),mG);gas.rotation.x=-Math.PI/2;gas.position.y=-.12;S2.add(gas);
 const bebe=new T.Sprite(new T.SpriteMaterial({map:carab('#ffd46b',1),transparent:true})),beg=new T.Sprite(new T.SpriteMaterial({map:brillo('rgba(255,240,190,1)','rgba(255,170,80,.5)'),transparent:true,depthWrite:false}));bebe.scale.setScalar(1.9);beg.scale.setScalar(6.5);bebe.position.y=beg.position.y=.3;bebe.renderOrder=3;S2.add(beg,bebe);
 const fon2=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:0x8a7594,depthWrite:false}));fon2.renderOrder=-9;cam2.add(fon2);titila(T,cam2,fon2,J);S2.add(cam2);
 const NG=1000,gr=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshLambertMaterial({flatShading:true,emissive:0x40303a,emissiveIntensity:.5}),NG),D=[...Array(NG)].map(()=>({}));gr.frustumCulled=false;S2.add(gr);const mm=new T.Matrix4,cc=new T.Color;
 const tx=(f)=>lienzo(256,128,f),TP={
  roca:()=>tx(g=>{g.fillStyle=pick(['#c97b52','#b98a5e','#4f8fb0']);g.fillRect(0,0,256,128);for(let i=0;i<16;i++){g.fillStyle=pick(['#8f4a35','#e0a578','#6c9a62']);g.globalAlpha=.75;g.beginPath();g.ellipse(rnd(0,256),rnd(15,113),rnd(8,30),rnd(5,14),rnd(0,3),0,7);g.fill()}}),
  gas:()=>tx(g=>{for(let y=0;y<128;y+=9){g.fillStyle=pick(['#e8b98a','#d98f63','#f3d8b0','#c9745a','#eac7a0']);g.fillRect(0,y,256,10)}g.fillStyle='#b8503f';g.beginPath();g.ellipse(170,82,20,9,0,0,7);g.fill()}),
  hielo:()=>tx(g=>{g.fillStyle='#7cc4dd';g.fillRect(0,0,256,128);for(let y=8;y<128;y+=17){g.fillStyle=pick(['#a6dfee','#5ba9cf','#8fd3e6']);g.fillRect(0,y,256,8)}})};
 const gE=new T.SphereGeometry(1,32,20),PL=[];let P=null;
 const estela=new T.Mesh(new T.RingGeometry(.985,1.015,90),new T.MeshBasicMaterial({color:0xffe9b8,transparent:true,opacity:.6,side:T.DoubleSide,depthWrite:false}));estela.rotation.x=-Math.PI/2;S2.add(estela);
 const META=[{k:'roca',t:'Haz un mundo de roca',q:'Pista: cerca de la estrella hace calor'},{k:'gas',t:'Haz un gigante de gas',q:'Pista: pasa la línea de nieve'},{k:'hielo',t:'Haz un gigante helado',q:'Pista: ve al borde frío del disco'},{k:'',t:'Haz el planeta que tú quieras',q:'¡Sorpréndenos!'}];let gi=0;
 const NOM={roca:'un mundo rocoso',gas:'un gigante de gas',hielo:'un gigante helado'};
 function grumo(){const m=new T.Mesh(J.gRo[0],new T.MeshLambertMaterial({color:0xe7c39c,map:J.tRo,emissive:0x5a3a30,emissiveIntensity:.5})),b=new T.Mesh(J.gRo[0],new T.MeshBasicMaterial({color:0xfff0c0,side:T.BackSide}));b.scale.setScalar(1.14);m.add(b);S2.add(m);P={m,r:LN,tr:LN,a:rnd(0,6),d:0,f:0,s:.26}}
 function nace(){const k=P.d>=P.f?'roca':P.r>6.1?'hielo':'gas';let r=P.r;for(let i=0;i<30;i++){const c=PL.find(q=>Math.abs(q.r-r)<.62);if(!c)break;r+=(r>=c.r?1:-1)*.12}r=lim(r,1.75,8.2);
  S2.remove(P.m);const m=new T.Mesh(gE,new T.MeshLambertMaterial({map:TP[k](),emissive:0x33222c,emissiveIntensity:.6})),R0={roca:.42,gas:.98,hielo:.78}[k];m.scale.setScalar(.01);if(k!='roca'){const a=new T.Mesh(new T.RingGeometry(1.35,k=='gas'?2:1.6,48),new T.MeshBasicMaterial({color:k=='gas'?0xf6dfba:0xd6f2fb,transparent:true,opacity:.7,side:T.DoubleSide}));a.rotation.x=1.2;a.rotation.y=.25;m.add(a)}
  S2.add(m);PL.push({m,r,a:P.a,R0,k,e:0});P=null;nota(523,.5,'triangle',.1);nota(784,.7,'sine',.08);
  const g=META[gi],bien=!g.k||g.k==k;if(bien){gi++;J.rotulo('¡Nació '+NOM[k]+'!',{roca:'Como la Tierra o Marte',gas:'Como Júpiter o Saturno',hielo:'Como Urano o Neptuno'}[k],3)}else J.di('Cindara',k=='roca'?'Salió un mundo rocoso: aquí hace mucho calor para el hielo. Prueba más lejos.':g.k=='roca'?'¡Qué grandote! Más allá de la línea hay hielo de sobra. Para uno de roca, acércate.':g.k=='hielo'?'Salió un gigante de gas. Para uno helado, ve hasta el borde del disco.':'Salió un gigante helado. Para uno de gas, acércate un poco más.',1);
  if(k!='roca'&&!av.n){av.n=1;J.apunta('nieve');if(bien)J.di('Max','Más allá de la línea el agua se congela. ¡Hay más material para crecer!',1)}
  if(k=='roca'&&bien&&!av.r){av.r=1;J.di('Cindara','Cerca de la estrella solo quedan granos de roca y metal. Por eso nació pequeño.',1)}
  if(META[gi]){meta();av.s=1.6}else{dn=0;meta()}}
 const meta=()=>{if(parte==1)J.meta('Encuentra las estrellas bebé',cuantas,5,'Míralas con las gafas un momento');else{const g=META[gi];g?J.meta(g.t,gi,4,g.q):J.meta('¡Tu sistema de planetas!',4,4,'')}};
 function disco(){parte=2;for(const p of PL)S2.remove(p.m);PL.length=0;if(P)S2.remove(P.m);gi=0;dn=-1;for(let i=0;i<NG;i++){const d=D[i];d.r=Math.sqrt(rnd(1.65**2,8.3**2));if(i<330)d.r=rnd(1.65,LN-.1);d.a=rnd(0,6.283);d.y=rnd(-.13,.13);d.s=rnd(.045,.1)*(d.r>LN?1.25:1);d.v=1;gr.setColorAt(i,cc.set(pick(d.r>LN?['#d9f3fb','#a9dcef','#f0fbff','#c9b6d8']:['#e08a58','#b5603f','#f0b07a','#8d5548'])))}gr.instanceColor.needsUpdate=true;grumo();meta();J.rotulo('El disco de planetas',J.tactil?'Toca más cerca o más lejos de la estrella':'Mueve el mouse para acercarte o alejarte de la estrella',4)}
 const listo=Promise.all(['nube','gafas','fondo'].map(k=>J.carga(J.ART[k]))).then(([a,b,c])=>{a.wrapS=a.wrapT=T.MirroredRepeatWrapping;plIR.material.map=a;gaf.material.map=b;c.wrapS=c.wrapT=T.MirroredRepeatWrapping;c.repeat.set(1,.9);fon2.material.map=c;plIR.material.needsUpdate=gaf.material.needsUpdate=fon2.material.needsUpdate=true});
 const POS=[[-.62,.36],[.62,.5],[.5,-.42],[-.12,-.1],[-.55,-.5]];
 return {listo,
  medir(w,h){W=w;H=h;const a=w/h;cam.aspect=a;cam.updateProjectionMatrix();hy=14*Math.tan(22.5*Math.PI/180);hx=hy*a;const f=15/14,L=Math.max(hx*2,hy*2)*f*1.02;plIR.scale.set(hx*2*f*1.02,hy*2*f*1.02,1);if(plIR.material.map)plIR.material.map.repeat.set(hx*2/8,hy*2/14);G.w=Math.min(7.2,hx*1.5);gaf.scale.set(G.w,G.w*301/800,1);
   E.forEach((e,i)=>e.o.position.set(POS[i][0]*(hx-.4),POS[i][1]*(hy-1)-.3,0));
   cam2.aspect=a;const k=Math.tan(22.5*Math.PI/180),v=a<1,el=v?1.12:.8,d=v?Math.max(8.7/(k*a),20):21.5;cam2.position.set(0,Math.sin(el)*d,Math.cos(el)*d);cam2.lookAt(0,v?0:.1,v?.3:.6);cam2.updateProjectionMatrix();fon2.position.z=-90;const q=180*k*1.05;fon2.scale.set(q*Math.max(a,.7),q,1);cam2.updateMatrixWorld()},
  entrar(){parte=1;t=0;dn=-1;av={};cuantas=qui=0;pista=-1;anT=-1;for(const e of E){e.p=e.ok=0;e.s.material.map=e.m1??=e.s.material.map}mD.uniforms.f.value=1;G.x=G.tx=0;G.y=G.ty=hy*.1;this.medir(W,H);meta();J.rotulo('Dentro de la nube',J.tactil?'Arrastra las gafas para ver a través del polvo':'Mueve las gafas para ver a través del polvo',4)},
  puntero(q,x,y,e){if(parte==1){const p=J.rayo(cam,x,y,0);if(p&&(q!='sube')){G.tx=lim(p.x,-hx,hx);G.ty=lim(p.y+(e.pointerType=='mouse'?0:1.5),-hy,hy)}}else if(P&&q!='sube'){const p=J.rayo(cam2,x,y,0,1);if(p)P.tr=lim(Math.hypot(p.x,p.z),1.7,8.1)}},
  prueba(x){if(parte==1){const e=E.find(e=>!e.ok);if(e){G.tx=e.o.position.x+G.w*.163;G.ty=e.o.position.y}}else if(P)P.tr=({roca:2.6+(x%40)*.035,gas:5.1,hielo:7.3})[META[gi]?.k||'roca']},
  cuadro(dt){t+=dt;const tc=J.tec,v=9*dt;
   if(parte==1){if(tc.arrowup||tc.w)G.ty+=v;if(tc.arrowdown||tc.s)G.ty-=v;if(tc.arrowleft||tc.a)G.tx-=v;if(tc.arrowright||tc.d)G.tx+=v;G.tx=lim(G.tx,-hx,hx);G.ty=lim(G.ty,-hy,hy);
    const k=1-Math.exp(-dt*10);G.x+=(G.tx-G.x)*k;G.y+=(G.ty-G.y)*k;const u=mD.uniforms,s=G.w,r=s*.128;gaf.position.set(G.x,G.y,0);gaf.rotation.z=lim((G.tx-G.x)*-.05,-.2,.2);
    const c=Math.cos(gaf.rotation.z),q=Math.sin(gaf.rotation.z),L=[-.122,.205].map(o=>[G.x+o*s*c,G.y+o*s*q]);u.a.value.set(L[0][0],L[0][1],r);u.b.value.set(L[1][0],L[1][1],r);u.t.value=t;let mir=null;qui+=dt;
    E.forEach((e,i)=>{const p=e.o.position,d=Math.min(...L.map(l=>Math.hypot(l[0]-p.x,l[1]-p.y)));if(!e.ok){if(d<r*.92&&dt){e.p+=dt/.95;mir=e;if(e.p>=1){e.ok=1;cuantas++;qui=0;anT=-1;nota(PENTA[cuantas]*1,.6,'sine',.1);nota(PENTA[cuantas+2],.8,'sine',.06);
        const f=['','¡Una bebé! El polvo ya no la tapa.','','',''][cuantas];
        if(cuantas==1){J.di('Ari','¡La veo! ¡La luz infrarroja atraviesa el polvo!',1);J.apunta('infrarrojo')}else if(e.k.n=='Azul')J.di('Cindara','Esta es azul: será grande y muy caliente, pero vivirá poco.',1);else if(e.k.n=='Roja'&&!av.ro){av.ro=1;J.di('Cindara','Esta roja es pequeña y tranquila. Vivirá muchísimo tiempo.',1)}else if(e.k.n=='Amarilla')J.di('Max','Una amarilla, ¡parecida a nuestro Sol!',1);else J.di('Cindara','Duerme… Se está apretando y calentando poquito a poco.',1);
        if(cuantas==3)J.apunta('color');if(cuantas==5){J.apunta('proto');dn=0;J.rotulo('¡Encontraste a las cinco!','',3)}meta()}}else e.p=Math.max(0,e.p-dt)}
      const w=u.e.value[i];w.x=p.x;w.y=p.y;w.z+=((e.ok?1:0)-w.z)*Math.min(1,dt*3);w.w=(!e.ok&&qui>9)?.5+.5*Math.sin(t*4+i):0;e.s.scale.setScalar(e.k.r*2*(1+Math.sin(t*1.8+i)*.035))});
    ani.visible=!!mir;if(mir){ani.position.copy(mir.o.position);ani.scale.setScalar(mir.k.r*1.25);ani.geometry.dispose();ani.geometry=new T.RingGeometry(1,1.14,48,1,Math.PI/2,Math.max(.02,mir.p*6.283))}
    if(dn>=0){dn+=dt;u.f.value=Math.max(.0,1-dn*.35);if(dn>3){dn=-1;parte=0;J.charla('cindara2',disco)}}R.render(S,cam);return}
   if(!parte){R.render(S,cam);return}
   if(P){if(tc.arrowup||tc.w||tc.arrowright||tc.d)P.tr+=4*dt;if(tc.arrowdown||tc.s||tc.arrowleft||tc.a)P.tr-=4*dt;P.tr=lim(P.tr,1.7,8.1);P.r+=lim(P.tr-P.r,-3.6*dt,3.6*dt);P.a+=dt*2.7*Math.pow(3/P.r,.6);const n=P.d+P.f;P.s=.26+n*.0085;P.m.scale.setScalar(P.s);P.m.position.set(Math.cos(P.a)*P.r,.12,-Math.sin(P.a)*P.r);P.m.rotation.x+=dt*2;P.m.rotation.y+=dt*3;estela.visible=true;estela.scale.setScalar(P.r)}else{estela.visible=false;if(dn<0&&(av.s-=dt)<0)grumo()}
   const px=P?.m.position.x,pz=P?.m.position.z,q=P?P.s+.24:0;
   for(let i=0;i<NG;i++){const d=D[i];if(d.v<=0){mm.makeScale(0,0,0);gr.setMatrixAt(i,mm);continue}d.a+=dt*.5*Math.pow(3/d.r,1.5);const x=Math.cos(d.a)*d.r,z=-Math.sin(d.a)*d.r;
    if(P&&(x-px)**2+(z-pz)**2<q*q){d.v=0;d.r<LN?P.d++:P.f++;if((P.d+P.f)%3==0)nota(PENTA[(P.d+P.f)/3%8|0],.09,'sine',.035);if(P.d>=24||P.f>=44){nace();mm.makeScale(0,0,0);gr.setMatrixAt(i,mm);break}continue}
    for(const p of PL)if(Math.abs(p.r-d.r)<p.R0*.8&&dt&&d.v==1&&Math.random()<dt*.9)d.v=.99;if(d.v<1)d.v=Math.max(0,d.v-dt*1.6);const s=d.s*d.v;mm.makeScale(s,s,s);mm.setPosition(x,d.y,z);gr.setMatrixAt(i,mm)}gr.instanceMatrix.needsUpdate=true;
   for(const p of PL){p.e=Math.min(1,p.e+dt*1.4);p.a+=dt*.5*Math.pow(3/p.r,1.5);p.m.scale.setScalar(p.R0*p.e*(1+Math.sin(p.e*3.14)*.25));p.m.position.set(Math.cos(p.a)*p.r,.15,-Math.sin(p.a)*p.r);p.m.rotation.y+=dt*.6}
   mG.uniforms.t.value=t;bebe.scale.setScalar(1.9+Math.sin(t*1.8)*.05);
   if(dn>=0){dn+=dt;if(dn>4){dn=-9e9;if(!av.n)J.apunta('nieve');J.charla('cindara3',()=>{const c=k=>PL.filter(p=>p.k==k).length;J.fin({cap:'cindara',foto:'f_cindara',pos:'center 82%',t:'¡Nacieron planetas!',r:`Encontraste cinco estrellas bebé y formaste ${PL.length} planetas: ${c('roca')} de roca, ${c('gas')} de gas y ${c('hielo')} de hielo.`})})}}
   R.render(S2,cam2)}}};
