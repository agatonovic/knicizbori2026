let lastScene=null;
window.render=function(vt){
 const t=vt-O;
 let cur=SC.find(s=>t>=s[1]&&t<s[2])[0];
 if(cur!==lastScene){document.querySelectorAll('.scene').forEach(e=>e.style.display='none');$(cur).style.display='block';lastScene=cur;}
 const s=NOSUB[cur]?null:SUBS.find(x=>t>=x[0]-0.05&&t<x[1]+0.25);
 const sub=$('subt');sub.textContent=s?s[2]:'';
 const dark=DARK[cur];
 sub.style.color=dark?'#ffffff':(cur==='so'?'#16265a':'#0b0f1e');
 sub.style.background=dark?'rgba(22,38,90,0)':'rgba(255,255,255,.92)';
 $('sub').style.display=s?'block':'none';
 let src=SRC[cur];if(typeof src==='function')src=src(t);
 $('src').style.display=src?'flex':'none';if(src)$('src').textContent=src;
 $('nav').style.display=(DARK[cur]||cur==='so')?'none':'flex';

 if(cur==='s1'){
  fade($('s1n'),t,-0.2);fade($('s1l'),t,0.1);
  $('s1v').textContent=cnt(t,0.3,3.4,694079105);fade($('s1v'),t,0.2);
  fade($('s1d'),t,3.3);fade($('s1x'),t,3.8);
  const q=eo(lin(t,5.5,5.85));$('s1q').style.opacity=q;$('s1q').style.transform=`scale(${0.9+0.1*q})`;$('s1q').style.transformOrigin='left center';
 }
 if(cur==='s2'){
  fade($('s2t'),t,8.6);
  $('smap').style.opacity=eo(lin(t,8.6,9.1));
  const k=eo(lin(t,9.8,10.2));$('skn').setAttribute('opacity',k);$('slab').setAttribute('opacity',eo(lin(t,10.2,10.5)));
  const rp=lin(t,9.8,11.0);$('sring').setAttribute('opacity',rp>0&&rp<1?(1-rp):0);$('sring').setAttribute('r',20+90*eo(rp));
  fade($('s2a'),t,12.4,.28,20);fade($('s2b'),t,13.3,.28,20);fade($('s2c'),t,14.3,.28,20);
  const rep=eo(lin(t,15.8,16.3));
  MUNP.forEach(p=>p.setAttribute('fill',rep>0?`rgb(${Math.round(228-(228-200)*rep)},${Math.round(232-(232-210)*rep)},${Math.round(246-(246-240)*rep)})`:'#e4e8f6'));
  $('sout').setAttribute('stroke',rep>0?'#253f87':'#7e8bb5');$('sout').setAttribute('stroke-width',2.5+3.5*rep);
  fade($('s2l'),t,15.8);fade($('s2r'),t,16.2);
  const a=eo(lin(t,16.9,17.3));$('s2ar').style.opacity=a;$('s2ar').style.clipPath=`inset(0 0 ${(1-a)*100}% 0)`;
  fade($('s2o'),t,17.3);fade($('s2e'),t,18.6);
 }
 if(cur==='s3'){
  fade($('s3t'),t,21.2);
  [24.27,25.84,27.34,28.78].forEach((a,i)=>fade($('c'+i),t,a));
  fade($('c4'),t,30.6);
 }
 if(cur==='s4'){
  if(!NX){NX=NASL.map((e,i)=>{const b=e.getBBox();return [b.x+b.width/2+0.3*(b.y+b.height/2),i];}).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);}
  $('map').style.opacity=eo(lin(t,33.2,33.6));
  NX.forEach((ix,j)=>{const a=33.5+j*0.045;const p=lin(t,a,a+0.25);
   const hi=p*(1-0.6*lin(t,35.0,35.5));NASL[ix].setAttribute('fill',`rgba(37,63,135,${0.08+0.35*hi})`);
   NASL[ix].setAttribute('stroke',p>0?'#ffffff':'#b7c4ee');});
  $('mzg').setAttribute('opacity',eo(lin(t,35.5,36.1)));
  const ow=lin(t,38.1,38.8);$('opo').setAttribute('stroke-width',5+7*Math.sin(Math.PI*ow));
  fade($('k0'),t,33.5);fade($('k1'),t,35.5);fade($('k2'),t,38.3);
  fade($('k3'),t,41.6);$('k3v').textContent=cnt(t,43.2,2.2,11729);
  fade($('k4'),t,48.3);$('k4v').textContent=cnt(t,50.0,2.4,10221);
 }
 if(cur==='s5'){
  let ttl,red='';
  if(t<59.4)ttl='Грађани бирају <span style="color:#c0152f">непосредно</span>';
  else if(t<65.9)ttl='Остале бирају изабрани';
  else if(t<68.3)ttl='Мапа власти';
  else if(t<69.6)ttl='Ко кога бира';
  else if(t<71.0)ttl='Ко кога поставља';
  else ttl='Ко кога контролише';
  if($('s5t').innerHTML!==ttl)$('s5t').innerHTML=ttl;
  const tb=[54.4,59.44,65.95,68.37,69.65,71.09].filter(x=>t>=x).pop()||54.4;fade($('s5t'),t,tb,.22,20);
  fade($('leg'),t,65.95);
  // focus mode by edge type
  const mode=t>=71.09?'k':t>=69.65?'d':t>=68.37?'b':null;
  $('lg0').style.opacity=!mode||mode==='b'?1:.3;$('lg1').style.opacity=!mode||mode==='d'?1:.3;$('lg2').style.opacity=!mode||mode==='k'?1:.3;
  Object.keys(N).forEach(k=>{const e=$('n_'+k);const p=eo(lin(t,NT[k],NT[k]+0.3));
   e.style.opacity=p*(mode&&!E.some(x=>x[2]===mode&&(x[0]===k||x[1]===k))?0.25:1);
   e.style.transform=`translateY(${(1-p)*20}px)`;
   const r=e.querySelector('rect');
   const direct=(k==='so'||k==='mz')&&t<59.4&&t>=55.9;
   r.style.fill=direct?'#eaeefb':'#fff';});
  E.forEach((x,i)=>{const p=eo(lin(t,ET[i],ET[i]+0.35));$('e'+i).style.opacity=p*(mode&&x[2]!==mode?0.15:1);});
 }
 if(cur==='s6'){
  fade($('s6t'),t,72.9);
  EPS.forEach((_,i)=>{const e=$('ep'+i);fade(e,t,73.0+i*0.08,.25,20);
   const h=EPH.find(x=>x[0]===i);const on=i===0||(h&&t>=h[1]);
   e.style.background=i===0?'#253f87':(on?'#eaeefb':'#f2f4fa');e.style.color=i===0?'#fff':'#0b0f1e';
   e.style.boxShadow=(h&&t>=h[1])?'inset 8px 0 0 #253f87':'none';});
 }
 if(cur==='s7'){fade($('s7t'),t,79.4,.4);fade($('s7a'),t,81.3);fade($('s7b'),t,82.8);}
 if(cur==='so'){drawLogo(t);$('sod').style.opacity=eo(lin(t,TAG+3.9,TAG+4.4));}
};
window.ready=Promise.all([document.fonts.ready,new Promise(r=>{if(LOGO.complete)r();else LOGO.onload=r;})]);
