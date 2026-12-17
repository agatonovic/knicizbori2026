const O=0.30, TAG=121.90, END=TAG+3.97+2.6;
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
 [0.00,5.35,'Сваке четири године бирамо 25 одборника Скупштине општине Кнић.'],
 [5.90,9.99,'Последњи пут – 17. децембра 2023.'],
 [11.14,14.53,'Локалне изборе расписује председник Народне скупштине.'],
 [15.20,20.95,'Од расписивања до гласања прође најмање 45, а највише 60 дана.'],
 [21.75,27.39,'Прошли пут избори су расписани 1. новембра – 46 дана пре гласања.'],
 [28.06,29.60,'Ко може да изађе на изборе?'],
 [30.18,32.89,'Странке, коалиције и групе грађана.'],
 [33.56,38.80,'У општини са мање од 20.000 бирача, листи треба 200 потписа бирача.'],
 [39.39,44.32,'На листи мора бити најмање 40% кандидата мање заступљеног пола.'],
 [44.92,47.74,'Међу сваких пет кандидата – најмање два.'],
 [48.36,51.33,'Изборе спроводи Општинска изборна комисија.'],
 [51.93,59.40,'Њен стални састав – председника и шест чланова – именује Скупштина општине, на предлог одборничких група.'],
 [60.03,65.54,'Током избора, свака проглашена листа може да предложи и свог члана и заменика.'],
 [66.16,71.98,'На дан избора, Кнић гласа на 36 бирачких места, у свим крајевима општине.'],
 [72.66,78.32,'На локалним изборима 2023 – на којима је изабран садашњи сазив Скупштине –'],
 [78.77,84.35,'гласало је 6.794 бирача, око 65 посто.'],
 [85.04,87.23,'На изборима је било шест листа.'],
 [87.91,94.62,'Да би листа учествовала у расподели мандата, мора да освоји најмање 3% гласова оних који су гласали.'],
 [95.23,97.97,'У Книћу – најмање 204 гласа.'],
 [98.50,101.14,'Свих шест листа прешло је тај праг.'],
 [101.77,106.00,'Али како се гласови претварају у 25 места у Скупштини?'],
 [106.67,108.56,'То је тема следеће епизоде.'],
 [109.25,117.27,'Ако не буде ванредних избора, следећи локални избори у Книћу су крајем 2027. или почетком 2028.'],
 [117.95,121.47,'Твој глас бира оне који бирају све остале.'],
 [TAG+0.28,TAG+1.37,'Ви одлучујете –'],[TAG+2.00,TAG+3.68,'Кнић без рудника.']];
const SC=[['s1',-9,10.6],['s2',10.6,27.75],['s3',27.75,39.1],['s4',39.1,48.1],['s5',48.1,65.85],['s6',65.85,84.75],['s7',84.75,101.5],['s8',101.5,108.95],['s9',108.95,TAG-0.25],['so',TAG-0.25,999]];
const SRC={
 s1:'Извор: ЗЛИ чл. 1 · Сл. гл. општине Кнић 2/2024',
 s2:'Извор: Закон о локалним изборима, чл. 34–35 · Народна скупштина',
 s3:'Извор: Закон о локалним изборима, чл. 37, 43 · РИК 2026.',
 s4:'Извор: Закон о локалним изборима, чл. 41',
 s5:'Извор: Закон о локалним изборима, чл. 12, 18, 20',
 s6:'Извор: ОИК Кнић, записници по бирачким местима, 2023.',
 s7:'Извор: ОИК Кнић 2023. · ЗЛИ чл. 61 · 3% од 6.794 гласала',
 s9:'Извор: ЗЛИ чл. 35 · конститутивна седница 23.01.2024.',
};
const DARK={s1:1,s9:1};
const NOSUB={s9:0};
$('nav').innerHTML=Array.from({length:15},(_,i)=>`<div class="${i===1?'on':''}"></div>`).join('');

// hemicycle 25 seats
function hemi(el,col){const rows=[[170,4],[250,6],[330,7],[410,8]];let h='',k=0;const cx=476,cy=410;const out=[];
 rows.forEach(([r,n])=>{for(let i=0;i<n;i++){const a=Math.PI*(1-(i+0.5)/n);out.push([cx+r*Math.cos(a),cy-r*Math.sin(a),a]);}});
 out.sort((p,q)=>q[2]-p[2]);
 out.forEach(([x,y],i)=>h+=`<div class="seat" id="${el.id}_${i}" style="left:${x-26}px;top:${y-26}px;background:${col}"></div>`);el.innerHTML=h;}
hemi($('s1g'),'#ffffff');hemi($('s8g'),'#b7c4ee');

// gender grid: 5 rows x 5, pattern 3+2
const PAT=['AABAB','BAABA','ABABA','AABBA','BABAA'];
(function(){let h='';PAT.forEach((r,i)=>{[...r].forEach((c,j)=>{const n=i*5+j+1;
 h+=`<div class="abs gs" id="gs${n}" style="left:${j*160}px;top:${i*148}px;width:140px;height:128px;background:${c==='A'?'#253f87':'#fff'};border:4px solid #253f87;box-sizing:border-box">
 <div class="mono" style="position:absolute;left:12px;top:8px;font-size:24px;color:${c==='A'?'#b7c4ee':'#7e8bb5'}">${n}</div>
 <svg style="position:absolute;left:44px;top:34px" width="48" height="76"><circle cx="24" cy="16" r="13" fill="${c==='A'?'#fff':'#253f87'}"/><path d="M4,74 Q4,36 24,36 Q44,36 44,74Z" fill="${c==='A'?'#fff':'#253f87'}"/></svg></div>`;});
 h+=`<div class="abs gr" id="gr${i}" style="left:808px;top:${i*148+30}px;font-family:JBM;font-size:46px;color:#16265a;white-space:nowrap">3+2</div>`;});
 $('s4g').innerHTML=h;})();

// commission
(function(){let h='';for(let i=0;i<7;i++){const p=i===0;h+=`<div class="prs" id="pm${i}" style="left:${i*136}px;top:20px;background:${p?'#253f87':'#eaeefb'};border:4px solid #253f87"><div style="position:absolute;left:0;right:0;top:${p?24:28}px;text-align:center;font-family:Oswald;font-weight:700;font-size:${p?38:30}px;color:${p?'#fff':'#253f87'}">${p?'П':i}</div></div>
 <div class="abs" id="pl${i}" style="left:${i*136-20}px;top:130px;width:136px;text-align:center;font-family:Inter;font-weight:600;font-size:21px;color:#414a6d">${p?'председник':'члан'}</div>`;}
 h+=`<div class="abs" id="pz" style="left:0;top:180px;font-family:Inter;font-weight:500;font-size:26px;color:#5c678f">+ заменик председника и 6 заменика чланова</div>`;
 $('s5g').innerHTML=h;
 h='';for(let i=0;i<6;i++)h+=`<div class="prs" id="px${i}" style="left:${i*136}px;top:20px;background:#fff;border:4px dashed #7e8bb5"><div style="position:absolute;left:0;right:0;top:28px;text-align:center;font-family:Oswald;font-weight:700;font-size:30px;color:#7e8bb5">+1</div></div>`;
 $('s5h').innerHTML=h;})();

// Knić map + BM
(function(){let h=`<path d="${MAPD.opstina}" fill="#f2f4fa" stroke="none"/>`;
 MAPD.nas.forEach(n=>h+=`<path d="${n.d}" fill="#f2f4fa" stroke="#b7c4ee" stroke-width="3"/>`);
 h+=`<path d="${MAPD.jezero}" fill="#b7c4ee"/><path d="${MAPD.opstina}" fill="none" stroke="#253f87" stroke-width="5"/>`;
 MAPD.bm.forEach(b=>h+=`<g class="bmd" id="bm${b.bm}" opacity="0"><circle cx="${b.x}" cy="${b.y}" r="17" fill="#253f87" stroke="#fff" stroke-width="5"/></g>`);
 $('map').innerHTML=h;})();
const BMO=[...MAPD.bm].sort((a,b)=>(a.x+0.4*a.y)-(b.x+0.4*b.y)).map(b=>b.bm);

// lists 2023
const L=[['Александар Вучић – Кнић не сме да стане',3522],['Кнић против насиља',765],['Народни покрет Србије – Кнић',709],['Ви одлучујете – Кнић без рудника',635],['Ивица Дачић – Премијер Србије',530],['Јединствена Србија – Драган Марковић Палма – Бетула',441]];
const BW=700, BX=64, THR=204, BT=[85.3,85.7,86.0,86.3,86.6,86.9];
$('bars').innerHTML=L.map((l,i)=>`<div class="bar" id="b${i}" style="top:${340+i*135}px;width:952px"><div class="nm">${l[0]}</div><div class="tr" id="bt${i}"></div><div class="ths" style="position:absolute;top:34px;width:5px;height:76px;background:#c0152f;left:${THR/3522*BW-2}px"></div><div class="vl" id="bv${i}"></div><div class="ok" id="bk${i}" style="right:0">✓</div></div>`).join('');
const thrX=BX+THR/3522*BW;$('thl').style.left=(thrX-10)+'px';
