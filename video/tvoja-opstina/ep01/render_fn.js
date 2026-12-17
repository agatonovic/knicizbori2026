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
 let src=SRC[cur];$('src').style.display=src?'flex':'none';if(src)$('src').textContent=src;
 $('nav').style.display=(DARK[cur]||cur==='so')?'none':'flex';

 if(cur==='s1'){
  fade($('s1n'),t,-0.2);fade($('s1l'),t,0.3);fade($('s1t'),t,1.6);
  for(let i=0;i<25;i++){const a=2.0+i*0.07;const p=eo(lin(t,a,a+0.25));const e=$('s1g_'+i);e.style.opacity=p;e.style.transform=`scale(${0.4+0.6*p})`;}
  fade($('s1d0'),t,5.9);fade($('s1d'),t,6.4);
 }
 if(cur==='s2'){
  fade($('s2l'),t,10.9);fade($('s2b'),t,11.3);
  const X=d=>90+d/60*900;
  const ta=eo(lin(t,15.2,15.6));$('tl').style.opacity=ta;
  const w=eo(lin(t,17.6,18.6));$('tlW').setAttribute('x',X(45));$('tlW').setAttribute('width',(X(60)-X(45))*w);
  $('t45').setAttribute('x',X(45));$('t60').setAttribute('x',X(60));$('tg').setAttribute('x',(X(45)+X(60))/2);$('tdn').setAttribute('x',(X(45)+X(60))/2);
  $('t45').setAttribute('opacity',eo(lin(t,17.6,17.9)));$('t60').setAttribute('opacity',eo(lin(t,19.0,19.3)));
  $('tg').setAttribute('opacity',eo(lin(t,16.6,16.9)));$('tdn').setAttribute('opacity',eo(lin(t,19.2,19.5)));
  fade($('s2x'),t,21.8);fade($('s2n'),t,25.2);$('s2nv').textContent=cnt(t,25.2,1.0,46);
 }
 if(cur==='s3'){
  fade($('s3t'),t,28.0);fade($('ch0'),t,30.2);fade($('ch1'),t,31.0);fade($('ch2'),t,31.9);
  fade($('s3p'),t,33.6);$('s3pv').textContent=cnt(t,36.3,1.4,200);fade($('s3q'),t,34.6);
 }
 if(cur==='s4'){
  fade($('s4t'),t,39.3);
  for(let n=1;n<=25;n++){const a=40.2+(n-1)*0.07;const p=eo(lin(t,a,a+0.22));const e=$('gs'+n);e.style.opacity=p;e.style.transform=`scale(${0.7+0.3*p})`;}
  for(let i=0;i<5;i++){fade($('gr'+i),t,45.0+i*0.25,.25,0);}
 }
 if(cur==='s5'){
  fade($('s5t'),t,48.4);fade($('s5l'),t,51.9);
  for(let i=0;i<7;i++){const a=i===0?53.5:54.0+i*0.15;const p=eo(lin(t,a,a+0.25));$('pm'+i).style.opacity=p;$('pm'+i).style.transform=`scale(${0.6+0.4*p})`;$('pl'+i).style.opacity=p;}
  $('pz').style.opacity=eo(lin(t,55.3,55.6));
  fade($('s5a'),t,55.8);
  fade($('s5l2'),t,60.1);
  for(let i=0;i<6;i++){const a=61.0+i*0.25;const p=eo(lin(t,a,a+0.25));$('px'+i).style.opacity=p;$('px'+i).style.transform=`scale(${0.6+0.4*p})`;}
  fade($('s5c'),t,62.8);
 }
 if(cur==='s6'){
  $('map').style.opacity=eo(lin(t,65.9,66.3));
  BMO.forEach((b,j)=>{const a=67.0+j*0.11;const p=eo(lin(t,a,a+0.2));const e=$('bm'+b);e.setAttribute('opacity',p);});
  fade($('m0'),t,67.4);$('m0').querySelector('.mono').textContent=cnt(t,67.4,3.8,36);
  fade($('tw'),t,72.7);
  const p=eo(lin(t,78.8,81.2));$('twb').style.width=(64.82*p)+'%';
  $('twp').textContent=(64.8*p).toFixed(1).replace('.',',')+'%';$('twg').textContent=fmt(6794*p);
 }
 if(cur==='s7'){
  fade($('s7t'),t,85.0);
  L.forEach((l,i)=>{fade($('b'+i),t,BT[i],.25,20);const p=eo(lin(t,BT[i]+0.1,BT[i]+0.8));
   const w=l[1]/3522*BW*p;$('bt'+i).style.width=w+'px';$('bv'+i).style.left=(w+18)+'px';$('bv'+i).textContent=fmt(l[1]*p);
   const k=eo(lin(t,98.6+i*0.2,98.9+i*0.2));$('bk'+i).style.opacity=k;});
  document.querySelectorAll('.ths').forEach((e,i)=>{const p=eo(lin(t,88.5+i*0.08,88.8+i*0.08));e.style.opacity=p;e.style.transform=`scaleY(${p})`;});
  fade($('thl'),t,95.3,.25,10);$('thv').textContent=cnt(t,95.3,1.2,204);
 }
 if(cur==='s8'){
  fade($('s8t'),t,101.8);
  for(let i=0;i<25;i++){const a=102.6+i*0.06;const p=eo(lin(t,a,a+0.22));const e=$('s8g_'+i);e.style.opacity=p;e.style.transform=`scale(${0.4+0.6*p})`;}
  fade($('s8e'),t,106.7);
 }
 if(cur==='s9'){fade($('s9l'),t,109.2);fade($('s9a'),t,111.3);fade($('s9b'),t,114.6);fade($('s9c'),t,118.0,.4);}
 if(cur==='so'){drawLogo(t);$('sod').style.opacity=eo(lin(t,TAG+3.9,TAG+4.4));}
};
window.ready=Promise.all([document.fonts.ready,new Promise(r=>{if(LOGO.complete)r();else LOGO.onload=r;})]);
