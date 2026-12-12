const O=0.30, TAG=85.30, END=TAG+3.97+2.6;
window.DURATION=END+O;
const $=id=>document.getElementById(id);
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const fmt=n=>{const s=Math.round(Math.abs(n)).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');return (n<0?'−':'')+s;};
const cnt=(t,a,d,v)=>fmt(v*eo(lin(t,a,a+d)));
function fade(el,t,a,dur=.28,dy=36){const p=eo(lin(t,a,a+dur));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*dy}px)`;}

const SUBS=[
 [0.00,4.93,'Општина Кнић ове године располаже са скоро 700 милиона динара.'],
 [5.50,7.65,'Ко одлучује на шта ће тај новац да оде?'],
 [8.64,11.27,'Општина је јединица локалне самоуправе.'],
 [11.84,15.18,'Има своју имовину, свој буџет и своје органе.'],
 [15.76,18.25,'А неке послове јој поверава и Република –'],
 [18.53,20.71,'на пример, део инспекцијског надзора.'],
 [21.16,23.86,'Према Статуту, има четири органа општине:'],
 [24.27,30.13,'Скупштина општине, председник општине, Општинско веће и Општинска управа.'],
 [30.54,32.99,'Уз њих је и Општинско правобранилаштво.'],
 [33.44,37.85,'Кнић има 36 насеља и 33 месне заједнице,'],
 [38.10,41.14,'на 413 квадратних километара.'],
 [41.56,47.86,'По попису из 2022, овде живи 11.729 људи.'],
 [48.26,54.01,'На последњим изборима, на бирачком списку било је 10.221 бирач.'],
 [54.42,58.98,'Грађани непосредно бирају само одборнике и савете месних заједница.'],
 [59.44,62.19,'Председника општине, веће, директоре –'],
 [62.44,65.54,'бира или поставља неко кога смо ми изабрали.'],
 [65.95,68.02,'Зато правимо мапу власти.'],
 [68.37,72.49,'Ко кога бира. Ко кога поставља. Ко кога контролише.'],
 [72.94,78.98,'У 15 епизода – од избора до буџета, од Скупштине до твоје месне заједнице.'],
 [79.42,81.00,'Ово је Твоја општина.'],
 [81.33,84.86,'Кад знаш како ради, знаш и шта можеш да тражиш.'],
 [TAG+0.28,TAG+1.37,'Ви одлучујете –'],[TAG+2.00,TAG+3.68,'Кнић без рудника.']];
const SC=[['s1',-9,8.35],['s2',8.35,20.95],['s3',20.95,33.2],['s4',33.2,54.2],['s5',54.2,72.75],['s6',72.75,79.25],['s7',79.25,TAG-0.25],['so',TAG-0.25,999]];
const SRC={
 s1:'Извор: Сл. гласник општине Кнић 26/2026 (10.11.2026), чл. 2',
 s2:'Извор: Статут општине Кнић, чл. 17–18 · мапа: РГЗ (Геосрбија)',
 s3:'Извор: Статут општине Кнић, чл. 25, 52, 56',
 s4:t=>t<41.4?'Извор: Статут чл. 3 · Сл. гл. 16/2019, 4/2022 · мапа: РГЗ':'Извор: РЗС, попис 2022. · РИК, избори 25.10.2026.',
 s5:'Извор: Статут општине Кнић, чл. 37, 52, 56, 58, 72, 103',
};
const DARK={s1:1,s7:1};
const NOSUB={s7:1};
const NAV={s1:0,s7:0,so:0};

// ---- nav ----
$('nav').innerHTML=Array.from({length:15},(_,i)=>`<div class="${i===0?'on':''}"></div>`).join('');

// ---- Knić map (RGZ: naselja + MZ) ----
(function(){let h=`<path d="${KN2.opstina}" fill="#f2f4fa" stroke="none"/>`;
 KN2.nas.forEach(n=>h+=`<path class="nas" d="${n.d}" fill="#f2f4fa" stroke="#b7c4ee" stroke-width="3"/>`);
 h+='<g id="mzg" opacity="0">';KN2.mz.forEach((n,i)=>h+=`<path class="mz" d="${n.d}" fill="${i%2?'#eaeefb':'#d6ddf3'}" stroke="#253f87" stroke-width="3.5"/>`);h+='</g>';
 h+=`<path d="${KN2.jezero}" fill="#7e8bb5" stroke="none"/>`;
 h+=`<path id="opo" d="${KN2.opstina}" fill="none" stroke="#253f87" stroke-width="5"/>`;
 $('map').setAttribute('viewBox',`0 0 ${KN2.w} ${KN2.h}`);$('map').innerHTML=h;})();
const NASL=[...document.querySelectorAll('#map .nas')];
let NX=null; // wave order west→east, computed once visible
// ---- Serbia map ----
(function(){let h=`<path d="${SRB2.kos}" fill="#e4e8f6" stroke="none"/>`;
 h+='<g id="munz">'+SRB2.mun.map(d=>`<path d="${d}" fill="#e4e8f6" stroke="#ffffff" stroke-width="1.6"/>`).join('')+'</g>';
 h+=`<path id="sout" d="${SRB2.out}" fill="none" stroke="#7e8bb5" stroke-width="2.5"/>`;
 h+=`<path id="skn" d="${SRB2.knic}" fill="#c0152f" stroke="#ffffff" stroke-width="2" opacity="0"/>`;
 const [x,y]=SRB2.kc;
 h+=`<circle id="sring" cx="${x}" cy="${y}" r="40" fill="none" stroke="#c0152f" stroke-width="4" opacity="0"/>`;
 h+=`<g id="slab" opacity="0"><line x1="${x+18}" y1="${y}" x2="${x+120}" y2="${y}" stroke="#c0152f" stroke-width="4"/><text x="${x+130}" y="${y+16}" font-family="Oswald" font-weight="700" font-size="50" fill="#ac1129" stroke="#fff" stroke-width="10" paint-order="stroke">КНИЋ</text></g>`;
 $('smap').innerHTML=h;})();
const MUNP=[...document.querySelectorAll('#munz path')];

// ---- power map ----
const N={
 gr:{x:540,y:60,w:520,t:'Грађани',s:'бирачи'},
 so:{x:400,y:270,w:480,t:'Скупштина',s:'25 одборника'},
 mz:{x:880,y:270,w:270,t:'Савети МЗ',s:'месне заједнице'},
 dir:{x:170,y:490,w:250,t:'Директори',s:'ЈП и установе'},
 po:{x:480,y:490,w:300,t:'Председник',s:'општине'},
 ov:{x:850,y:490,w:330,t:'Општинско веће',s:'председник + 6'},
 nu:{x:560,y:710,w:300,t:'Начелник',s:'Општинске управе'},
 pr:{x:890,y:710,w:290,t:'Правобранилац',s:'заступа општину'},
 ou:{x:560,y:910,w:440,t:'Општинска управа',s:'запослени, решења'},
};
const E=[['gr','so','b','бирају'],['gr','mz','b','бирају'],['so','dir','d','именује'],['so','po','b','бира'],['so','ov','b','бира'],
 ['ov','nu','d','поставља'],['ov','pr','d','поставља'],['nu','ou','b','руководи'],['so','po','k','разрешава']];
function box(k){const n=N[k];return {l:n.x-n.w/2,r:n.x+n.w/2,t:n.y-50,b:n.y+50};}
function edge(a,b,type,lab,i){const A=box(a),B=box(b);const off=type==='k'?-90:0;const x1=N[a].x+off+(b==='dir'?-150:(b==='ov'?150:(b==='po'&&type!=='k'?40:0))),y1=A.b,x2=N[b].x+off,y2=B.t;
 const my=(y1+y2)/2;const col=type==='k'?'#c0152f':'#253f87';const da=type==='d'?'12 9':(type==='k'?'3 8':'none');
 const p=`M${x1},${y1} C${x1},${my} ${x2},${my} ${x2},${y2-14}`;
 return `<g class="eg" id="e${i}"><path class="edge" d="${p}" stroke="${col}" stroke-dasharray="${da}"/><path d="M${x2-10},${y2-18} L${x2},${y2-2} L${x2+10},${y2-18}" fill="none" stroke="${col}" stroke-width="5"/>`+
 (lab?`<text class="el" x="${(x1+x2)/2}" y="${my+7}" text-anchor="middle" fill="${col}" stroke="#fff" stroke-width="8" paint-order="stroke">${lab}</text>`:'')+`</g>`;}
(function(){let h='';E.forEach((e,i)=>h+=edge(...e,i));
 Object.entries(N).forEach(([k,n])=>{h+=`<g class="nd" id="n_${k}"><rect class="nodeR" x="${n.x-n.w/2}" y="${n.y-50}" width="${n.w}" height="100"/><text class="nodeT" x="${n.x}" y="${n.y+2}" text-anchor="middle">${n.t}</text><text class="nodeS" x="${n.x}" y="${n.y+34}" text-anchor="middle">${n.s}</text></g>`;});
 $('g').innerHTML=h;})();
// node appear times
const NT={gr:54.5,so:55.9,mz:57.3,po:59.5,ov:60.5,dir:61.3,nu:62.5,pr:63.0,ou:63.5};
// edge appear times (index in E)
const ET=[55.9,57.3,61.3,59.5,60.5,62.5,63.0,63.5,71.1];

// ---- episodes ----
const EPS=['Шта је општина','Избори','Од гласа до мандата','Конститутивна седница','Скупштина општине','Председник општине','Општинско веће','Управа и правобранилаштво','Буџет','Предузећа и установе','Имовина, планови, набавке','Месне заједнице','Грађани у игри','Ко контролише власт','Првих 100 дана'];
$('eps').innerHTML=EPS.map((e,i)=>`<div class="ep" id="ep${i}" style="top:${340+i*66}px"><span class="mono">${String(i).padStart(2,'0')}</span>${e}</div>`).join('');
const EPH=[[1,74.6],[8,75.5],[4,76.4],[11,77.6]];
